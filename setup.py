#!/usr/bin/env python3
"""
Guía de instalación y configuración rápida
"""

import os
import subprocess
import sys
from pathlib import Path

def main():
    print("\n" + "="*60)
    print("🌍 CONFIGURADOR DE SISTEMA DE APRENDIZAJE DE IDIOMAS")
    print("="*60 + "\n")
    
    # Paso 1: Verificar Python
    print("✓ Python versión:", sys.version)
    
    # Paso 2: Crear variables de entorno
    print("\n📝 Paso 1: Configurando variables de entorno...\n")
    
    env_file = Path(".env")
    if env_file.exists():
        print("ℹ️  Archivo .env ya existe")
    else:
        api_key = input("Ingresa tu clave API de OpenAI (sk-...): ").strip()
        if api_key:
            with open(env_file, 'w') as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("✅ Archivo .env creado")
        else:
            print("⚠️  No se ingresó clave API. Puedes agregarla manualmente en .env")
    
    # Paso 3: Instalar dependencias
    print("\n📦 Paso 2: Instalando dependencias...\n")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("\n✅ Dependencias instaladas exitosamente")
    except subprocess.CalledProcessError:
        print("\n❌ Error al instalar dependencias. Intenta manualmente:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Paso 4: Verificación final
    print("\n✅ Paso 3: Verificando instalación...\n")
    try:
        import openai
        from dotenv import load_dotenv
        from colorama import Fore, Style
        print("✅ Todas las librerías están disponibles")
    except ImportError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    
    # Paso 5: Información final
    print("\n" + "="*60)
    print("✨ ¡INSTALACIÓN COMPLETADA!")
    print("="*60)
    print("\n🚀 Próximos pasos:")
    print("   1. Ejecuta: python language_learner.py")
    print("   2. Selecciona un idioma para comenzar")
    print("   3. Elige una actividad de aprendizaje")
    print("   4. ¡Practica regularmente para mejores resultados!")
    print("\n📚 Documentación:")
    print("   • Lee README.md para características completas")
    print("   • Lee METODOLOGIA.md para entender cómo aprendes")
    print("   • Lee EJEMPLOS.md para casos de uso")
    print("\n")

if __name__ == "__main__":
    main()
