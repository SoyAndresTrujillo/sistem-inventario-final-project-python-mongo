from django.contrib import admin
from .models import Permiso, Rol, UsuarioRol

admin.site.register(Permiso)
admin.site.register(Rol)
admin.site.register(UsuarioRol)
