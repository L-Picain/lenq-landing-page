#!/usr/bin/env python3
"""
Aplicación de Aprendizaje de Idiomas con IA
Soporta: Alemán, Inglés, Francés, Italiano, Portugués y Catalán
"""

import os
import json
import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, List
import openai
from dotenv import load_dotenv
from colorama import Fore, Style, init

# Inicializar colorama
init(autoreset=True)

# Cargar variables de entorno
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
openai.api_key = api_key

class LanguageLearner:
    """Sistema de aprendizaje de idiomas con IA basado en metodologías educativas."""
    
    IDIOMAS_SOPORTADOS = {
        "de": "Alemán",
        "en": "Inglés",
        "fr": "Francés",
        "it": "Italiano",
        "pt": "Portugués",
        "ca": "Catalán"
    }
    
    def __init__(self):
        self.data_file = Path("user_data.json")
        self.user_data = self.load_user_data()
        self.current_language = None
        
    def load_user_data(self) -> Dict:
        """Carga datos del usuario si existen."""
        if self.data_file.exists():
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "languages": {},
            "vocabulary": {},
            "progress": {},
            "last_review": {}
        }
    
    def save_user_data(self):
        """Guarda datos del usuario."""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.user_data, f, ensure_ascii=False, indent=2)
    
    def display_menu(self):
        """Menú principal."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}SISTEMA DE APRENDIZAJE DE IDIOMAS CON IA{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.GREEN}Selecciona un idioma para aprender:{Style.RESET_ALL}")
        for i, (code, name) in enumerate(self.IDIOMAS_SOPORTADOS.items(), 1):
            print(f"{i}. {name}")
        
        print(f"\n{Fore.GREEN}Opciones:{Style.RESET_ALL}")
        print("0. Salir")
        
        while True:
            try:
                choice = input(f"\n{Fore.YELLOW}Tu selección (0-6): {Style.RESET_ALL}").strip()
                if choice == "0":
                    return None
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(self.IDIOMAS_SOPORTADOS):
                    lang_code = list(self.IDIOMAS_SOPORTADOS.keys())[choice_idx]
                    self.current_language = lang_code
                    return lang_code
            except ValueError:
                pass
            print(f"{Fore.RED}Selección inválida. Intenta de nuevo.{Style.RESET_ALL}")
    
    def language_menu(self):
        """Menú para un idioma específico."""
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.CYAN}APRENDIENDO: {lang_name}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            print(f"{Fore.GREEN}¿Qué quieres hacer?{Style.RESET_ALL}")
            print("1. Lección interactiva")
            print("2. Practica de vocabulario (Flashcards)")
            print("3. Conversación práctica")
            print("4. Traducción y ejercicios")
            print("5. Evaluar progreso")
            print("6. Volver al menú principal")
            
            choice = input(f"\n{Fore.YELLOW}Tu selección (1-6): {Style.RESET_ALL}").strip()
            
            if choice == "1":
                self.interactive_lesson()
            elif choice == "2":
                self.vocabulary_practice()
            elif choice == "3":
                self.conversation_practice()
            elif choice == "4":
                self.translation_exercises()
            elif choice == "5":
                self.show_progress()
            elif choice == "6":
                break
            else:
                print(f"{Fore.RED}Opción inválida.{Style.RESET_ALL}")
    
    def interactive_lesson(self):
        """Lección interactiva usando IA."""
        print(f"\n{Fore.CYAN}LECCIÓN INTERACTIVA{Style.RESET_ALL}")
        print("Selecciona un nivel:")
        print("1. Principiante (Nivel A1)")
        print("2. Elemental (Nivel A2)")
        print("3. Intermedio (Nivel B1)")
        print("4. Intermedio-Alto (Nivel B2)")
        
        level_choice = input(f"{Fore.YELLOW}Tu selección (1-4): {Style.RESET_ALL}").strip()
        
        levels = {
            "1": "A1",
            "2": "A2",
            "3": "B1",
            "4": "B2"
        }
        
        level = levels.get(level_choice, "A1")
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        print(f"\n{Fore.CYAN}Generando lección de nivel {level} en {lang_name}...{Style.RESET_ALL}\n")
        
        prompt = f"""Crea una lección interactiva de nivel {level} para aprender {lang_name}.

La lección debe incluir:
1. **Introducción al tema**: Un tema cultural o práctico relevante
2. **Vocabulario clave**: 8-10 palabras nuevas con pronunciación aproximada
3. **Frases útiles**: 5 frases prácticas
4. **Ejemplo de diálogo**: Un diálogo entre dos personas
5. **Pronunciación**: Incluye pronunciación aproximada

Formato:
---
TEMA: [tema]
---

VOCABULARIO:
[palabra en {lang_name}] - Pronunciación: [aprox.] - Significado: [en español]

FRASES ÚTILES:
1. [frase en {lang_name}] - Pronunciación: [aprox.] - Significado: [traducción]

DIÁLOGO DE EJEMPLO:
Persona A: [en {lang_name}] - Significado: [traducción]
Persona B: [en {lang_name}] - Significado: [traducción]

