from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/',      admin.site.urls),
    path('',            lambda r: redirect('inventario:inicio'), name='home'),
    path('auth/',       include('autenticacion.urls', namespace='auth')),
    path('inventario/', include('inventario.urls',    namespace='inventario')),
    path('permisos/',   include('permisos.urls',      namespace='permisos')),
    path('informes/',   include('informes.urls',      namespace='informes')),
]
