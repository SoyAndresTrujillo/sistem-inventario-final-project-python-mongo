from django.urls import path
from . import views

app_name = 'auth'

urlpatterns = [
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),
    path('registro/', views.registro_view, name='registro'),
    path('perfil/',   views.perfil_view,   name='perfil'),
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
]
