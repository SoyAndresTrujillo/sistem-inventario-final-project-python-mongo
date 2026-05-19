from django import forms
from .models import Categoria, Producto, MovimientoInventario

class CategoriaForm(forms.ModelForm):
    class Meta:
        model  = Categoria
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre':      forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ProductoForm(forms.ModelForm):
    class Meta:
        model  = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'stock_minimo', 'categoria']
        widgets = {
            'nombre':       forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion':  forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'precio':       forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock':        forms.NumberInput(attrs={'class': 'form-control'}),
            'stock_minimo': forms.NumberInput(attrs={'class': 'form-control'}),
            'categoria':    forms.Select(attrs={'class': 'form-select'}),
        }

class MovimientoForm(forms.ModelForm):
    class Meta:
        model  = MovimientoInventario
        fields = ['producto', 'tipo', 'cantidad', 'observaciones']
        widgets = {
            'producto':      forms.Select(attrs={'class': 'form-select'}),
            'tipo':          forms.Select(attrs={'class': 'form-select'}),
            'cantidad':      forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean(self):
        cleaned  = super().clean()
        producto = cleaned.get('producto')
        tipo     = cleaned.get('tipo')
        cantidad = cleaned.get('cantidad') or 0

        if producto and tipo == MovimientoInventario.SALIDA:
            if producto.stock <= 0:
                raise forms.ValidationError(
                    f'No se puede registrar salida: "{producto.nombre}" no tiene stock disponible.'
                )
            if cantidad > producto.stock:
                raise forms.ValidationError(
                    f'Stock insuficiente para "{producto.nombre}". Disponible: {producto.stock}, solicitado: {cantidad}.'
                )
        return cleaned
