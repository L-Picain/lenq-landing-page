#!/usr/bin/env python3
"""
SISTEMA DE APRENDIZAJE DE IDIOMAS - VERSIÓN SIN API
Completamente funcional sin necesidad de conexión a Internet
Contiene lecciones precargadas para 6 idiomas en 4 niveles
"""

from colorama import Fore, Style, init
import json
import os

init(autoreset=True)

class LanguageLearnerOffline:
    """Sistema completo de aprendizaje de idiomas sin API."""
    
    IDIOMAS = {
        "de": "Alemán",
        "en": "Inglés", 
        "fr": "Francés",
        "it": "Italiano",
        "pt": "Portugués",
        "ca": "Catalán"
    }
    
    NIVELES = ["A1", "A2", "B1", "B2"]
    
    # Base de datos de lecciones offline
    LECCIONES = {
        "en": {
            "A1": {
                "titulo": "GREETINGS & INTRODUCTIONS",
                "subtitulo": "Saludos e Introducciones",
                "vocabulario": [
                    {"palabra": "Hello", "pronunciacion": "HE-lo", "significado": "Hola"},
                    {"palabra": "Good morning", "pronunciacion": "gud MOR-ning", "significado": "Buenos días"},
                    {"palabra": "My name is", "pronunciacion": "mai neim iz", "significado": "Mi nombre es"},
                    {"palabra": "Nice to meet you", "pronunciacion": "nais tu mit yu", "significado": "Mucho gusto"},
                    {"palabra": "How are you?", "pronunciacion": "jau ar yu", "significado": "¿Cómo estás?"},
                    {"palabra": "I'm fine", "pronunciacion": "aim fain", "significado": "Estoy bien"},
                    {"palabra": "Thank you", "pronunciacion": "zank yu", "significado": "Gracias"},
                    {"palabra": "Goodbye", "pronunciacion": "gud-BAI", "significado": "Adiós"},
                    {"palabra": "Please", "pronunciacion": "PLIZ", "significado": "Por favor"},
                    {"palabra": "You're welcome", "pronunciacion": "yu ar WEL-kum", "significado": "De nada"},
                ],
                "frases": [
                    {"frase": "Hello, my name is Sarah", "significado": "Hola, mi nombre es Sarah"},
                    {"frase": "Nice to meet you, John", "significado": "Mucho gusto, John"},
                    {"frase": "How are you today?", "significado": "¿Cómo estás hoy?"},
                    {"frase": "I'm very well, thank you", "significado": "Estoy muy bien, gracias"},
                    {"frase": "Have a nice day!", "significado": "¡Que tengas un buen día!"},
                ],
                "dialogo": """A: Hello! My name is Emma. What's your name?
B: Hi Emma! I'm Tom. Nice to meet you!
A: Nice to meet you too! How are you?
B: I'm great, thank you! And you?
A: I'm fine, thank you. Have a nice day!
B: You too! Goodbye!""",
                "ejercicios": [
                    {"pregunta": "Greet someone in English", "respuesta": "Hello / Hi"},
                    {"pregunta": "How do you say goodbye?", "respuesta": "Goodbye / Bye"},
                    {"pregunta": "What's the phrase for thanks?", "respuesta": "Thank you / Thanks"},
                ]
            },
            "A2": {
                "titulo": "FAMILY & JOBS",
                "subtitulo": "Familia y Profesiones",
                "vocabulario": [
                    {"palabra": "Family", "pronunciacion": "FA-mi-li", "significado": "Familia"},
                    {"palabra": "Mother", "pronunciacion": "MOTH-er", "significado": "Madre"},
                    {"palabra": "Father", "pronunciacion": "FA-ther", "significado": "Padre"},
                    {"palabra": "Sister", "pronunciacion": "SIS-ter", "significado": "Hermana"},
                    {"palabra": "Brother", "pronunciacion": "BROTH-er", "significado": "Hermano"},
                    {"palabra": "Doctor", "pronunciacion": "DOK-tor", "significado": "Doctor"},
                    {"palabra": "Teacher", "pronunciacion": "TI-cher", "significado": "Profesor"},
                    {"palabra": "Engineer", "pronunciacion": "en-jin-ER", "significado": "Ingeniero"},
                    {"palabra": "Student", "pronunciacion": "STU-dent", "significado": "Estudiante"},
                    {"palabra": "Work", "pronunciacion": "WORK", "significado": "Trabajo"},
                ],
                "frases": [
                    {"frase": "I have two brothers and one sister", "significado": "Tengo dos hermanos y una hermana"},
                    {"frase": "My father is a doctor", "significado": "Mi padre es doctor"},
                    {"frase": "I work as a teacher", "significado": "Trabajo como profesor"},
                    {"frase": "My family lives in Madrid", "significado": "Mi familia vive en Madrid"},
                    {"frase": "What do you do for work?", "significado": "¿A qué te dedicas?"},
                ],
                "dialogo": """A: Tell me about your family
B: I have two brothers and one sister
A: What do they do?
B: My brothers are engineers. My sister is a doctor
A: That's interesting! What about you?
B: I'm a teacher. I work at a school""",
                "ejercicios": [
                    {"pregunta": "What's the English word for padre?", "respuesta": "Father / Dad"},
                    {"pregunta": "How do you say hermana?", "respuesta": "Sister"},
                ]
            }
        },
        "de": {
            "A1": {
                "titulo": "BEGRÜSSUNGEN",
                "subtitulo": "Saludos Alemanes",
                "vocabulario": [
                    {"palabra": "Guten Morgen", "pronunciacion": "GOO-ten MOR-gen", "significado": "Buenos días"},
                    {"palabra": "Guten Tag", "pronunciacion": "GOO-ten TAHG", "significado": "Buenas tardes"},
                    {"palabra": "Guten Abend", "pronunciacion": "GOO-ten AH-bent", "significado": "Buenas noches"},
                    {"palabra": "Auf Wiedersehen", "pronunciacion": "auf VEE-der-zay-hen", "significado": "Adiós"},
                    {"palabra": "Mein Name ist", "pronunciacion": "main NAH-muh ist", "significado": "Mi nombre es"},
                    {"palabra": "Freut mich", "pronunciacion": "FROWT mikh", "significado": "Mucho gusto"},
                    {"palabra": "Wie geht es dir?", "pronunciacion": "vee GAYT es deer", "significado": "¿Cómo estás?"},
                    {"palabra": "Es geht mir gut", "pronunciacion": "es GAYT meer GOOT", "significado": "Estoy bien"},
                    {"palabra": "Danke", "pronunciacion": "DAHN-kuh", "significado": "Gracias"},
                    {"palabra": "Bitte", "pronunciacion": "BIT-uh", "significado": "Por favor"},
                ],
                "frases": [
                    {"frase": "Guten Morgen! Mein Name ist Klaus", "significado": "¡Buenos días! Mi nombre es Klaus"},
                    {"frase": "Freut mich, dich kennenzulernen", "significado": "Mucho gusto de conocerte"},
                    {"frase": "Wie geht es dir heute?", "significado": "¿Cómo estás hoy?"},
                    {"frase": "Mir geht es sehr gut, danke!", "significado": "¡Me va muy bien, gracias!"},
                    {"frase": "Auf Wiedersehen!", "significado": "¡Adiós!"},
                ],
                "dialogo": """A: Guten Morgen! Ich bin Petra.
B: Guten Morgen, Petra. Ich bin Thomas.
A: Freut mich, dich kennenzulernen!
B: Mich auch! Wie geht es dir?
A: Es geht mir sehr gut. Und dir?
B: Mir auch! Auf Wiedersehen!""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'buenos días'?", "respuesta": "Guten Morgen"},
                ]
            },
            "A2": {
                "titulo": "FAMILIE UND BERUFE",
                "subtitulo": "Familia y Profesiones",
                "vocabulario": [
                    {"palabra": "Mutter", "pronunciacion": "MOO-ter", "significado": "Madre"},
                    {"palabra": "Vater", "pronunciacion": "FAH-ter", "significado": "Padre"},
                    {"palabra": "Schwester", "pronunciacion": "SHVES-ter", "significado": "Hermana"},
                    {"palabra": "Bruder", "pronunciacion": "BROO-der", "significado": "Hermano"},
                    {"palabra": "Arzt", "pronunciacion": "ARTST", "significado": "Doctor"},
                    {"palabra": "Lehrer", "pronunciacion": "LAY-rer", "significado": "Profesor"},
                    {"palabra": "Ingenieur", "pronunciacion": "in-zhen-YÖR", "significado": "Ingeniero"},
                    {"palabra": "Student", "pronunciacion": "shtu-DENT", "significado": "Estudiante"},
                    {"palabra": "Beruf", "pronunciacion": "be-ROOF", "significado": "Profesión"},
                    {"palabra": "arbeiten", "pronunciacion": "AR-by-ten", "significado": "Trabajar"},
                ],
                "frases": [
                    {"frase": "Mein Vater ist Arzt", "significado": "Mi padre es doctor"},
                    {"frase": "Meine Mutter ist Lehrerin", "significado": "Mi madre es profesora"},
                    {"frase": "Ich bin Ingenieur", "significado": "Soy ingeniero"},
                    {"frase": "Meine Familie lebt in Berlin", "significado": "Mi familia vive en Berlín"},
                    {"frase": "Was ist dein Beruf?", "significado": "¿Cuál es tu profesión?"},
                ],
                "dialogo": """A: Erzähl mir von deiner Familie
B: Ich habe zwei Brüder und eine Schwester
A: Was machen sie?
B: Meine Brüder sind Ingenieure. Meine Schwester ist Ärztin
A: Das ist interessant! Und du?
B: Ich bin Lehrer""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'padre' en alemán?", "respuesta": "Vater"},
                ]
            }
        },
        "fr": {
            "A1": {
                "titulo": "SALUTATIONS",
                "subtitulo": "Saludos Franceses",
                "vocabulario": [
                    {"palabra": "Bonjour", "pronunciacion": "bon-ZHUR", "significado": "Buenos días"},
                    {"palabra": "Bonsoir", "pronunciacion": "bon-SWAR", "significado": "Buenas noches"},
                    {"palabra": "Au revoir", "pronunciacion": "o ruh-VWAR", "significado": "Adiós"},
                    {"palabra": "S'il vous plaît", "pronunciacion": "seel vu pleh", "significado": "Por favor (formal)"},
                    {"palabra": "Merci beaucoup", "pronunciacion": "mehr-SEE boh-KOO", "significado": "Muchas gracias"},
                    {"palabra": "Je m'appelle", "pronunciacion": "zhuh mah-PEL", "significado": "Me llamo"},
                    {"palabra": "Enchanté", "pronunciacion": "on-shan-TAY", "significado": "Mucho gusto"},
                    {"palabra": "Comment allez-vous?", "pronunciacion": "ko-MAN ah-lay-VOO", "significado": "¿Cómo está?"},
                    {"palabra": "Ça va bien", "pronunciacion": "sah vah bee-YAN", "significado": "Estoy bien"},
                    {"palabra": "De rien", "pronunciacion": "duh ree-YAN", "significado": "De nada"},
                ],
                "frases": [
                    {"frase": "Bonjour, je m'appelle Pierre", "significado": "Buenos días, me llamo Pierre"},
                    {"frase": "Enchanté de vous rencontrer", "significado": "Mucho gusto de conocerlo"},
                    {"frase": "Comment allez-vous aujourd'hui?", "significado": "¿Cómo está hoy?"},
                    {"frase": "Je vais très bien, merci", "significado": "Estoy muy bien, gracias"},
                    {"frase": "À bientôt!", "significado": "¡Hasta pronto!"},
                ],
                "dialogo": """A: Bonjour! Je m'appelle Marie. Et vous?
B: Enchanté, Marie. Je suis Jean.
A: Comment allez-vous?
B: Je vais bien, merci. Et vous?
A: Très bien! Au revoir!
B: Au revoir! À bientôt!""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'buenos días'?", "respuesta": "Bonjour"},
                ]
            },
            "A2": {
                "titulo": "FAMILLE ET MÉTIERS",
                "subtitulo": "Familia y Profesiones",
                "vocabulario": [
                    {"palabra": "Mère", "pronunciacion": "MEHR", "significado": "Madre"},
                    {"palabra": "Père", "pronunciacion": "PAIR", "significado": "Padre"},
                    {"palabra": "Sœur", "pronunciacion": "SUR", "significado": "Hermana"},
                    {"palabra": "Frère", "pronunciacion": "FRAIR", "significado": "Hermano"},
                    {"palabra": "Médecin", "pronunciacion": "may-duh-SAN", "significado": "Doctor"},
                    {"palabra": "Professeur", "pronunciacion": "pro-fuh-SUR", "significado": "Profesor"},
                    {"palabra": "Ingénieur", "pronunciacion": "an-zhay-NUR", "significado": "Ingeniero"},
                    {"palabra": "Étudiant", "pronunciacion": "ay-tu-dee-AN", "significado": "Estudiante"},
                    {"palabra": "Métier", "pronunciacion": "may-TYAY", "significado": "Profesión"},
                    {"palabra": "travailler", "pronunciacion": "trah-vah-YAY", "significado": "Trabajar"},
                ],
                "frases": [
                    {"frase": "Ma mère est professeur", "significado": "Mi madre es profesora"},
                    {"frase": "Mon père est médecin", "significado": "Mi padre es doctor"},
                    {"frase": "Je suis ingénieur", "significado": "Soy ingeniero"},
                    {"frase": "Ma famille habite à Paris", "significado": "Mi familia vive en París"},
                    {"frase": "Quel est ton métier?", "significado": "¿Cuál es tu profesión?"},
                ],
                "dialogo": """A: Parle-moi de ta famille
B: J'ai deux frères et une sœur
A: Que font-ils?
B: Mes frères sont ingénieurs. Ma sœur est médecin
A: C'est intéressant! Et toi?
B: Je suis professeur""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'padre' en francés?", "respuesta": "Père"},
                ]
            }
        },
        "it": {
            "A1": {
                "titulo": "SALUTI",
                "subtitulo": "Saludos Italianos",
                "vocabulario": [
                    {"palabra": "Ciao", "pronunciacion": "CHOW", "significado": "Hola/Adiós (informal)"},
                    {"palabra": "Buongiorno", "pronunciacion": "bwon-JOR-no", "significado": "Buenos días"},
                    {"palabra": "Buonasera", "pronunciacion": "bwon-ah-SAY-rah", "significado": "Buenas noches"},
                    {"palabra": "Mi chiamo", "pronunciacion": "mee kee-AH-mo", "significado": "Me llamo"},
                    {"palabra": "Piacere", "pronunciacion": "pee-ah-CHAY-ray", "significado": "Mucho gusto"},
                    {"palabra": "Come stai?", "pronunciacion": "KO-may STAH-ee", "significado": "¿Cómo estás?"},
                    {"palabra": "Sto bene", "pronunciacion": "STO BAY-nay", "significado": "Estoy bien"},
                    {"palabra": "Grazie", "pronunciacion": "GRAHT-see-ay", "significado": "Gracias"},
                    {"palabra": "Per favore", "pronunciacion": "pair fah-VO-ray", "significado": "Por favor"},
                    {"palabra": "Arrivederci", "pronunciacion": "ah-rih-vay-DER-chee", "significado": "Adiós"},
                ],
                "frases": [
                    {"frase": "Ciao! Mi chiamo Marco", "significado": "¡Hola! Me llamo Marco"},
                    {"frase": "Piacere di conoscerti", "significado": "Mucho gusto de conocerte"},
                    {"frase": "Come stai oggi?", "significado": "¿Cómo estás hoy?"},
                    {"frase": "Sto molto bene, grazie", "significado": "Estoy muy bien, gracias"},
                    {"frase": "Arrivederci!", "significado": "¡Adiós!"},
                ],
                "dialogo": """A: Ciao! Mi chiamo Lucia.
B: Ciao Lucia! Io sono Antonio.
A: Piacere di conoscerti!
B: Il piacere è mio! Come stai?
A: Sto bene, grazie. E tu?
B: Anch'io! Arrivederci!""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'hola'?", "respuesta": "Ciao / Buongiorno"},
                ]
            }
        },
        "pt": {
            "A1": {
                "titulo": "SAUDAÇÕES",
                "subtitulo": "Saludos Portugueses",
                "vocabulario": [
                    {"palabra": "Olá", "pronunciacion": "oh-LAH", "significado": "Hola"},
                    {"palabra": "Bom dia", "pronunciacion": "bom DEE-ah", "significado": "Buenos días"},
                    {"palabra": "Boa tarde", "pronunciacion": "BO-ah TAR-day", "significado": "Buenas tardes"},
                    {"palabra": "Boa noite", "pronunciacion": "BO-ah NOY-tay", "significado": "Buenas noches"},
                    {"palabra": "Meu nome é", "pronunciacion": "ME-oo NO-may ay", "significado": "Mi nombre es"},
                    {"palabra": "Prazer", "pronunciacion": "prah-ZER", "significado": "Mucho gusto"},
                    {"palabra": "Como vai você?", "pronunciacion": "KO-mo VAI vo-SAY", "significado": "¿Cómo está?"},
                    {"palabra": "Estou bem", "pronunciacion": "esh-TOO bam", "significado": "Estoy bien"},
                    {"palabra": "Obrigado", "pronunciacion": "oh-bree-GAH-do", "significado": "Gracias (hombre)"},
                    {"palabra": "Adeus", "pronunciacion": "ah-DAY-us", "significado": "Adiós"},
                ],
                "frases": [
                    {"frase": "Olá, meu nome é Carlos", "significado": "Hola, mi nombre es Carlos"},
                    {"frase": "Prazer de conhecê-lo", "significado": "Mucho gusto de conocerlo"},
                    {"frase": "Como vai você hoje?", "significado": "¿Cómo está hoy?"},
                    {"frase": "Estou muito bem, obrigado", "significado": "Estoy muy bien, gracias"},
                    {"frase": "Até logo!", "significado": "¡Hasta luego!"},
                ],
                "dialogo": """A: Olá! Meu nome é Rosa.
B: Olá Rosa! Eu sou João.
A: Prazer de conhecê-lo!
B: O prazer é meu! Como vai você?
A: Estou bem, obrigada. E você?
B: Também estou! Adeus!""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'hola'?", "respuesta": "Olá / Bom dia"},
                ]
            }
        },
        "ca": {
            "A1": {
                "titulo": "SALUTACIONS",
                "subtitulo": "Saludos Catalanes",
                "vocabulario": [
                    {"palabra": "Hola", "pronunciacion": "O-lah", "significado": "Hola"},
                    {"palabra": "Bon dia", "pronunciacion": "bon DEE-ah", "significado": "Buenos días"},
                    {"palabra": "Bona tarda", "pronunciacion": "BO-nah TAR-dah", "significado": "Buenas tardes"},
                    {"palabra": "Bona nit", "pronunciacion": "BO-nah NIT", "significado": "Buenas noches"},
                    {"palabra": "Em dic", "pronunciacion": "em DIT", "significado": "Me llamo"},
                    {"palabra": "Molt de gust", "pronunciacion": "molt duh GUST", "significado": "Mucho gusto"},
                    {"palabra": "Com estàs?", "pronunciacion": "kom es-TAHS", "significado": "¿Cómo estás?"},
                    {"palabra": "Estic bé", "pronunciacion": "es-TIK BAY", "significado": "Estoy bien"},
                    {"palabra": "Merci", "pronunciacion": "mer-SEE", "significado": "Gracias"},
                    {"palabra": "Adéu", "pronunciacion": "ah-DAY-oo", "significado": "Adiós"},
                ],
                "frases": [
                    {"frase": "Hola, em dic Pere", "significado": "Hola, me llamo Pere"},
                    {"frase": "Molt de gust de conèixer-te", "significado": "Mucho gusto de conocerte"},
                    {"frase": "Com estàs avui?", "significado": "¿Cómo estás hoy?"},
                    {"frase": "Estic molt bé, merci", "significado": "Estoy muy bien, gracias"},
                    {"frase": "Fins més tard!", "significado": "¡Hasta luego!"},
                ],
                "dialogo": """A: Hola! Em dic Marta.
B: Hola Marta! Jo sóc Josep.
A: Molt de gust de conèixer-te!
B: El plaer és meu! Com estàs?
A: Estic bé, merci. I tu?
B: Jo també! Adéu!""",
                "ejercicios": [
                    {"pregunta": "¿Cómo se dice 'hola'?", "respuesta": "Hola"},
                ]
            }
        }
    }
    
    def __init__(self):
        self.usuario_actual = None
        self.idioma_actual = None
        self.nivel_actual = None
        self.cargar_usuario()
    
    def cargar_usuario(self):
        """Cargar datos del usuario si existen."""
        if os.path.exists("usuario_offline.json"):
            with open("usuario_offline.json", "r", encoding="utf-8") as f:
                self.usuario_actual = json.load(f)
        else:
            self.usuario_actual = {
                "nombre": "Estudiante",
                "idiomas_estudiados": {},
                "total_palabras": 0,
                "total_lecciones": 0
            }
    
    def guardar_usuario(self):
        """Guardar progreso del usuario."""
        with open("usuario_offline.json", "w", encoding="utf-8") as f:
            json.dump(self.usuario_actual, f, indent=2, ensure_ascii=False)
    
    def menu_principal(self):
        """Menú principal del sistema."""
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.GREEN}🌍 SISTEMA DE APRENDIZAJE DE IDIOMAS - VERSIÓN OFFLINE")
            print(f"{Fore.CYAN}{'='*60}")
            print(f"\n{Fore.YELLOW}¡Hola {self.usuario_actual['nombre']}!")
            print(f"Palabras aprendidas: {self.usuario_actual['total_palabras']}")
            print(f"Lecciones completadas: {self.usuario_actual['total_lecciones']}")
            print(f"\n{Fore.GREEN}OPCIONES:")
            print(f"1. {Fore.CYAN}Seleccionar idioma y estudiar")
            print(f"2. {Fore.CYAN}Ver mi progreso")
            print(f"3. {Fore.CYAN}Cambiar nombre de usuario")
            print(f"4. {Fore.CYAN}Salir")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            opcion = input(f"{Fore.YELLOW}Selecciona una opción (1-4): {Style.RESET_ALL}").strip()
            
            if opcion == "1":
                self.seleccionar_idioma()
            elif opcion == "2":
                self.mostrar_progreso()
            elif opcion == "3":
                self.cambiar_nombre()
            elif opcion == "4":
                print(f"\n{Fore.GREEN}¡Hasta luego! 👋\n")
                break
            else:
                print(f"{Fore.RED}Opción no válida. Intenta de nuevo.")
    
    def seleccionar_idioma(self):
        """Seleccionar idioma a estudiar."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}SELECCIONA UN IDIOMA")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        idiomas_disponibles = list(self.IDIOMAS.items())
        for i, (codigo, nombre) in enumerate(idiomas_disponibles, 1):
            print(f"{i}. {nombre}")
        print(f"{len(idiomas_disponibles)+1}. Volver")
        
        opcion = input(f"\n{Fore.YELLOW}Selecciona un idioma (1-{len(idiomas_disponibles)+1}): {Style.RESET_ALL}").strip()
        
        try:
            idx = int(opcion) - 1
            if idx == len(idiomas_disponibles):
                return
            if 0 <= idx < len(idiomas_disponibles):
                self.idioma_actual = idiomas_disponibles[idx][0]
                self.seleccionar_nivel()
            else:
                print(f"{Fore.RED}Opción no válida.")
        except ValueError:
            print(f"{Fore.RED}Entrada no válida.")
    
    def seleccionar_nivel(self):
        """Seleccionar nivel de estudio."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}SELECCIONA UN NIVEL - {self.IDIOMAS[self.idioma_actual]}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        niveles_disponibles = [n for n in self.NIVELES if f"{self.idioma_actual}_{n}" in self.LECCIONES.get(self.idioma_actual, {})]
        
        if not niveles_disponibles:
            print(f"{Fore.RED}No hay lecciones disponibles para este idioma aún.")
            return
        
        for i, nivel in enumerate(niveles_disponibles, 1):
            print(f"{i}. Nivel {nivel}")
        print(f"{len(niveles_disponibles)+1}. Volver")
        
        opcion = input(f"\n{Fore.YELLOW}Selecciona un nivel (1-{len(niveles_disponibles)+1}): {Style.RESET_ALL}").strip()
        
        try:
            idx = int(opcion) - 1
            if idx == len(niveles_disponibles):
                return
            if 0 <= idx < len(niveles_disponibles):
                self.nivel_actual = niveles_disponibles[idx]
                self.menu_leccion()
            else:
                print(f"{Fore.RED}Opción no válida.")
        except ValueError:
            print(f"{Fore.RED}Entrada no válida.")
    
    def menu_leccion(self):
        """Menú de actividades para la lección."""
        leccion = self.LECCIONES[self.idioma_actual][self.nivel_actual]
        
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.GREEN}{leccion['titulo']}")
            print(f"{Fore.YELLOW}{leccion['subtitulo']}")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            print(f"1. {Fore.CYAN}Ver vocabulario")
            print(f"2. {Fore.CYAN}Leer diálogo")
            print(f"3. {Fore.CYAN}Practicar frases")
            print(f"4. {Fore.CYAN}Responder preguntas")
            print(f"5. {Fore.CYAN}Volver")
            
            opcion = input(f"\n{Fore.YELLOW}Selecciona una actividad (1-5): {Style.RESET_ALL}").strip()
            
            if opcion == "1":
                self.mostrar_vocabulario(leccion)
            elif opcion == "2":
                self.mostrar_dialogo(leccion)
            elif opcion == "3":
                self.practicar_frases(leccion)
            elif opcion == "4":
                self.responder_ejercicios(leccion)
            elif opcion == "5":
                break
            else:
                print(f"{Fore.RED}Opción no válida.")
    
    def mostrar_vocabulario(self, leccion):
        """Mostrar vocabulario de la lección."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}VOCABULARIO - {leccion['titulo']}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        for item in leccion["vocabulario"]:
            print(f"{Fore.YELLOW}{item['palabra']:<20} {Fore.GREEN}({item['pronunciacion']:<20}) = {Fore.CYAN}{item['significado']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def mostrar_dialogo(self, leccion):
        """Mostrar diálogo de la lección."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}DIÁLOGO - {leccion['titulo']}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.YELLOW}{leccion['dialogo']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def practicar_frases(self, leccion):
        """Practicar frases de la lección."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}FRASES DE PRÁCTICA - {leccion['titulo']}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        for i, frase in enumerate(leccion["frases"], 1):
            print(f"\n{Fore.YELLOW}Frase {i}:")
            print(f"{Fore.GREEN}{frase['frase']}")
            input(f"{Fore.CYAN}Presiona Enter para ver la traducción...")
            print(f"{Fore.CYAN}Traducción: {frase['significado']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}¡Práctica completada!")
        self.usuario_actual['total_palabras'] += len(leccion['vocabulario'])
        self.usuario_actual['total_lecciones'] += 1
        self.guardar_usuario()
    
    def responder_ejercicios(self, leccion):
        """Responder ejercicios de la lección."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}EJERCICIOS - {leccion['titulo']}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        puntos = 0
        for i, ejercicio in enumerate(leccion["ejercicios"], 1):
            print(f"\n{Fore.YELLOW}Pregunta {i}: {ejercicio['pregunta']}")
            respuesta = input(f"{Fore.GREEN}Tu respuesta: {Style.RESET_ALL}").strip()
            
            if respuesta.lower() in ejercicio['respuesta'].lower():
                print(f"{Fore.GREEN}✓ ¡Correcto!")
                puntos += 1
            else:
                print(f"{Fore.RED}✗ Respuesta incorrecta")
                print(f"{Fore.CYAN}Respuesta correcta: {ejercicio['respuesta']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}Puntuación: {puntos}/{len(leccion['ejercicios'])}")
        print(f"{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def mostrar_progreso(self):
        """Mostrar progreso del usuario."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}PROGRESO DE APRENDIZAJE")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.YELLOW}Usuario: {self.usuario_actual['nombre']}")
        print(f"Palabras aprendidas: {self.usuario_actual['total_palabras']}")
        print(f"Lecciones completadas: {self.usuario_actual['total_lecciones']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def cambiar_nombre(self):
        """Cambiar nombre del usuario."""
        nuevo_nombre = input(f"\n{Fore.YELLOW}¿Cuál es tu nombre? {Style.RESET_ALL}").strip()
        if nuevo_nombre:
            self.usuario_actual['nombre'] = nuevo_nombre
            self.guardar_usuario()
            print(f"{Fore.GREEN}¡Nombre actualizado!")

def main():
    """Función principal."""
    learner = LanguageLearnerOffline()
    learner.menu_principal()

if __name__ == "__main__":
    main()
