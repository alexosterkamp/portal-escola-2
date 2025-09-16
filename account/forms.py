import httpx
import asyncio
import threading
import json

import requests
import re

from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.forms import PasswordChangeForm, PasswordResetForm, SetPasswordForm
from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from account.models import User
from django.urls import reverse
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from utils.sc_cities import CITIES

from django.contrib.auth import password_validation

from sistema_academico.settings.base import DEFAULT_FROM_EMAIL, SEND_QR_URL
from sistema_academico.views import TokenManager


def _CPFisValid(cpf):
    cpf = re.sub(r'\D', '', cpf)

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    for i in range(9, 11):
        sum_d = sum(int(cpf[num]) * ((i + 1) - num) for num in range(0, i))
        dv  = ((sum_d * 10) % 11) % 10

        if dv != int(cpf[i]):
            return False

    return True


def matALESCisValid(cpf, mat):
    if not mat:
        raise forms.ValidationError("MATRÍCULA ALESC não pode ser vazia!")
    
    url = f"http://mule.intralesc.sc.gov.br:8081/rh/api/funcionarios/{mat}"
    headers = {
        "Accept": "application/json",
    }

    try:
        response = requests.get(url, headers=headers, timeout=3)

        if response.status_code == 200:
            if response.json()['cpf'] == cpf:
                # return True, response.json()['lotacoes'][0]['nome'] # considerando que 0 eh mais recente setor
                return True, 'Interno'
            else:
                raise forms.ValidationError("MATRÍCULA ALESC não associada ao CPF digitado!")
        else:
            url = f"http://mule.intralesc.sc.gov.br:8081/rh/api/colaboradores/?matricula={mat}"
            response = requests.get(url, headers=headers, timeout=3)

            if response.status_code == 200:
                if response.json()[0]['cpf'] == cpf:
                    # return True, response.json()['lotacoes'][0]['nome'] # considerando que 0 eh mais recente setor
                    return True, 'Interno'
                else:
                    raise forms.ValidationError("MATRÍCULA ALESC não associada ao CPF digitado!")
                
            return False, ''
    except requests.exceptions.ConnectTimeout:
        raise forms.ValidationError(f"ERRO AO CONSULTAR API EXTERNA DE MATRÍCULA ALESC!")


class RegisterForm(forms.ModelForm):
    username   = forms.CharField(required=True, max_length=14, help_text='', label='CPF', 
                               widget=forms.TextInput(attrs={'autofocus': True,
                                                             'class': 'form-control',
                                                             })) # 'placeholder': '000.000.000-00'
    name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}), label='NOME COMPLETO (OU SOCIAL)',)
    birthdate  = forms.DateField(required=True, widget=forms.DateInput(format='%d/%m/%Y', attrs={'class': 'form-control',
                                                               'placeholder': 'DD/MM/AAAA'}), label='DATA DE NASCIMENTO',
                                                                       input_formats=[
                                                                            '%d/%m/%Y', # 14/05/2025
                                                                            '%d-%m-%Y', # 14-05-2025
                                                                            '%d%m%Y',   # 14052025
                                                                        ])
    residence  = forms.ChoiceField(required=True, widget=forms.Select(attrs={'class': 'form-select'}), choices=CITIES, label='CIDADE DE RESIDÊNCIA',)
    email      = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}), label='E-MAIL',)
    phone      = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}), label='TELEFONE COM DDD',)
    mat_alesc  = forms.IntegerField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}), label='MATRÍCULA ALESC, CASO TENHA',)
    set_alesc  = forms.CharField(required=False, widget=forms.HiddenInput())
    password   = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': 'form-control', 'id': 'id_pwd_inp'}), label='SENHA',)
    conf_passw = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': 'form-control', 'id': 'id_con_pwd_inp'}), label="CONFIRMAR SENHA")
    allow_lgpd = forms.BooleanField(required=True, widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label="Autorizo o uso dos meus dados para fins educacionais de acordo com a LGPD",
        error_messages={'required': 'Você precisa aceitar os termos da LGPD para se cadastrar.'}
    )


    class Meta:
        model = User
        fields = ['username', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'password']


    def __init__(self, *args, **kwargs):
        self._django_admin = kwargs.pop('django_admin', False)

        super().__init__(*args, **kwargs)

    def clean_name(self):
        name = self.cleaned_data['name']

        if len(name.split(' ')) < 2:
            raise forms.ValidationError('Digite seu Nome e Sobrenome!')

        return name

    def clean_username(self):
        username = self.cleaned_data['username']
        num_cpf = re.sub(r'\D', '', username)

        if self._django_admin:
            return num_cpf

        if not _CPFisValid(num_cpf):
            raise forms.ValidationError('CPF inválido!')

        return num_cpf

    def clean_mat_alesc(self):
        num_cpf = self.cleaned_data.get('username')
        mat_alesc = self.cleaned_data.get('mat_alesc')

        if num_cpf and mat_alesc:
            valid, setor = matALESCisValid(num_cpf, mat_alesc)

            if not valid:
                raise forms.ValidationError('MATRÍCULA ALESC inválida!')
            
            self.cleaned_data['set_alesc'] = setor.upper()

        return mat_alesc
    
    def clean(self):
        if not "password" in self.cleaned_data:
            raise forms.ValidationError('SENHA não pode ser vazia!')
        
        if not "conf_passw" in self.cleaned_data:
            raise forms.ValidationError('CONFIRMAR SENHA não pode ser vazia!')

        password = self.cleaned_data["password"]
        conf_passw = self.cleaned_data["conf_passw"]

        if password and conf_passw and password != conf_passw:
            raise forms.ValidationError('SENHA não combina!')
        
        return self.cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        
        user.set_password(self.cleaned_data["password"])
        
        if commit:
            user.save()

        return user


