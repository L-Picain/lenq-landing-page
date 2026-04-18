#!/usr/bin/env python3
"""
⚡ INSTALADOR RÁPIDO - Sistema de Aprendizaje de Idiomas con IA

Ejecuta este script para instalación automática.
"""

import subprocess
import sys
import os
from pathlib import Path

def print_header():
    print("\n" + "="*60)
    print("🌍 INSTALADOR: Sistema de Aprendizaje de Idiomas con IA")
    print("="*60 + "\n")

def check_python():
    """Verifica que Python 3.8+ esté instalado."""
    print("✓ Verificando Python...")
    if sys.version_info < (3, 8):
        print("❌ Error: Se requiere Python 3.8 o superior")
        print(f"   Tu versión: {sys.version}")
        sys.exit(1)
    print(f"  Python {sys.version.split()[0]} ✓\n")

def install_dependencies():
    """Instala las dependencias Python."""
    print("📦 Instalando dependencias...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"])
        print("  ✓ Dependencias instaladas\n")
    except subprocess.CalledProcessError:
        print("❌ Error al instalar dependencias")
        sys.exit(1)

def setup_env():
    """Configura archivo .env."""
    print("🔑 Configurando archivo .env...")
    
    env_file = Path(".env")
    if env_file.exists():
        print("  ⓘ Archivo .env ya existe")
        return
    
    print("\n  📝 Necesitas una clave API de OpenAI")
    print("     Obtén una en: https://platform.openai.com/api-keys")
    print("     (Debe comenzar con 'sk-')\n")
    
    api_key = input("  Ingresa tu OPENAI_API_KEY (o presiona Enter para después): ").strip()
    
    if api_key:
        with open(env_file, 'w') as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")
        print("  ✓ Archivo .env creado\n")
    else:
        print("  ⚠️  Configuración incompleta")
        print("     Crea .env manualmente:\n")
        print("     echo 'OPENAI_API_KEY=sk-...' > .env\n")

def verify_setup():
    """Verifica que todo esté listo."""
    print("✅ Verificando instalación...")
    
    # Verificar librerías
    try:
        import openai
        from dotenv import load_dotenv
        from colorama import Fore, Style
        print("  ✓ Todas las librerías disponibles")
    except ImportError as e:
        print(f"  ❌ Error: {e}")
        sys.exit(1)
    
    # Verificar .env
    if not Path(".env").exists():
        print("  ⚠️  .env no configurado")
    else:
        print("  ✓ Archivo .env presente")
    
    # Verificar programa principal
    if Path("language_learner.py").exists():
        print("  ✓ Programa principal presente")
    
    print()

def print_next_steps():
    """Imprime los próximos pasos."""
    print("="*60)
    print("✨ ¡INSTALACIÓN COMPLETA!")
    print("="*60 + "\n")
    
    print("📝 PRÓXIMOS PASOS:\n")
    
    print("1️⃣  Si aún no configuraste .env:")
    print("   Edita .env y agrega tu API key de OpenAI\n")
    
    print("2️⃣  Lee la documentación:")
    print("   • INICIO_RAPIDO.md (3 minutos) - ¡Lee esto primero!")
    print("   • RESUMEN.md (10 minutos) - Qué es el sistema")
    print("   • EJEMPLOS.md (15 minutos) - Cómo usar\n")
    
    print("3️⃣  Ejecuta el programa:")
    print("   python language_learner.py\n")
    
    print("4️⃣  Después de primera sesión:")
    print("   Lee CONSEJOS.md para maximizar resultados\n")
    
    print("="*60)
    print("🚀 ¡Adelante, a aprender idiomas!")
    print("="*60 + "\n")

def main():
    try:
        print_header()
        check_python()
        install_dependencies()
        setup_env()
        verify_setup()
        print_next_steps()
        
    except KeyboardInterrupt:
        print("\n\n❌ Instalación cancelada")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
