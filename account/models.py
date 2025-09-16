from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator

from utils.sc_cities import CITIES

from .managers import UserManager

# class Profile(models.Model):
#     avatar = models.ImageField(upload_to='avatars', default='default.png')


phone_validator = RegexValidator(regex=r'^\d{10,11}$',
                                 message='Digite o número com DDD, sem espaços ou símbolos. Ex: 48999998888'
                                )


class User(AbstractBaseUser, PermissionsMixin):
    username   = models.CharField(_("Username - CPF"), max_length=11, null=False, unique=True)
    name       = models.CharField(_("Nome Completo"), max_length=150, null=False)
    birthdate  = models.DateField(_("Data de Nascimento"), null=False)
    residence  = models.CharField(_("Cidade de Residência"), max_length=100, choices=CITIES, null=False)
    email      = models.EmailField(_("Email"), max_length=100, null=False)
    phone      = models.CharField(_("Telefone com DDD"), max_length=11, validators=[phone_validator], null=False)
    mat_alesc  = models.CharField(_("Matrícula ALESC"), max_length=50, null=True, default='', blank=True)
    set_alesc  = models.CharField(_("Setor ALESC"), max_length=100, null=True, default='', blank=True)

    is_active    = models.BooleanField(default=True)
    is_staff     = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD  = 'username'
    REQUIRED_FIELDS = ['name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc']

    objects = UserManager()


    class Meta:
        db_table = "user"
        managed  = True
        verbose_name = 'User'
        verbose_name_plural = 'Users'

        permissions = [
            ("can_set_frequency", "Pode lançar frequência"),
            ("is_speaker", "É palestrante/ministrante/apresentador"),
        ]


    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        self.email = self.email.lower()

        super().save(*args, **kwargs)

    def get_full_phone(self):
        return f'55{self.phone}'
