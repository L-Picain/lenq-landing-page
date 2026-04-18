#!/usr/bin/env python3
"""
Demo interactivo del Sistema de Aprendizaje de Idiomas
"""

import subprocess
import sys

def run_demo():
    """Ejecuta el programa principal de forma interactiva."""
    print("\n" + "="*60)
    print("🌍 SISTEMA DE APRENDIZAJE DE IDIOMAS CON IA")
    print("="*60 + "\n")
    
    print("Opciones:")
    print("1. Inglés (Recomendado para demo)")
    print("2. Alemán")
    print("3. Francés")
    print("4. Italiano")
    print("5. Portugués")
    print("6. Catalán")
    print("0. Salir sin hacer nada\n")
    
    choice = input("Selecciona un idioma (0-6): ").strip()
    
    if choice == "0":
        print("¡Hasta luego!\n")
        return
    
    # Mapear selección a entrada del programa
    language_map = {
        "1": "2",  # Inglés es opción 2
        "2": "1",  # Alemán es opción 1
        "3": "3",  # Francés
        "4": "4",  # Italiano
        "5": "5",  # Portugués
        "6": "6",  # Catalán
    }
    
    if choice not in language_map:
        print("❌ Selección inválida\n")
        return
    
    lang_code = language_map[choice]
    
    print("\nOpciones de actividad:")
    print("1. Lección interactiva (RECOMENDADO)")
    print("2. Práctica de vocabulario")
    print("3. Conversación práctica")
    print("4. Ejercicios de traducción")
    print("5. Ver progreso")
    print("0. Salir\n")
    
    activity = input("Selecciona una actividad (0-5): ").strip()
    
    if activity == "0":
        print("¡Hasta luego!\n")
        return
    
    if activity not in ["1", "2", "3", "4", "5"]:
        print("❌ Selección inválida\n")
        return
    
    # Ejecutar programa con entradas simuladas
    print("\n" + "="*60)
    print("🚀 Iniciando sesión de aprendizaje...\n")
    print("="*60 + "\n")
    
    # Para lecciones, solicitar nivel
    if activity == "1":
        print("Selecciona un nivel:")
        print("1. A1 (Principiante)")
        print("2. A2 (Elemental)")
        print("3. B1 (Intermedio)")
        print("4. B2 (Intermedio-Alto)\n")
        
        level = input("Nivel (1-4): ").strip()
        if level not in ["1", "2", "3", "4"]:
            level = "1"
        
        # Generar entrada combinada
        input_data = f"{lang_code}\n1\n{level}\n6\n0\n"
    else:
        input_data = f"{lang_code}\n{activity}\n6\n0\n"
    
    try:
        process = subprocess.Popen(
            [sys.executable, "language_learner.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd="/Users/pika/Documents/JORGE"
        )
        
        stdout, stderr = process.communicate(input=input_data, timeout=60)
        print(stdout)
        
        if stderr:
            print("⚠️ Advertencias:", stderr)
        
    except subprocess.TimeoutExpired:
        print("⏱️ Tiempo de espera agotado")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\n\n¡Hasta luego! 👋\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
