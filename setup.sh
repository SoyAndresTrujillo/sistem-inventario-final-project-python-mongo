#!/bin/bash
# ── Setup Sistema de Inventario · Mac / Linux ─────────────────────────────────
echo ""
echo "╔══════════════════════════════════════════╗"
echo "║     Sistema de Inventario · Django       ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
  echo "📦 Creando entorno virtual..."
  python3 -m venv venv
fi

# Activar entorno
echo "⚡ Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "📥 Instalando dependencias..."
pip install -q -r requirements.txt

# Migraciones
echo "🗄  Aplicando migraciones..."
python manage.py makemigrations --verbosity 0
python manage.py migrate --verbosity 0

# Crear superusuario si no existe
echo "👤 Verificando superusuario..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@sistema.com', 'admin123')
    print('   ✅ Superusuario creado: admin / admin123')
else:
    print('   ℹ️  Superusuario ya existe.')
"

echo ""
echo "✅ Todo listo. Iniciando servidor..."
echo ""
echo "   🌐 App:    http://localhost:8000"
echo "   🔧 Admin:  http://localhost:8000/admin"
echo "   👤 Login:  admin / admin123"
echo ""

python manage.py runserver
