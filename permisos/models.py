from django.db import models
from django.contrib.auth.models import User

class Permiso(models.Model):
    nombre      = models.CharField(max_length=100)
    codigo      = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

class Rol(models.Model):
    nombre      = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    permisos    = models.ManyToManyField(Permiso, blank=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

class UsuarioRol(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='usuario_rol')
    rol     = models.ForeignKey(Rol, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.usuario.username} → {self.rol}"
