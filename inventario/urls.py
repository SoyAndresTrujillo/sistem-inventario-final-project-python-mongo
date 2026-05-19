from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [
    path('',                            views.inicio,             name='inicio'),
    # Categorías
    path('categorias/',                 views.categoria_lista,    name='categoria_lista'),
    path('categorias/crear/',           views.categoria_crear,    name='categoria_crear'),
    path('categorias/<int:pk>/editar/', views.categoria_editar,   name='categoria_editar'),
    path('categorias/<int:pk>/eliminar/', views.categoria_eliminar, name='categoria_eliminar'),
    # Productos
    path('productos/',                  views.producto_lista,     name='producto_lista'),
    path('productos/crear/',            views.producto_crear,     name='producto_crear'),
    path('productos/<int:pk>/',         views.producto_detalle,   name='producto_detalle'),
    path('productos/<int:pk>/editar/',  views.producto_editar,    name='producto_editar'),
    path('productos/<int:pk>/eliminar/', views.producto_eliminar, name='producto_eliminar'),
    # Movimientos
    path('movimientos/',                views.movimiento_lista,   name='movimiento_lista'),
    path('movimientos/crear/',          views.movimiento_crear,   name='movimiento_crear'),
]