class LoginForm(forms.Form):
    username = forms.CharField(max_length=14, label='CPF', widget=forms.TextInput(attrs={'autofocus': True,
                                                                                         'class': 'form-control',
                                                                                         })) # 'placeholder': '000.000.000-00'
    password = forms.CharField(label='SENHA', strip=False, widget=forms.PasswordInput(attrs={'autocomplete': 'current-password',
                                                                                             'class': 'form-control'}))


    def clean_username(self):
        username = self.cleaned_data['username']
        num_cpf = re.sub(r'\D', '', username)

        # ja valida no register. se ativar, pode ser que superuser nao crie conta sem cpf valido.
        # if not _CPFisValid(num_cpf):
        #     raise forms.ValidationError('CPF inválido!')

        return num_cpf


class EditFormAdmin(forms.ModelForm):
    password = ReadOnlyPasswordHashField(label='SENHA')


    class Meta:
        model = User        
        fields = ['username', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions']


    def clean_password(self):
        return self.initial.get("password")


class EditForm(forms.ModelForm):
    username   = forms.CharField(required=True, max_length=14, help_text='', label='CPF', 
                               widget=forms.TextInput(attrs={'class': 'form-control bg-light text-muted',
                                                             'readonly': 'readonly',
                                                             })) # 'placeholder': '000.000.000-00'
    name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control bg-light text-muted',
                                                                              'readonly': 'readonly'}), label='NOME COMPLETO (OU SOCIAL)',)
    birthdate  = forms.DateField(required=True, widget=forms.DateInput(attrs={'class': 'form-control bg-light text-muted',
                                                               'placeholder': 'DD/MM/AAAA',
                                                               'readonly': 'readonly'}), label='DATA DE NASCIMENTO',)
    residence  = forms.ChoiceField(required=True, widget=forms.Select(attrs={'class': 'form-select'}), choices=CITIES, label='CIDADE DE RESIDÊNCIA',)
    email      = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}), label='E-MAIL',)
    phone      = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}), label='TELEFONE COM DDD',)
    mat_alesc  = forms.IntegerField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}), label='MATRÍCULA ALESC, CASO TENHA',)
    set_alesc  = forms.CharField(required=False, widget=forms.HiddenInput())


    class Meta:
        model = User
        fields = ['username', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc']


    def clean_mat_alesc(self):
        num_cpf   = self.cleaned_data["username"]
        mat_alesc = self.cleaned_data['mat_alesc']

        if mat_alesc:
            valid, setor = matALESCisValid(num_cpf, mat_alesc)

            if not valid:
                raise forms.ValidationError('MATRÍCULA ALESC inválida!')
            
            self.cleaned_data['set_alesc'] = setor.upper()

        return mat_alesc


class StyledPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.label = field.label.upper()
            field.widget.attrs.update({'class': 'form-control'})


async def async_post(url, data, headers=None):
    async with httpx.AsyncClient() as client:
        response = await client.post(url, data=data, headers=headers)
        return response

def send_request_thread(url, data, headers=None):
    try:
        asyncio.run(async_post(url, data, headers))
    except Exception as e:
        print("QR-CODE RECOVERY SEND:", e)

class CustomPasswordResetForm(PasswordResetForm):
    username = forms.CharField(max_length=14, label='CPF', widget=forms.TextInput(attrs={'autofocus': True,
                                                                                         'class': 'form-control',
                                                                                         })) # 'placeholder': '000.000.000-00'


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        if 'email' in self.fields:
            del self.fields['email']

    def get_users(self, username):
        return User._default_manager.filter(username=username, is_active=True)

    def clean_username(self):
        username = self.cleaned_data['username']
        num_cpf = re.sub(r'\D', '', username)

        if not _CPFisValid(num_cpf):
            raise forms.ValidationError('CPF inválido!')
#depois refatorar para colocar toda validacao de existencia no aqui e nao nas views!
        if not self.get_users(num_cpf).exists():
            raise forms.ValidationError("CPF não cadastrado!")

        return num_cpf

    def save(
        self,
        domain_override=None,
        subject_template_name="pwd_reset/subject.txt",
        email_template_name="pwd_reset/email.html",
        use_https=False,
        token_generator=default_token_generator,
        from_email=None,
        request=None,
        html_email_template_name=None,
        extra_email_context=None,
    ):

        cpf = self.cleaned_data["username"]

        if not domain_override:
            current_site = get_current_site(request)
            site_name = current_site.name
            domain = current_site.domain
        else:
            site_name = domain = domain_override

        for user in self.get_users(cpf):
            user_email = user.email

            context = {
                "email": user_email,
                "domain": domain,
                "site_name": site_name,
                "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                "user": user,
                "token": token_generator.make_token(user),
                "protocol": "https" if use_https else "http",
                **(extra_email_context or {}),
            }

            self.send_mail(
                subject_template_name,
                email_template_name,
                context,
                from_email,
                user_email,
                html_email_template_name=html_email_template_name,
            )

            path = reverse('password_reset_confirm', 
                                                                 kwargs={'uidb64': context['uid'],
                                                                         'token': context['token']
                                                                        })[1:]
            reset_link = f'{settings.SITE_URL}{path}'

            try:
                # send QRCode Recovery via Whatsapp
                token_manager = TokenManager()
                service_token = token_manager.get_token()
                headers = {'Authorization': f'Bearer {service_token}'}
                
                thread = threading.Thread(target=send_request_thread, args=(SEND_QR_URL + "hermes/recovery-queue", 
                                                                            {'name': user.name, 
                                                                             'phone': user.get_full_phone(), 
                                                                             'link': reset_link
                                                                             }, headers)
                                          )


                thread.start()
            except Exception as e:
                print('QR RECOVERY SEND:', e)


class CustomSetPasswordForm(SetPasswordForm):
    error_messages = {
        'password_mismatch': _("As senhas precisam ser iguais! Tente novamente!"),
        'password_notvalid': _("As senhas precisam ter 8 caracteres com pelo menos 1 especial and 1 maiúsculo."),
    }

    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'autofocus': True, 'class': 'form-control'}), label='NOVA SENHA',
        strip=False,
        
    )
    new_password2 = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control'}), label='CONFIRMAÇÃO DA NOVA SENHA',
    )


    def __init__(self, user, *args, **kwargs):
        self.user = user
        super(SetPasswordForm, self).__init__(*args, **kwargs)

    def clean_new_password2(self):
        password1 = self.cleaned_data.get('new_password1')
        password2 = self.cleaned_data.get('new_password2')

        if password1 and password2:
            if password1 != password2:
                raise forms.ValidationError(
                    self.error_messages['password_mismatch'],
                    code='password_mismatch',
                )
            
        password_validation.validate_password(password2, self.user)

        return password2

    def save(self, commit=True):
        password = self.cleaned_data["new_password1"]

        self.user.set_password(password)

        if commit:
            self.user.backend ='account.backends.UserBackend'
            self.user.save()

        return self.user
