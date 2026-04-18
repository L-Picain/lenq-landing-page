#!/usr/bin/env python3
"""
DEMOSTRACIÓN LOCAL - Sistema de Aprendizaje de Idiomas con IA
Sin necesidad de API key real
"""

from colorama import Fore, Style, init
import json

init(autoreset=True)

class DemoLanguageLearner:
    """Demo con contenido pregenerado."""
    
    IDIOMAS = {
        "de": "Alemán",
        "en": "Inglés",
        "fr": "Francés",
        "it": "Italiano",
        "pt": "Portugués",
        "ca": "Catalán"
    }
    
    LECCIONES_DEMO = {
        "en_A1": {
            "titulo": "GREETINGS & INTRODUCTIONS (Saludos e Introducción)",
            "vocabulario": [
                {"palabra": "Hello", "pronunciacion": "JE-lo", "significado": "Hola"},
                {"palabra": "Good morning", "pronunciacion": "gud MOR-ning", "significado": "Buenos días"},
                {"palabra": "Good afternoon", "pronunciacion": "gud af-TER-nun", "significado": "Buenas tardes"},
                {"palabra": "Good evening", "pronunciacion": "gud I-vning", "significado": "Buenas noches"},
                {"palabra": "My name is...", "pronunciacion": "mai neim iz", "significado": "Mi nombre es..."},
                {"palabra": "Nice to meet you", "pronunciacion": "nais tu mit yu", "significado": "Mucho gusto"},
                {"palabra": "How are you?", "pronunciacion": "jau ar yu", "significado": "¿Cómo estás?"},
                {"palabra": "I'm fine", "pronunciacion": "aim fain", "significado": "Estoy bien"},
                {"palabra": "Thank you", "pronunciacion": "zank yu", "significado": "Gracias"},
                {"palabra": "Goodbye", "pronunciacion": "gud-BAI", "significado": "Adiós"},
            ],
            "frases": [
                {"frase": "Hello, my name is Sarah", "pronunciacion": "je-lo mai neim iz SA-ra", "traduccion": "Hola, mi nombre es Sarah"},
                {"frase": "Nice to meet you, John", "pronunciacion": "nais tu mit yu jon", "traduccion": "Mucho gusto, John"},
                {"frase": "I'm fine, thank you. And you?", "pronunciacion": "aim fain zank yu and yu", "traduccion": "Estoy bien, gracias. ¿Y tú?"},
                {"frase": "Have a nice day!", "pronunciacion": "hav a nais dei", "traduccion": "¡Que tengas un buen día!"},
                {"frase": "See you later!", "pronunciacion": "si yu LEI-ter", "traduccion": "¡Hasta luego!"},
            ],
            "dialogo": """Persona A: Hello! What's your name?
(Hola, ¿Cuál es tu nombre?)

Persona B: Hi! My name is Emma. Nice to meet you!
(¡Hola! Mi nombre es Emma. ¡Mucho gusto!)

Persona A: Nice to meet you too! How are you?
(¡Mucho gusto también! ¿Cómo estás?)

Persona B: I'm very well, thank you! And you?
(¡Estoy muy bien, gracias! ¿Y tú?)

Persona A: I'm fine, thank you. Have a nice day!
(Estoy bien, gracias. ¡Que tengas un buen día!)

Persona B: You too! Goodbye!
(¡Tú también! ¡Adiós!)""",
            "pronunciacion_tips": """
CONSEJOS DE PRONUNCIACIÓN:

1. THE vs TH:
   - "the" se pronuncia "duh" (no "ze")
   - "thank you" comienza con "th" suave (como "z" española)

2. R en inglés:
   - Es diferente al español
   - Menos vibrante, más suave desde la garganta

3. Acento en palabras:
   - "HOW are you" (acento en HOW)
   - "Nice to MEET you" (acento en MEET)

4. Contracciones:
   - "I'm" = I am
   - "What's" = What is
   - "You're" = You are
"""
        },
        "en_A2": {
            "titulo": "FAMILY & DAILY ACTIVITIES (Familia y Actividades Diarias)",
            "vocabulario": [
                {"palabra": "Family", "pronunciacion": "FA-mi-li", "significado": "Familia"},
                {"palabra": "Mother/Mom", "pronunciacion": "MOTH-er / MOM", "significado": "Madre/Mamá"},
                {"palabra": "Father/Dad", "pronunciacion": "FA-dher / DAD", "significado": "Padre/Papá"},
                {"palabra": "Sister", "pronunciacion": "SIS-ter", "significado": "Hermana"},
                {"palabra": "Brother", "pronunciacion": "BROTH-er", "significado": "Hermano"},
                {"palabra": "Work", "pronunciacion": "WORK", "significado": "Trabajar"},
                {"palabra": "Study", "pronunciacion": "STUD-i", "significado": "Estudiar"},
                {"palabra": "Sleep", "pronunciacion": "SLIP", "significado": "Dormir"},
                {"palabra": "Eat", "pronunciacion": "IT", "significado": "Comer"},
                {"palabra": "Every day", "pronunciacion": "EV-ri dei", "significado": "Cada día"},
            ],
            "frases": [
                {"frase": "I have a brother and a sister", "pronunciacion": "ai hav a BROTH-er and a SIS-ter", "traduccion": "Tengo un hermano y una hermana"},
                {"frase": "My mother is a doctor", "pronunciacion": "mai MOTH-er iz a DOK-tor", "traduccion": "Mi madre es doctora"},
                {"frase": "I work every day", "pronunciacion": "ai work EV-ri dei", "traduccion": "Trabajo cada día"},
                {"frase": "I study English in the morning", "pronunciacion": "ai STUD-i ING-glish in duh MOR-ning", "traduccion": "Estudio inglés por la mañana"},
                {"frase": "We eat dinner together", "pronunciacion": "wi it DIN-er to-GETH-er", "traduccion": "Cenamos juntos"},
            ],
            "dialogo": """Persona A: Tell me about your family
(Cuéntame sobre tu familia)

Persona B: I have two brothers and one sister
(Tengo dos hermanos y una hermana)

Persona A: What do they do?
(¿Qué hacen ellos?)

Persona B: My brothers work in a bank. My sister studies at university
(Mis hermanos trabajan en un banco. Mi hermana estudia en la universidad)

Persona A: That's interesting! What do you do?
(¡Eso es interesante! ¿Qué haces tú?)

Persona B: I'm an engineer. I work Monday to Friday
(Soy ingeniero. Trabajo de lunes a viernes)"""
        },
        "fr_A1": {
            "titulo": "SALUTATIONS & PRÉSENTATION (Saludos y Presentación)",
            "vocabulario": [
                {"palabra": "Bonjour", "pronunciacion": "bon-ZHUR", "significado": "Buenos días/Hola"},
                {"palabra": "Je m'appelle", "pronunciacion": "zhe ma-PEL", "significado": "Me llamo"},
                {"palabra": "Enchanté(e)", "pronunciacion": "on-shon-TA", "significado": "Encantado"},
                {"palabra": "Comment allez-vous?", "pronunciacion": "ko-MON a-la-VU", "significado": "¿Cómo está usted?"},
                {"palabra": "Ça va bien", "pronunciacion": "sa va bien", "significado": "Estoy bien"},
            ],
            "frases": [
                {"frase": "Bonjour, je m'appelle Pierre", "pronunciacion": "bon-zhur zhe ma-pel pyehr", "traduccion": "Buenos días, me llamo Pierre"},
                {"frase": "Enchanté de vous rencontrer", "pronunciacion": "on-shon-ta de vu ron-kon-tra", "traduccion": "Encantado de conocerlo"},
                {"frase": "Ça va très bien, merci", "pronunciacion": "sa va treh bien mer-si", "traduccion": "Me va muy bien, gracias"},
            ],
            "dialogo": """Persona A: Bonjour! Je m'appelle Marie.
(¡Hola! Me llamo Marie.)

Persona B: Bonjour Marie! Je suis Pierre. Enchanté!
(¡Hola Marie! Soy Pierre. ¡Encantado!)

Persona A: Comment allez-vous?
(¿Cómo está usted?)

Persona B: Ça va très bien, merci! Et vous?
(¡Me va muy bien, gracias! ¿Y usted?)"""
        },
        "de_A1": {
            "titulo": "GRÜßE & VORSTELLUNG (Saludos e Introducción)",
            "vocabulario": [
                {"palabra": "Hallo", "pronunciacion": "HA-lo", "significado": "Hola"},
                {"palabra": "Guten Morgen", "pronunciacion": "GU-ten MOR-gen", "significado": "Buenos días"},
                {"palabra": "Mein Name ist", "pronunciacion": "main NA-me ist", "significado": "Mi nombre es"},
                {"palabra": "Freut mich", "pronunciacion": "FROYТ mish", "significado": "Mucho gusto"},
                {"palabra": "Wie geht es dir?", "pronunciacion": "vi GEH-t es dir", "significado": "¿Cómo estás?"},
            ],
            "frases": [
                {"frase": "Hallo, mein Name ist Klaus", "pronunciacion": "ha-lo main name ist klous", "traduccion": "Hola, mi nombre es Klaus"},
                {"frase": "Freut mich, dich kennenzulernen", "pronunciacion": "froyt mish dikh kenen-tsu-ler-nen", "traduccion": "Mucho gusto conocerte"},
                {"frase": "Mir geht es gut, danke", "pronunciacion": "mir geht es goot dan-ke", "traduccion": "Me va bien, gracias"},
            ],
            "dialogo": """Persona A: Hallo! Wie heißt du?
(¡Hola! ¿Cómo te llamas?)

Persona B: Hallo! Ich heiße Anna. Freut mich!
(¡Hola! Me llamo Anna. ¡Mucho gusto!)

Persona A: Wie geht es dir?
(¿Cómo estás?)

Persona B: Mir geht es sehr gut, danke!
(¡Me va muy bien, gracias!)"""
        }
    }
    
    def __init__(self):
        self.current_language = None
        self.user_data = {"progress": {}}
    
    def display_menu(self):
        """Menú principal."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}SISTEMA DE APRENDIZAJE DE IDIOMAS CON IA{Style.RESET_ALL}")
        print(f"{Fore.CYAN}(MODO DEMOSTRACIÓN - Sin conexión a API){Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.GREEN}Selecciona un idioma para aprender:{Style.RESET_ALL}")
        for i, (code, name) in enumerate(self.IDIOMAS.items(), 1):
            print(f"{i}. {name}")
        
        print(f"\n{Fore.GREEN}Opciones:{Style.RESET_ALL}")
        print("0. Salir")
        
        while True:
            try:
                choice = input(f"\n{Fore.YELLOW}Tu selección (0-6): {Style.RESET_ALL}").strip()
                if choice == "0":
                    return None
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(self.IDIOMAS):
                    lang_code = list(self.IDIOMAS.keys())[choice_idx]
                    self.current_language = lang_code
                    return lang_code
            except ValueError:
                pass
            print(f"{Fore.RED}Selección inválida. Intenta de nuevo.{Style.RESET_ALL}")
    
    def language_menu(self):
        """Menú para un idioma específico."""
        lang_name = self.IDIOMAS[self.current_language]
        
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.CYAN}APRENDIENDO: {lang_name}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            print(f"{Fore.GREEN}¿Qué quieres hacer?{Style.RESET_ALL}")
            print("1. Lección interactiva (RECOMENDADA)")
            print("2. Ver ejemplos de flashcards")
            print("3. Ver ejemplo de conversación")
            print("4. Ver información de ejercicios")
            print("5. Ver progreso")
            print("6. Volver al menú principal")
            
            choice = input(f"\n{Fore.YELLOW}Tu selección (1-6): {Style.RESET_ALL}").strip()
            
            if choice == "1":
                self.interactive_lesson()
            elif choice == "2":
                self.show_flashcards_demo()
            elif choice == "3":
                self.show_conversation_demo()
            elif choice == "4":
                self.show_exercises_demo()
            elif choice == "5":
                self.show_progress()
            elif choice == "6":
                break
            else:
                print(f"{Fore.RED}Opción inválida.{Style.RESET_ALL}")
    
    def interactive_lesson(self):
        """Lección interactiva."""
        print(f"\n{Fore.CYAN}LECCIÓN INTERACTIVA{Style.RESET_ALL}")
        print("Selecciona un nivel:")
        print("1. Principiante (Nivel A1)")
        print("2. Elemental (Nivel A2)")
        print("3. Intermedio (Nivel B1)")
        print("4. Intermedio-Alto (Nivel B2)")
        
        level_choice = input(f"{Fore.YELLOW}Tu selección (1-4): {Style.RESET_ALL}").strip()
        
        levels = {"1": "A1", "2": "A2", "3": "B1", "4": "B2"}
        level = levels.get(level_choice, "A1")
        lang_name = self.IDIOMAS[self.current_language]
        lang_code = self.current_language
        
        # Buscar lección disponible
        lesson_key = f"{lang_code}_{level}"
        
        if lesson_key not in self.LECCIONES_DEMO:
            print(f"\n{Fore.YELLOW}Demo disponible solo para A1 en algunos idiomas.{Style.RESET_ALL}")
            print("Mostrando lección A1 disponible...\n")
            # Buscar primera lección disponible
            for key in self.LECCIONES_DEMO:
                if key.startswith(lang_code):
                    lesson_key = key
                    break
        
        if lesson_key in self.LECCIONES_DEMO:
            lesson = self.LECCIONES_DEMO[lesson_key]
            self.display_lesson(lesson, lang_name, level)
            self.update_progress("lesson")
        else:
            print(f"{Fore.YELLOW}Contenido de demostración no disponible para este idioma/nivel.{Style.RESET_ALL}")
            print(f"{Fore.GREEN}En la versión completa, el sistema generará lecciones únicas con IA.{Style.RESET_ALL}\n")
    
    def display_lesson(self, lesson, lang_name, level):
        """Muestra una lección."""
        print(f"\n{Fore.GREEN}{'='*60}")
        print(f"NIVEL {level} - {lang_name.upper()}")
        print(f"{'='*60}\n")
        
        print(f"{Fore.CYAN}{lesson['titulo']}{Style.RESET_ALL}\n")
        
        print(f"{Fore.GREEN}VOCABULARIO CLAVE:{Style.RESET_ALL}")
        for i, word in enumerate(lesson['vocabulario'][:5], 1):
            print(f"{i}. {word['palabra']}")
            print(f"   Pronunciación: {word['pronunciacion']}")
            print(f"   Significado: {word['significado']}\n")
        
        print(f"{Fore.GREEN}FRASES ÚTILES:{Style.RESET_ALL}")
        for i, frase in enumerate(lesson['frases'][:3], 1):
            print(f"{i}. {frase['frase']}")
            print(f"   Pronunciación: {frase['pronunciacion']}")
            print(f"   Traducción: {frase['traduccion']}\n")
        
        print(f"{Fore.GREEN}DIÁLOGO DE EJEMPLO:{Style.RESET_ALL}")
        print(lesson['dialogo'] + "\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
    
    def show_flashcards_demo(self):
        """Demo de flashcards."""
        print(f"\n{Fore.CYAN}FLASHCARDS - PRÁCTICA DE VOCABULARIO{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Ejemplo de flashcard:{Style.RESET_ALL}\n")
        
        print("┌─────────────────────────────────────┐")
        print("│         FLASHCARD (Anverso)         │")
        print("│                                     │")
        print("│              HELLO                  │")
        print("│                                     │")
        print("└─────────────────────────────────────┘")
        print("              (Presiona espacio)")
        print("┌─────────────────────────────────────┐")
        print("│         FLASHCARD (Reverso)         │")
        print("│                                     │")
        print("│      HOLA / BUENOS DÍAS             │")
        print("│   Pronunciación: JE-lo              │")
        print("│  Ejemplo: Hello, how are you?       │")
        print("│          (Hola, ¿cómo estás?)       │")
        print("└─────────────────────────────────────┘\n")
        
        print(f"{Fore.YELLOW}En la versión completa:{Style.RESET_ALL}")
        print("• El sistema genera flashcards dinámicamente")
        print("• Implementa Spaced Repetition (revisiones espaciadas)")
        print("• Rastrea palabras aprendidas")
        print("• Sugiere cuándo revisar cada palabra\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
        self.update_progress("vocabulary")
    
    def show_conversation_demo(self):
        """Demo de conversación."""
        print(f"\n{Fore.CYAN}CONVERSACIÓN PRÁCTICA INTERACTIVA{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Ejemplo de conversación:{Style.RESET_ALL}\n")
        
        print(f"{Fore.CYAN}Tutor: ¿Hola! How are you today?{Style.RESET_ALL}")
        print("(¿Hola! ¿Cómo estás hoy?)\n")
        
        user_input = input(f"{Fore.YELLOW}Tú (escribe en español): {Style.RESET_ALL}")
        
        print(f"\n{Fore.CYAN}Tutor: That's great! I'm doing well too.{Style.RESET_ALL}")
        print("(¡Excelente! Yo también estoy bien.)\n")
        print(f"{Fore.YELLOW}Feedback: Excelente respuesta. Nota: 'Am' en 'I am' siempre va sin contracción al inicio.{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}En la versión completa:{Style.RESET_ALL}")
        print("• Conversación inteligente con IA")
        print("• Correcciones automáticas y amables")
        print("• Múltiples situaciones reales")
        print("• 5+ turnos de práctica por sesión\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
        self.update_progress("conversation")
    
    def show_exercises_demo(self):
        """Demo de ejercicios."""
        print(f"\n{Fore.CYAN}EJERCICIOS DE TRADUCCIÓN Y GRAMÁTICA{Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Ejemplo de ejercicio:{Style.RESET_ALL}\n")
        
        print("EJERCICIO 1: Traducción")
        print("─" * 40)
        print("Pregunta: Traduce al inglés:")
        print('"Me llamo Juan y tengo 25 años"\n')
        
        answer = input(f"{Fore.YELLOW}Tu respuesta: {Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}Respuesta correcta:{Style.RESET_ALL}")
        print('"My name is Juan and I am 25 years old"\n')
        
        print(f"{Fore.CYAN}Explicación gramatical:{Style.RESET_ALL}")
        print("• 'My name is' es la forma común de presentarse")
        print("• Para edad usamos 'I am' (not 'I have')")
        print("• 'years old' es una expresión común\n")
        
        print(f"{Fore.YELLOW}En la versión completa:{Style.RESET_ALL}")
        print("• 5 ejercicios variados por sesión")
        print("• Traducción, gramática, análisis")
        print("• Explicaciones detalladas")
        print("• Dificultad progresiva\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
        self.update_progress("exercises")
    
    def show_progress(self):
        """Muestra el progreso."""
        lang_name = self.IDIOMAS[self.current_language]
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"PROGRESO EN {lang_name.upper()}")
        print(f"{'='*60}\n")
        
        progress = self.user_data["progress"].get(self.current_language, {})
        
        if not progress:
            print(f"{Fore.YELLOW}Aún no tienes actividad registrada. ¡Comienza a aprender!{Style.RESET_ALL}\n")
            return
        
        print(f"{Fore.GREEN}Estadísticas:{Style.RESET_ALL}")
        print(f"  • Lecciones completadas: {progress.get('lessons', 0)}")
        print(f"  • Sesiones de vocabulario: {progress.get('vocabulary', 0)}")
        print(f"  • Prácticas de conversación: {progress.get('conversations', 0)}")
        print(f"  • Ejercicios realizados: {progress.get('exercises', 0)}")
        
        total = sum(progress.values())
        print(f"\n{Fore.CYAN}Total de actividades: {total}{Style.RESET_ALL}\n")
        
        input(f"{Fore.YELLOW}Presiona Enter para continuar...{Style.RESET_ALL}")
    
    def update_progress(self, activity_type):
        """Actualiza el progreso."""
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
    
    def run(self):
        """Ejecuta la aplicación."""
        try:
            while True:
                language = self.display_menu()
                if language is None:
                    print(f"\n{Fore.CYAN}¡Hasta luego! Sigue practicando. {Fore.GREEN}¡Adiós!{Style.RESET_ALL}\n")
                    break
                self.language_menu()
        except KeyboardInterrupt:
            print(f"\n{Fore.CYAN}Programa interrumpido.{Style.RESET_ALL}\n")


if __name__ == "__main__":
    app = DemoLanguageLearner()
    app.run()
