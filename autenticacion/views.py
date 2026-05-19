from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import LoginForm, RegistroForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('inventario:inicio')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect('inventario:inicio')
    return render(request, 'autenticacion/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('auth:login')

def registro_view(request):
    form = RegistroForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f'Bienvenido, {user.first_name}!')
        return redirect('inventario:inicio')
    return render(request, 'autenticacion/registro.html', {'form': form})

@login_required
def perfil_view(request):
    return render(request, 'autenticacion/perfil.html', {'usuario': request.user})

@login_required
def lista_usuarios(request):
    usuarios = User.objects.all().order_by('-date_joined')
    return render(request, 'autenticacion/lista_usuarios.html', {'usuarios': usuarios})
