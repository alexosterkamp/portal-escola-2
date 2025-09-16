from django.contrib import admin # ModelAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User
from .forms import RegisterForm, EditFormAdmin

# TODO:

class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'name', 'email')
    search_fields = ['username', 'name', 'email']

# class UserAdmin(admin.ModelAdmin):
#     add_form = RegisterForm
#     form = EditForm
#     model = User

#     # list_display = ('username', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc', 'is_staff', 'is_superuser')
#     list_display = ('username', 'name', 'email')
#     search_fields = ['username', 'name', 'email']
#     ordering = ('name',)


#     fieldsets = (
#         (None, {'fields': ('username', 'password', 'conf_passw', 'allow_lgpd')}),
#         ('Perfil', {'fields': ('name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc')}),
#         ('Permissões', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
#     )

#     # add_fieldsets = (
#     #     (None, {
#     #         'classes': ('wide',),
#     #         'fields': ('username', 'password', 'conf_passw', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
#     #     }),
#     # )

#     filter_horizontal = ('groups', 'user_permissions')


#     def get_form(self, request, obj=None, **kwargs):
#         kwargs['form'] = RegisterForm
#         form = super().get_form(request, obj, **kwargs)
        
#         class FormWithAdminFlag(form):
#             def __new__(cls, *args, **kwargs):
#                 kwargs['django_admin'] = True

#                 return form(*args, **kwargs)
            
#         return FormWithAdminFlag


# class UserAdmin(BaseUserAdmin):
#     add_form = RegisterForm
#     form = EditFormAdmin
#     model = User

#     # list_display = ('username', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc', 'is_staff', 'is_superuser')
#     list_display = ('username', 'name', 'email')
#     search_fields = ['username', 'name', 'email']
#     ordering = ('name',)


#     fieldsets = (
#         # (None, {'fields': ('username', 'password', 'conf_passw', 'allow_lgpd')}),
#         (None, {'fields': ('username', )}),
#         ('Perfil', {'fields': ('name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc')}),
#         ('Permissões', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
#     )

#     add_fieldsets = (
#         (None, {
#             'classes': ('wide',),
#             'fields': ('username', 'password', 'conf_passw', 'allow_lgpd', 'name', 'birthdate', 'residence', 'email', 'phone', 'mat_alesc', 'set_alesc', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
#         }),
#     )

#     filter_horizontal = ('groups', 'user_permissions')


#     def get_form(self, request, obj=None, **kwargs):
#         kwargs['form'] = RegisterForm
#         form = super().get_form(request, obj, **kwargs)
        
#         class FormWithAdminFlag(form):
#             def __new__(cls, *args, **kwargs):
#                 kwargs['django_admin'] = True

#                 return form(*args, **kwargs)
            
#         return FormWithAdminFlag


admin.site.register(User, UserAdmin)

# admin.site.register(User)