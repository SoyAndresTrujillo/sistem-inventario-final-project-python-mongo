from django.urls import path
from . import views

app_name = 'informes'

urlpatterns = [
    path('',             views.inicio,              name='inicio'),
    path('stock/',       views.informe_stock,       name='stock'),
    path('bajo-stock/',  views.informe_bajo_stock,  name='bajo_stock'),
    path('categorias/',  views.informe_categorias,  name='categorias'),
    path('movimientos/', views.informe_movimientos, name='movimientos'),
    path('usuarios/',    views.informe_usuarios,    name='usuarios'),
]
