from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView, PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

from .forms import LoginForm, RegisterForm, EditForm, StyledPasswordChangeForm, CustomPasswordResetForm, CustomSetPasswordForm
from .models import User


def registerView(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']

            if not User.objects.filter(username=username).exists():
                user = form.save()

                login(request, user=user, backend='account.backends.UserBackend')
                messages.success(request, 'Cadastro criado com sucesso!')
                next_url = request.GET.get('next') or request.POST.get('next') or '/'

                return redirect(next_url)
            else:
                messages.error(request, 'Erro ao cadastrar. Verifique os campos.')
                form.add_error('username', "CPF já cadastrado!")
        else:
            messages.error(request, 'Erro ao cadastrar. Verifique os campos.')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def loginView(request):
    if request.user.is_authenticated:
        next_url = request.GET.get('next') or request.POST.get('next') or '/'

        return redirect(next_url)
    
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            try:
                user = User.objects.get(username=username)
                user = authenticate(request, username=username, password=password)

                if user is not None:
                    login(request, user)
                    next_url = request.GET.get('next') or request.POST.get('next') or '/'

                    messages.success(request, 'Entrada realizada com sucesso!')

                    return redirect(next_url)
                else:
                    messages.error(request, 'Erro ao entrar. Verifique os campos.')
                    form.add_error('password', "SENHA incorreta!")

            except User.DoesNotExist:
                messages.error(request, 'Erro ao entrar. Verifique os campos.')
                form.add_error('username', "CPF não cadastrado!")
        else:
            messages.error(request, 'Erro ao entrar. Verifique os campos.')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


@login_required
def profileView(request):
    if 'password_form' not in locals():
        password_form = StyledPasswordChangeForm(request.user)

    if request.method == 'POST':
        form = EditForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')

            return redirect('profile')
        else:
            messages.error(request, 'Erro ao atualizar o perfil. Verifique os campos.')
    else:
        form = EditForm(instance=request.user)

    return render(request, 'profile.html', {'form': form,'password_form': password_form,})


@login_required
def changePasswordView(request):
    if request.method == 'POST':
        form = StyledPasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Senha alterada com sucesso!')

            return redirect('profile')
        else:
            messages.error(request, 'Erro ao alterar a senha. Verifique os campos.')
            profile_form = EditForm(instance=request.user)

            return render(request, 'profile.html', {
                'form': profile_form,
                'password_form': form,
                'profile_config': {'show_password_modal': True}
            })
    else:
        form = EditForm(instance=request.user)
    
    return render(request, 'profile.html', {'form': form})


@login_required
def logoutView(request):
    logout(request)
    messages.success(request, 'Saída realizada com sucesso!')

    return redirect('home')


class CustomPasswordResetView(SuccessMessageMixin, PasswordResetView):
    template_name = 'pwd_reset/initial.html'
    form_class = CustomPasswordResetForm
    email_template_name = 'pwd_reset/email.html'
    subject_template_name = 'pwd_reset/subject.txt'
    success_url = reverse_lazy('password_reset_done')


    def form_valid(self, form):
        self.success_message = "E-mail enviado para {email}".format(email=form.get_users(form.cleaned_data['username']).first().email)

        return super().form_valid(form)

#depois refatorar para colocar toda validacao de existencia no forms e nao aqui!
    def form_invalid(self, form):
        messages.error(self.request, 'Erro ao recuperar a senha. Verifique os campos.')

        # for field, errors in form.errors.items():
        #     for error in errors:
        #         messages.error(self.request, error)

        return super().form_invalid(form)


class CustomPasswordResetDoneView(PasswordResetDoneView):
    template_name = 'pwd_reset/done.html'


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = 'pwd_reset/confirm.html'
    form_class = CustomSetPasswordForm
    success_url = reverse_lazy('password_reset_complete')
    post_reset_login = True


    def form_valid(self, form):
        form.save()

        messages.success(self.request, 'Senha alterada com sucesso!')

        return super().form_valid(form)


class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = 'pwd_reset/complete.html'
