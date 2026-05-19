from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from inventario.models import Producto, Categoria, MovimientoInventario

@login_required
def inicio(request):
    return render(request, 'informes/inicio.html')

@login_required
def informe_stock(request):
    productos = Producto.objects.select_related('categoria').order_by('nombre')
    return render(request, 'informes/informe_stock.html', {'productos': productos})

@login_required
def informe_bajo_stock(request):
    productos = Producto.objects.filter(stock__lte=5).select_related('categoria')
    return render(request, 'informes/informe_bajo_stock.html', {'productos': productos})

@login_required
def informe_categorias(request):
    categorias = Categoria.objects.all()
    data = [{'cat': c, 'total': c.producto_set.count(),
             'stock': sum(p.stock for p in c.producto_set.all())} for c in categorias]
    return render(request, 'informes/informe_categorias.html', {'data': data})

@login_required
def informe_movimientos(request):
    movimientos = MovimientoInventario.objects.select_related('producto').all()[:100]
    return render(request, 'informes/informe_movimientos.html', {'movimientos': movimientos})

@login_required
def informe_usuarios(request):
    usuarios = User.objects.prefetch_related('usuario_rol').all()
    return render(request, 'informes/informe_usuarios.html', {'usuarios': usuarios})
