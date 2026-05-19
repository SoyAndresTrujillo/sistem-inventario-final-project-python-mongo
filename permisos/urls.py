from django.urls import path
from . import views

app_name = 'permisos'

urlpatterns = [
    path('',                             views.inicio,          name='inicio'),
    path('permisos/',                    views.permiso_lista,   name='permiso_lista'),
    path('permisos/crear/',              views.permiso_crear,   name='permiso_crear'),
    path('permisos/<int:pk>/editar/',    views.permiso_editar,  name='permiso_editar'),
    path('permisos/<int:pk>/eliminar/',  views.permiso_eliminar, name='permiso_eliminar'),
    path('roles/',                       views.rol_lista,       name='rol_lista'),
    path('roles/crear/',                 views.rol_crear,       name='rol_crear'),
    path('roles/<int:pk>/editar/',       views.rol_editar,      name='rol_editar'),
    path('roles/<int:pk>/eliminar/',     views.rol_eliminar,    name='rol_eliminar'),
    path('usuarios/',                    views.usuario_lista,   name='usuario_lista'),
    path('usuarios/<int:user_id>/rol/',  views.asignar_rol,     name='asignar_rol'),
]
