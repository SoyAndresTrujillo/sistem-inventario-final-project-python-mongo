from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Categoria, Producto, MovimientoInventario
from .forms import CategoriaForm, ProductoForm, MovimientoForm

# ── Dashboard ────────────────────────────────────────────────────────────────

@login_required
def inicio(request):
    ctx = {
        'total_productos':   Producto.objects.count(),
        'total_categorias':  Categoria.objects.count(),
        'total_movimientos': MovimientoInventario.objects.count(),
        'bajo_stock':        Producto.objects.filter(stock__lte=5),
        'ultimos_movimientos': MovimientoInventario.objects.select_related('producto')[:8],
    }
    return render(request, 'inventario/inicio.html', ctx)

# ── Categorías ───────────────────────────────────────────────────────────────

@login_required
def categoria_lista(request):
    return render(request, 'inventario/categorias/lista.html',
                  {'categorias': Categoria.objects.all()})

@login_required
def categoria_crear(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Categoría creada correctamente.')
        return redirect('inventario:categoria_lista')
    return render(request, 'inventario/categorias/crear.html', {'form': form})

@login_required
def categoria_editar(request, pk):
    cat  = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=cat)
    if form.is_valid():
        form.save()
        messages.success(request, 'Categoría actualizada.')
        return redirect('inventario:categoria_lista')
    return render(request, 'inventario/categorias/editar.html', {'form': form, 'cat': cat})

@login_required
def categoria_eliminar(request, pk):
    cat = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        cat.delete()
        messages.success(request, 'Categoría eliminada.')
        return redirect('inventario:categoria_lista')
    return render(request, 'inventario/categorias/confirmar_eliminar.html', {'cat': cat})

# ── Productos ────────────────────────────────────────────────────────────────

@login_required
def producto_lista(request):
    return render(request, 'inventario/productos/lista.html',
                  {'productos': Producto.objects.select_related('categoria').all()})

@login_required
def producto_detalle(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    movimientos = MovimientoInventario.objects.filter(producto=prod)[:10]
    return render(request, 'inventario/productos/detalle.html',
                  {'prod': prod, 'movimientos': movimientos})

@login_required
def producto_crear(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Producto creado correctamente.')
        return redirect('inventario:producto_lista')
    return render(request, 'inventario/productos/crear.html', {'form': form})

@login_required
def producto_editar(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    form = ProductoForm(request.POST or None, instance=prod)
    if form.is_valid():
        form.save()
        messages.success(request, 'Producto actualizado.')
        return redirect('inventario:producto_lista')
    return render(request, 'inventario/productos/editar.html', {'form': form, 'prod': prod})

@login_required
def producto_eliminar(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        prod.delete()
        messages.success(request, 'Producto eliminado.')
        return redirect('inventario:producto_lista')
    return render(request, 'inventario/productos/confirmar_eliminar.html', {'prod': prod})

# ── Movimientos ──────────────────────────────────────────────────────────────

@login_required
def movimiento_lista(request):
    return render(request, 'inventario/movimientos/lista.html',
                  {'movimientos': MovimientoInventario.objects.select_related('producto').all()})

@login_required
def movimiento_crear(request):
    form = MovimientoForm(request.POST or None)
    if form.is_valid():
        mov = form.save()
        prod = mov.producto
        if mov.tipo == 'entrada':
            prod.stock += mov.cantidad
        else:
            prod.stock = max(0, prod.stock - mov.cantidad)
        prod.save()
        messages.success(request, f'Movimiento registrado. Stock actual: {prod.stock}')
        return redirect('inventario:movimiento_lista')
    return render(request, 'inventario/movimientos/crear.html', {'form': form})
