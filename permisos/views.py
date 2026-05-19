from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Permiso, Rol, UsuarioRol
from .forms import PermisoForm, RolForm, UsuarioRolForm

@login_required
def inicio(request):
    return render(request, 'permisos/inicio.html', {
        'total_roles':    Rol.objects.count(),
        'total_permisos': Permiso.objects.count(),
        'total_usuarios': User.objects.count(),
    })

# ── Permisos ──────────────────────────────────────────────────
@login_required
def permiso_lista(request):
    return render(request, 'permisos/permisos/lista.html', {'permisos': Permiso.objects.all()})

@login_required
def permiso_crear(request):
    form = PermisoForm(request.POST or None)
    if form.is_valid():
        form.save(); messages.success(request, 'Permiso creado.')
        return redirect('permisos:permiso_lista')
    return render(request, 'permisos/permisos/crear.html', {'form': form})

@login_required
def permiso_editar(request, pk):
    obj  = get_object_or_404(Permiso, pk=pk)
    form = PermisoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save(); messages.success(request, 'Permiso actualizado.')
        return redirect('permisos:permiso_lista')
    return render(request, 'permisos/permisos/editar.html', {'form': form, 'obj': obj})

@login_required
def permiso_eliminar(request, pk):
    obj = get_object_or_404(Permiso, pk=pk)
    if request.method == 'POST':
        obj.delete(); messages.success(request, 'Permiso eliminado.')
        return redirect('permisos:permiso_lista')
    return render(request, 'permisos/permisos/confirmar_eliminar.html', {'obj': obj})

# ── Roles ─────────────────────────────────────────────────────
@login_required
def rol_lista(request):
    return render(request, 'permisos/roles/lista.html', {'roles': Rol.objects.prefetch_related('permisos').all()})

@login_required
def rol_crear(request):
    form = RolForm(request.POST or None)
    if form.is_valid():
        form.save(); messages.success(request, 'Rol creado.')
        return redirect('permisos:rol_lista')
    return render(request, 'permisos/roles/crear.html', {'form': form})

@login_required
def rol_editar(request, pk):
    obj  = get_object_or_404(Rol, pk=pk)
    form = RolForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save(); messages.success(request, 'Rol actualizado.')
        return redirect('permisos:rol_lista')
    return render(request, 'permisos/roles/editar.html', {'form': form, 'obj': obj})

@login_required
def rol_eliminar(request, pk):
    obj = get_object_or_404(Rol, pk=pk)
    if request.method == 'POST':
        obj.delete(); messages.success(request, 'Rol eliminado.')
        return redirect('permisos:rol_lista')
    return render(request, 'permisos/roles/confirmar_eliminar.html', {'obj': obj})

# ── Usuarios / Roles ──────────────────────────────────────────
@login_required
def usuario_lista(request):
    usuarios = User.objects.all().prefetch_related('usuario_rol')
    return render(request, 'permisos/usuarios/lista.html', {'usuarios': usuarios})

@login_required
def asignar_rol(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    obj, _ = UsuarioRol.objects.get_or_create(usuario=user)
    form = UsuarioRolForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save(); messages.success(request, f'Rol asignado a {user.username}.')
        return redirect('permisos:usuario_lista')
    return render(request, 'permisos/usuarios/asignar_rol.html', {'form': form, 'user': user})
