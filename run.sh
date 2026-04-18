#!/bin/bash

# Script de inicio rápido para el Sistema de Aprendizaje de Idiomas

echo "🌍 Sistema de Aprendizaje de Idiomas con IA"
echo "==========================================="
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no está instalado"
    echo "Por favor, instala Python 3.8 o superior desde https://www.python.org"
    exit 1
fi

echo "✓ Python encontrado: $(python3 --version)"
echo ""

# Verificar si existe .env
if [ ! -f ".env" ]; then
    echo "⚠️  Archivo .env no encontrado"
    echo "Por favor, crea un archivo .env con:"
    echo ""
    echo "OPENAI_API_KEY=sk-tu-clave-aqui"
    echo ""
    echo "Puedes copiar desde .env.example:"
    echo "cp .env.example .env"
    echo ""
    echo "Luego edita .env con tu clave API de OpenAI"
    exit 1
fi

# Verificar si existe virtual env (opcional)
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "📚 Instalando dependencias..."
pip install -q -r requirements.txt 2>/dev/null

echo ""
echo "✅ ¡Todo listo!"
echo ""
echo "🚀 Iniciando programa..."
echo ""

# Ejecutar programa
python3 language_learner.py

# Desactivar entorno virtual al salir
deactivate