CONSEJOS DE PRONUNCIACIÓN:
[consejos prácticos]

EXPRESIONES CULTURALES:
[información cultural interesante]
---

Ahora crea la lección de forma clara, interactiva y educativa."""

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=2000
            )
            
            lesson = response.choices[0].message.content
            print(f"{Fore.GREEN}{lesson}{Style.RESET_ALL}\n")
            
            # Guardar progreso
            self.update_progress("lesson")
            
            # Preguntas de comprensión
            self.comprehension_questions(lang_name, level)
            
        except Exception as e:
            print(f"{Fore.RED}Error al generar la lección: {str(e)}{Style.RESET_ALL}")
    
    def comprehension_questions(self, lang_name: str, level: str):
        """Preguntas de comprensión después de la lección."""
        print(f"\n{Fore.CYAN}PREGUNTAS DE COMPRENSIÓN{Style.RESET_ALL}\n")
        
        prompt = f"""Crea 3 preguntas de comprensión en español sobre la lección de nivel {level} de {lang_name} que acabas de proporcionar.

Las preguntas deben ser:
1. Una pregunta de vocabulario
2. Una pregunta sobre un diálogo o situación práctica
3. Una pregunta abierta sobre el tema

Formato:
Pregunta 1: [pregunta]
a) [opción]
b) [opción]
c) [opción]
d) [opción]
Respuesta correcta: [letra]

[Repetir para preguntas 2 y 3]"""

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=1000
            )
            
            questions = response.choices[0].message.content
            print(f"{Fore.GREEN}{questions}{Style.RESET_ALL}\n")
            
            input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
    
    def vocabulary_practice(self):
        """Práctica de vocabulario con spaced repetition."""
        print(f"\n{Fore.CYAN}PRÁCTICA DE VOCABULARIO - FLASHCARDS{Style.RESET_ALL}\n")
        print("Selecciona el tema de vocabulario:")
        print("1. Saludos y cortesía")
        print("2. Números y tiempo")
        print("3. Comida y bebidas")
        print("4. Viajes y ubicaciones")
        print("5. Familia y relaciones")
        print("6. Profesiones y trabajo")
        
        topic_choice = input(f"{Fore.YELLOW}Tu selección (1-6): {Style.RESET_ALL}").strip()
        
        topics = {
            "1": "saludos y cortesía",
            "2": "números y tiempo",
            "3": "comida y bebidas",
            "4": "viajes y ubicaciones",
            "5": "familia y relaciones",
            "6": "profesiones y trabajo"
        }
        
        topic = topics.get(topic_choice, "saludos y cortesía")
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        print(f"\n{Fore.CYAN}Generando flashcards de {topic}...{Style.RESET_ALL}\n")
        
        prompt = f"""Crea 10 flashcards para practicar vocabulario de '{topic}' en {lang_name}.

Formato para cada flashcard:
Anverso (Cara): [palabra/frase en {lang_name}]
Reverso: [traducción a español] | Pronunciación: [aprox.] | Ejemplo: [oración simple en {lang_name} con traducción]

Asegúrate de:
- Palabras frecuentes y prácticas
- Pronunciación clara aproximada
- Ejemplos contextuales
- Vocabulario progresivo del nivel A1-B1"""

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1500
            )
            
            cards = response.choices[0].message.content
            print(f"{Fore.GREEN}{cards}{Style.RESET_ALL}\n")
            
            self.update_progress("vocabulary")
            
            input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
    
    def conversation_practice(self):
        """Práctica de conversación interactiva."""
        print(f"\n{Fore.CYAN}PRÁCTICA DE CONVERSACIÓN{Style.RESET_ALL}\n")
        print("Selecciona una situación:")
        print("1. En una cafetería")
        print("2. Presentarse a alguien nuevo")
        print("3. Pedir direcciones")
        print("4. En un restaurante")
        print("5. Compras en una tienda")
        print("6. Conversación casual")
        
        situation_choice = input(f"{Fore.YELLOW}Tu selección (1-6): {Style.RESET_ALL}").strip()
        
        situations = {
            "1": "en una cafetería",
            "2": "presentarse a alguien nuevo",
            "3": "pedir direcciones",
            "4": "en un restaurante",
            "5": "compras en una tienda",
            "6": "conversación casual"
        }
        
        situation = situations.get(situation_choice, "conversación casual")
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        print(f"\n{Fore.CYAN}Iniciando conversación: {situation}...{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Tienes 5 turnos para practicar. Escribe en español y recibirás respuestas en {lang_name}.{Style.RESET_ALL}\n")
        
        conversation_history = []
        turns = 0
        max_turns = 5
        
        while turns < max_turns:
            user_input = input(f"{Fore.YELLOW}Tú: {Style.RESET_ALL}").strip()
            
            if not user_input:
                continue
            
            conversation_history.append({"role": "user", "content": user_input})
            
            prompt = f"""Eres un profesor de idiomas practicando una conversación en {lang_name} sobre "{situation}".

El estudiante te escribirá en español y tú debes:
1. Responder en {lang_name} como si fueras un hablante nativo en esa situación
2. Mantener la conversación natural y educativa
3. Incluir correcciones amables si hay errores comunes
4. Proporcionar traducciones de tus respuestas en la línea siguiente

