# from django.contrib.auth.models import Group

# def frequency_permission(request):
#     allowed_groups = ['Coordenador', 'Gestor', 'Secretaria_Academica', 'Somente_Frequencia']
#     can_mark_freq = False

#     if request.user.is_authenticated:
#         can_mark_freq = request.user.groups.filter(name__in=allowed_groups).exists()

#     return {
#         'can_mark_freq': can_mark_freq
#     }
