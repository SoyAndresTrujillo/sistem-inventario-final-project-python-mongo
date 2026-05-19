#!/bin/bash
# ── Setup Sistema de Inventario · Mac / Linux ─────────────────────────────────
echo ""
echo "╔══════════════════════════════════════════╗"
echo "║     Sistema de Inventario · Django       ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# Python interpreter (djongo requires Django<4.1, which needs Python<3.13)
PYTHON_BIN="$(command -v python3.12 || command -v python3.11 || command -v python3)"
echo "🐍 Python: $PYTHON_BIN"

# Verificar MongoDB
if ! pgrep -x mongod > /dev/null; then
  echo "⚠️  MongoDB no está corriendo. Inicia con: brew services start mongodb-community"
fi

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
  echo "📦 Creando entorno virtual..."
  "$PYTHON_BIN" -m venv venv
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