Historial de conversación:
{json.dumps(conversation_history, ensure_ascii=False)}

Responde de forma natural en {lang_name}, luego proporciona la traducción al español entre paréntesis.
Mantén las respuestas concisas (máximo 2-3 oraciones)."""

            try:
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.8,
                    max_tokens=300
                )
                
                assistant_response = response.choices[0].message.content
                conversation_history.append({"role": "assistant", "content": assistant_response})
                
                print(f"{Fore.CYAN}Tutor: {assistant_response}{Style.RESET_ALL}\n")
                turns += 1
                
            except Exception as e:
                print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
                break
        
        self.update_progress("conversation")
        print(f"\n{Fore.GREEN}¡Excelente práctica! Has completado {turns} turnos de conversación.{Style.RESET_ALL}\n")
    
    def translation_exercises(self):
        """Ejercicios de traducción y gramática."""
        print(f"\n{Fore.CYAN}EJERCICIOS DE TRADUCCIÓN{Style.RESET_ALL}\n")
        print("Selecciona el tipo de ejercicio:")
        print("1. Traducción del español al idioma")
        print("2. Traducción del idioma al español")
        print("3. Ejercicios de gramática")
        print("4. Dictado")
        
        exercise_choice = input(f"{Fore.YELLOW}Tu selección (1-4): {Style.RESET_ALL}").strip()
        
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        exercise_types = {
            "1": f"Traduce 5 oraciones del español al {lang_name}",
            "2": f"Traduce 5 oraciones del {lang_name} al español",
            "3": "Completa 5 ejercicios de gramática",
            "4": f"Escucha (lee) y transcribe 3 oraciones en {lang_name}"
        }
        
        exercise_type = exercise_types.get(exercise_choice, exercise_types["1"])
        
        print(f"\n{Fore.CYAN}{exercise_type}...{Style.RESET_ALL}\n")
        
        prompt = f"""Crea 5 ejercicios de traducción y gramática para estudiantes de {lang_name}.

{exercise_type}

Formato:
Ejercicio 1:
Pregunta: [pregunta o oración a traducir]
Respuesta esperada: [respuesta correcta]
Explicación gramatical: [breve explicación]

[Repetir para los 5 ejercicios]

Los ejercicios deben ser de nivel A1-B1 y progresivos en dificultad."""

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.6,
                max_tokens=1500
            )
            
            exercises = response.choices[0].message.content
            print(f"{Fore.GREEN}{exercises}{Style.RESET_ALL}\n")
            
            self.update_progress("exercises")
            
            input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")
    
    def show_progress(self):
        """Muestra el progreso del usuario."""
        lang_name = self.IDIOMAS_SOPORTADOS[self.current_language]
        
        progress = self.user_data["progress"].get(self.current_language, {})
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"PROGRESO EN {lang_name.upper()}")
        print(f"{'='*60}\n")
        
        if not progress:
            print(f"{Fore.YELLOW}Aún no tienes actividad registrada. ¡Comienza a aprender!{Style.RESET_ALL}\n")
            return
        
        print(f"{Fore.GREEN}Estadísticas:{Style.RESET_ALL}")
        print(f"  • Lecciones completadas: {progress.get('lessons', 0)}")
        print(f"  • Sesiones de vocabulario: {progress.get('vocabulary', 0)}")
        print(f"  • Prácticas de conversación: {progress.get('conversations', 0)}")
        print(f"  • Ejercicios realizados: {progress.get('exercises', 0)}")
        
        total_activities = sum([
            progress.get('lessons', 0),
            progress.get('vocabulary', 0),
            progress.get('conversations', 0),
            progress.get('exercises', 0)
        ])
        
        print(f"\n{Fore.CYAN}Total de actividades: {total_activities}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Recomendación: Mantén una práctica regular para mejores resultados.{Style.RESET_ALL}\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
    
    def update_progress(self, activity_type: str):
        """Actualiza el progreso del usuario."""
        if self.current_language not in self.user_data["progress"]:
            self.user_data["progress"][self.current_language] = {}
        
        key_map = {
            "lesson": "lessons",
            "vocabulary": "vocabulary",
            "conversation": "conversations",
            "exercises": "exercises"
        }
        
        key = key_map.get(activity_type, activity_type)
        self.user_data["progress"][self.current_language][key] = \
            self.user_data["progress"][self.current_language].get(key, 0) + 1
        
        self.save_user_data()
    
    def run(self):
        """Ejecuta la aplicación principal."""
        try:
            while True:
                language = self.display_menu()
                if language is None:
                    print(f"\n{Fore.CYAN}¡Hasta luego! Sigue practicando. {Fore.GREEN}¡Adiós!{Style.RESET_ALL}\n")
                    break
                self.language_menu()
        except KeyboardInterrupt:
            print(f"\n{Fore.CYAN}Programa interrumpido.{Style.RESET_ALL}")
            self.save_user_data()


if __name__ == "__main__":
    app = LanguageLearner()
    app.run()
