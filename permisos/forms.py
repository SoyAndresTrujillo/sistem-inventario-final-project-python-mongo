from django import forms
from .models import Permiso, Rol, UsuarioRol

class PermisoForm(forms.ModelForm):
    class Meta:
        model  = Permiso
        fields = ['nombre', 'codigo', 'descripcion']
        widgets = {
            'nombre':      forms.TextInput(attrs={'class': 'form-control'}),
            'codigo':      forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class RolForm(forms.ModelForm):
    class Meta:
        model  = Rol
        fields = ['nombre', 'descripcion', 'permisos']
        widgets = {
            'nombre':      forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'permisos':    forms.CheckboxSelectMultiple(),
        }

class UsuarioRolForm(forms.ModelForm):
    class Meta:
        model  = UsuarioRol
        fields = ['rol']
        widgets = {'rol': forms.Select(attrs={'class': 'form-select'})}
