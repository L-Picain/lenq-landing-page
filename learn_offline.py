#!/usr/bin/env python3
"""
SISTEMA COMPLETO DE APRENDIZAJE DE IDIOMAS - VERSIÓN OFFLINE
Sin API, sin Internet, completamente funcional
"""

from colorama import Fore, Style, init
import json
import os

init(autoreset=True)

class LanguageLearnerOffline:
    """Sistema de aprendizaje offline con lecciones precargadas."""
    
    def __init__(self):
        self.usuario = {"nombre": "Estudiante", "palabras": 0, "lecciones": 0}
        self.cargar_usuario()
        
        # Base de datos de lecciones
        self.lecciones = self.cargar_lecciones()
    
    def cargar_lecciones(self):
        """Cargar todas las lecciones disponibles."""
        return {
            "Inglés": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Hello": ("HE-lo", "Hola"),
                        "Good morning": ("gud MOR-ning", "Buenos días"),
                        "Good afternoon": ("gud AF-ter-nun", "Buenas tardes"),
                        "Good evening": ("gud I-vning", "Buenas noches"),
                        "How are you?": ("jau ar yu", "¿Cómo estás?"),
                        "I'm fine": ("aim FAIN", "Estoy bien"),
                        "Thank you": ("ZANK yu", "Gracias"),
                        "Goodbye": ("gud-BYE", "Adiós"),
                        "Nice to meet you": ("nais tu MIT yu", "Mucho gusto"),
                        "My name is": ("mai NEIM iz", "Mi nombre es"),
                    },
                    "frases": [
                        ("Hello, my name is Sarah", "Hola, mi nombre es Sarah"),
                        ("Good morning, how are you?", "Buenos días, ¿cómo estás?"),
                        ("I'm fine, thank you. And you?", "Estoy bien, gracias. ¿Y tú?"),
                        ("Nice to meet you, John!", "¡Mucho gusto, John!"),
                        ("Have a nice day!", "¡Que tengas un buen día!"),
                    ],
                    "dialogo": "A: Hello! What's your name?\nB: Hi, I'm Emma. Nice to meet you!\nA: Nice to meet you too! How are you?\nB: I'm very well, thank you!",
                    "ejercicios": [
                        ("¿Cómo se dice 'hola'?", "Hello"),
                        ("¿Cómo se dice 'gracias'?", "Thank you"),
                        ("¿Cómo se dice 'adiós'?", "Goodbye"),
                    ]
                },
                "Familia y Trabajo": {
                    "vocabulario": {
                        "Family": ("FA-mi-li", "Familia"),
                        "Mother": ("MOTH-er", "Madre"),
                        "Father": ("FAH-ther", "Padre"),
                        "Sister": ("SIS-ter", "Hermana"),
                        "Brother": ("BROTH-er", "Hermano"),
                        "Doctor": ("DOK-tor", "Doctor"),
                        "Teacher": ("TI-cher", "Profesor"),
                        "Engineer": ("en-jin-ER", "Ingeniero"),
                        "Work": ("WORK", "Trabajo"),
                        "Study": ("STUD-i", "Estudiar"),
                    },
                    "frases": [
                        ("I have two brothers and one sister", "Tengo dos hermanos y una hermana"),
                        ("My father is a doctor", "Mi padre es doctor"),
                        ("I work as a teacher", "Trabajo como profesor"),
                        ("My family lives in London", "Mi familia vive en Londres"),
                        ("What do you do?", "¿A qué te dedicas?"),
                    ],
                    "dialogo": "A: Tell me about your family\nB: I have two brothers and one sister\nA: What do they do?\nB: My brothers are engineers. My sister is a doctor\nA: What about you?\nB: I'm a teacher",
                    "ejercicios": [
                        ("¿Cómo se dice 'padre'?", "Father"),
                        ("¿Cómo se dice 'hermana'?", "Sister"),
                        ("¿Cómo se dice 'trabajo'?", "Work"),
                    ]
                }
            },
            "Alemán": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Guten Morgen": ("GOO-ten MOR-gen", "Buenos días"),
                        "Guten Tag": ("GOO-ten TAHG", "Buenas tardes"),
                        "Guten Abend": ("GOO-ten AH-bent", "Buenas noches"),
                        "Auf Wiedersehen": ("auf VEE-der-zay-hen", "Adiós"),
                        "Mein Name ist": ("main NAH-muh ist", "Mi nombre es"),
                        "Freut mich": ("FROWT mikh", "Mucho gusto"),
                        "Wie geht es dir?": ("vee GAYT es DEER", "¿Cómo estás?"),
                        "Es geht mir gut": ("es GAYT meer GOOT", "Estoy bien"),
                        "Danke": ("DAHN-kuh", "Gracias"),
                        "Bitte": ("BIT-uh", "Por favor"),
                    },
                    "frases": [
                        ("Guten Morgen! Mein Name ist Klaus", "¡Buenos días! Mi nombre es Klaus"),
                        ("Freut mich, dich kennenzulernen", "Mucho gusto de conocerte"),
                        ("Wie geht es dir heute?", "¿Cómo estás hoy?"),
                        ("Mir geht es sehr gut, danke!", "¡Me va muy bien, gracias!"),
                        ("Auf Wiedersehen!", "¡Adiós!"),
                    ],
                    "dialogo": "A: Guten Morgen! Ich bin Petra.\nB: Guten Morgen, Petra. Ich bin Thomas.\nA: Freut mich, dich kennenzulernen!\nB: Wie geht es dir?\nA: Es geht mir sehr gut!",
                    "ejercicios": [
                        ("¿Cómo se dice 'buenos días'?", "Guten Morgen"),
                        ("¿Cómo se dice 'gracias'?", "Danke"),
                        ("¿Cómo se dice 'adiós'?", "Auf Wiedersehen"),
                    ]
                },
                "Familia y Profesiones": {
                    "vocabulario": {
                        "Mutter": ("MOO-ter", "Madre"),
                        "Vater": ("FAH-ter", "Padre"),
                        "Schwester": ("SHVES-ter", "Hermana"),
                        "Bruder": ("BROO-der", "Hermano"),
                        "Arzt": ("ARTST", "Doctor"),
                        "Lehrer": ("LAY-rer", "Profesor"),
                        "Ingenieur": ("in-zhen-YÖR", "Ingeniero"),
                        "Student": ("shtu-DENT", "Estudiante"),
                        "Beruf": ("be-ROOF", "Profesión"),
                        "arbeiten": ("AR-by-ten", "Trabajar"),
                    },
                    "frases": [
                        ("Mein Vater ist Arzt", "Mi padre es doctor"),
                        ("Meine Mutter ist Lehrerin", "Mi madre es profesora"),
                        ("Ich bin Ingenieur", "Soy ingeniero"),
                        ("Meine Familie lebt in Berlin", "Mi familia vive en Berlín"),
                        ("Was ist dein Beruf?", "¿Cuál es tu profesión?"),
                    ],
                    "dialogo": "A: Erzähl mir von deiner Familie\nB: Ich habe zwei Brüder und eine Schwester\nA: Was machen sie?\nB: Meine Brüder sind Ingenieure. Meine Schwester ist Ärztin",
                    "ejercicios": [
                        ("¿Cómo se dice 'padre'?", "Vater"),
                        ("¿Cómo se dice 'hermana'?", "Schwester"),
                        ("¿Cómo se dice 'trabajo'?", "arbeiten"),
                    ]
                }
            },
            "Francés": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Bonjour": ("bon-ZHUR", "Buenos días"),
                        "Bonsoir": ("bon-SWAR", "Buenas noches"),
                        "Au revoir": ("o ruh-VWAR", "Adiós"),
                        "S'il vous plaît": ("seel vu PLEH", "Por favor"),
                        "Merci beaucoup": ("mehr-SEE boh-KOO", "Muchas gracias"),
                        "Je m'appelle": ("zhuh mah-PEL", "Me llamo"),
                        "Enchanté": ("on-shan-TAY", "Mucho gusto"),
                        "Comment allez-vous?": ("ko-MAN ah-lay-VOO", "¿Cómo está?"),
                        "Ça va bien": ("sah vah bee-YAN", "Estoy bien"),
                        "De rien": ("duh ree-YAN", "De nada"),
                    },
                    "frases": [
                        ("Bonjour, je m'appelle Pierre", "Buenos días, me llamo Pierre"),
                        ("Enchanté de vous rencontrer", "Mucho gusto de conocerlo"),
                        ("Comment allez-vous aujourd'hui?", "¿Cómo está hoy?"),
                        ("Je vais très bien, merci", "Estoy muy bien, gracias"),
                        ("À bientôt!", "¡Hasta pronto!"),
                    ],
                    "dialogo": "A: Bonjour! Je m'appelle Marie. Et vous?\nB: Enchanté, Marie. Je suis Jean.\nA: Comment allez-vous?\nB: Je vais bien, merci. Et vous?\nA: Très bien!",
                    "ejercicios": [
                        ("¿Cómo se dice 'buenos días'?", "Bonjour"),
                        ("¿Cómo se dice 'gracias'?", "Merci"),
                        ("¿Cómo se dice 'adiós'?", "Au revoir"),
                    ]
                },
                "Familia y Profesiones": {
                    "vocabulario": {
                        "Mère": ("MEHR", "Madre"),
                        "Père": ("PAIR", "Padre"),
                        "Sœur": ("SUR", "Hermana"),
                        "Frère": ("FRAIR", "Hermano"),
                        "Médecin": ("may-duh-SAN", "Doctor"),
                        "Professeur": ("pro-fuh-SUR", "Profesor"),
                        "Ingénieur": ("an-zhay-NUR", "Ingeniero"),
                        "Étudiant": ("ay-tu-dee-AN", "Estudiante"),
                        "Métier": ("may-TYAY", "Profesión"),
                        "travailler": ("trah-vah-YAY", "Trabajar"),
                    },
                    "frases": [
                        ("Ma mère est professeur", "Mi madre es profesora"),
                        ("Mon père est médecin", "Mi padre es doctor"),
                        ("Je suis ingénieur", "Soy ingeniero"),
                        ("Ma famille habite à Paris", "Mi familia vive en París"),
                        ("Quel est ton métier?", "¿Cuál es tu profesión?"),
                    ],
                    "dialogo": "A: Parle-moi de ta famille\nB: J'ai deux frères et une sœur\nA: Que font-ils?\nB: Mes frères sont ingénieurs. Ma sœur est médecin\nA: Et toi?\nB: Je suis professeur",
                    "ejercicios": [
                        ("¿Cómo se dice 'padre'?", "Père"),
                        ("¿Cómo se dice 'hermana'?", "Sœur"),
                        ("¿Cómo se dice 'trabajo'?", "travailler"),
                    ]
                }
            },
            "Italiano": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Ciao": ("CHOW", "Hola"),
                        "Buongiorno": ("bwon-JOR-no", "Buenos días"),
                        "Buonasera": ("bwon-ah-SAY-rah", "Buenas noches"),
                        "Mi chiamo": ("mee kee-AH-mo", "Me llamo"),
                        "Piacere": ("pee-ah-CHAY-ray", "Mucho gusto"),
                        "Come stai?": ("KO-may STAH-ee", "¿Cómo estás?"),
                        "Sto bene": ("STO BAY-nay", "Estoy bien"),
                        "Grazie": ("GRAHT-see-ay", "Gracias"),
                        "Per favore": ("pair fah-VO-ray", "Por favor"),
                        "Arrivederci": ("ah-rih-vay-DER-chee", "Adiós"),
                    },
                    "frases": [
                        ("Ciao! Mi chiamo Marco", "¡Hola! Me llamo Marco"),
                        ("Piacere di conoscerti", "Mucho gusto de conocerte"),
                        ("Come stai oggi?", "¿Cómo estás hoy?"),
                        ("Sto molto bene, grazie", "Estoy muy bien, gracias"),
                        ("Arrivederci!", "¡Adiós!"),
                    ],
                    "dialogo": "A: Ciao! Mi chiamo Lucia.\nB: Ciao Lucia! Io sono Antonio.\nA: Piacere di conoscerti!\nB: Come stai?\nA: Sto bene, grazie!",
                    "ejercicios": [
                        ("¿Cómo se dice 'hola'?", "Ciao"),
                        ("¿Cómo se dice 'gracias'?", "Grazie"),
                        ("¿Cómo se dice 'adiós'?", "Arrivederci"),
                    ]
                }
            },
            "Portugués": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Olá": ("oh-LAH", "Hola"),
                        "Bom dia": ("bom DEE-ah", "Buenos días"),
                        "Boa tarde": ("BO-ah TAR-day", "Buenas tardes"),
                        "Boa noite": ("BO-ah NOY-tay", "Buenas noches"),
                        "Meu nome é": ("ME-oo NO-may ay", "Mi nombre es"),
                        "Prazer": ("prah-ZER", "Mucho gusto"),
                        "Como vai você?": ("KO-mo VAI vo-SAY", "¿Cómo está?"),
                        "Estou bem": ("esh-TOO bam", "Estoy bien"),
                        "Obrigado": ("oh-bree-GAH-do", "Gracias"),
                        "Adeus": ("ah-DAY-us", "Adiós"),
                    },
                    "frases": [
                        ("Olá, meu nome é Carlos", "Hola, mi nombre es Carlos"),
                        ("Prazer de conhecê-lo", "Mucho gusto de conocerlo"),
                        ("Como vai você hoje?", "¿Cómo está hoy?"),
                        ("Estou muito bem, obrigado", "Estoy muy bien, gracias"),
                        ("Até logo!", "¡Hasta luego!"),
                    ],
                    "dialogo": "A: Olá! Meu nome é Rosa.\nB: Olá Rosa! Eu sou João.\nA: Prazer!\nB: Como vai você?\nA: Estou bem!",
                    "ejercicios": [
                        ("¿Cómo se dice 'hola'?", "Olá"),
                        ("¿Cómo se dice 'gracias'?", "Obrigado"),
                        ("¿Cómo se dice 'adiós'?", "Adeus"),
                    ]
                }
            },
            "Catalán": {
                "Saludos Básicos": {
                    "vocabulario": {
                        "Hola": ("O-lah", "Hola"),
                        "Bon dia": ("bon DEE-ah", "Buenos días"),
                        "Bona tarda": ("BO-nah TAR-dah", "Buenas tardes"),
                        "Bona nit": ("BO-nah NIT", "Buenas noches"),
                        "Em dic": ("em DIT", "Me llamo"),
                        "Molt de gust": ("molt duh GUST", "Mucho gusto"),
                        "Com estàs?": ("kom es-TAHS", "¿Cómo estás?"),
                        "Estic bé": ("es-TIK BAY", "Estoy bien"),
                        "Merci": ("mer-SEE", "Gracias"),
                        "Adéu": ("ah-DAY-oo", "Adiós"),
                    },
                    "frases": [
                        ("Hola, em dic Pere", "Hola, me llamo Pere"),
                        ("Molt de gust de conèixer-te", "Mucho gusto de conocerte"),
                        ("Com estàs avui?", "¿Cómo estás hoy?"),
                        ("Estic molt bé, merci", "Estoy muy bien, gracias"),
                        ("Fins més tard!", "¡Hasta luego!"),
                    ],
                    "dialogo": "A: Hola! Em dic Marta.\nB: Hola Marta! Jo sóc Josep.\nA: Molt de gust!\nB: Com estàs?\nA: Estic bé!",
                    "ejercicios": [
                        ("¿Cómo se dice 'hola'?", "Hola"),
                        ("¿Cómo se dice 'gracias'?", "Merci"),
                        ("¿Cómo se dice 'adiós'?", "Adéu"),
                    ]
                }
            }
        }
    
    def cargar_usuario(self):
        """Cargar datos del usuario."""
        if os.path.exists("usuario_offline.json"):
            with open("usuario_offline.json", "r", encoding="utf-8") as f:
                self.usuario = json.load(f)
    
    def guardar_usuario(self):
        """Guardar progreso del usuario."""
        with open("usuario_offline.json", "w", encoding="utf-8") as f:
            json.dump(self.usuario, f, indent=2, ensure_ascii=False)
    
    def menu_principal(self):
        """Menú principal."""
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.GREEN}🌍 SISTEMA DE APRENDIZAJE DE IDIOMAS")
            print(f"{Fore.YELLOW}Versión Offline - Sin Internet Requerido")
            print(f"{Fore.CYAN}{'='*60}")
            print(f"\n{Fore.YELLOW}¡Hola {self.usuario['nombre']}!")
            print(f"📚 Palabras aprendidas: {self.usuario['palabras']}")
            print(f"✅ Lecciones completadas: {self.usuario['lecciones']}")
            print(f"\n{Fore.GREEN}MENÚ PRINCIPAL:")
            print(f"1. 📖 Estudiar un idioma")
            print(f"2. 📊 Ver mi progreso")
            print(f"3. 👤 Cambiar nombre")
            print(f"4. 🚪 Salir")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            opcion = input(f"{Fore.YELLOW}Selecciona una opción (1-4): {Style.RESET_ALL}")
            
            if opcion == "1":
                self.seleccionar_idioma()
            elif opcion == "2":
                self.mostrar_progreso()
            elif opcion == "3":
                nuevo_nombre = input(f"{Fore.YELLOW}¿Cuál es tu nombre? {Style.RESET_ALL}").strip()
                if nuevo_nombre:
                    self.usuario['nombre'] = nuevo_nombre
                    self.guardar_usuario()
                    print(f"{Fore.GREEN}✓ Nombre actualizado!\n")
            elif opcion == "4":
                print(f"\n{Fore.GREEN}¡Hasta luego! 👋\n")
                break
    
    def seleccionar_idioma(self):
        """Seleccionar idioma."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}SELECCIONA UN IDIOMA")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        idiomas = list(self.lecciones.keys())
        for i, idioma in enumerate(idiomas, 1):
            print(f"{i}. {idioma}")
        print(f"{len(idiomas)+1}. Volver")
        
        opcion = input(f"\n{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()
        
        try:
            idx = int(opcion) - 1
            if idx == len(idiomas):
                return
            if 0 <= idx < len(idiomas):
                self.idioma_actual = idiomas[idx]
                self.seleccionar_leccion()
        except:
            print(f"{Fore.RED}Opción no válida")
    
    def seleccionar_leccion(self):
        """Seleccionar lección."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}LECCIONES - {self.idioma_actual}")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        lecciones = list(self.lecciones[self.idioma_actual].keys())
        for i, leccion in enumerate(lecciones, 1):
            print(f"{i}. {leccion}")
        print(f"{len(lecciones)+1}. Volver")
        
        opcion = input(f"\n{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()
        
        try:
            idx = int(opcion) - 1
            if idx == len(lecciones):
                return
            if 0 <= idx < len(lecciones):
                self.leccion_actual = lecciones[idx]
                self.menu_leccion()
        except:
            print(f"{Fore.RED}Opción no válida")
    
    def menu_leccion(self):
        """Menú de la lección."""
        leccion = self.lecciones[self.idioma_actual][self.leccion_actual]
        
        while True:
            print(f"\n{Fore.CYAN}{'='*60}")
            print(f"{Fore.GREEN}{self.leccion_actual.upper()}")
            print(f"{Fore.YELLOW}{self.idioma_actual}")
            print(f"{Fore.CYAN}{'='*60}\n")
            
            print(f"1. 📝 Vocabulario")
            print(f"2. 💬 Diálogo")
            print(f"3. 🗣️  Frases prácticas")
            print(f"4. 🎯 Ejercicios")
            print(f"5. ⬅️  Volver")
            
            opcion = input(f"\n{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()
            
            if opcion == "1":
                self.mostrar_vocabulario(leccion)
            elif opcion == "2":
                self.mostrar_dialogo(leccion)
            elif opcion == "3":
                self.mostrar_frases(leccion)
            elif opcion == "4":
                self.hacer_ejercicios(leccion)
            elif opcion == "5":
                break
    
    def mostrar_vocabulario(self, leccion):
        """Mostrar vocabulario."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}VOCABULARIO")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        for palabra, (pronunciacion, significado) in leccion["vocabulario"].items():
            print(f"{Fore.YELLOW}{palabra:<25} {Fore.GREEN}({pronunciacion:<20}) = {Fore.CYAN}{significado}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def mostrar_dialogo(self, leccion):
        """Mostrar diálogo."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}DIÁLOGO")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.YELLOW}{leccion['dialogo']}")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def mostrar_frases(self, leccion):
        """Mostrar frases prácticas."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}FRASES PRÁCTICAS")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        for i, (frase, traduccion) in enumerate(leccion["frases"], 1):
            print(f"{Fore.YELLOW}Frase {i}: {frase}")
            input(f"{Fore.GREEN}Presiona Enter para ver la traducción...")
            print(f"{Fore.CYAN}Traducción: {traduccion}\n")
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}✓ ¡Práctica completada!")
        self.usuario['palabras'] += len(leccion['vocabulario'])
        self.usuario['lecciones'] += 1
        self.guardar_usuario()
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def hacer_ejercicios(self, leccion):
        """Hacer ejercicios."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}EJERCICIOS")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        puntos = 0
        total = len(leccion["ejercicios"])
        
        for i, (pregunta, respuesta) in enumerate(leccion["ejercicios"], 1):
            print(f"{Fore.YELLOW}Pregunta {i}: {pregunta}")
            respuesta_usuario = input(f"{Fore.GREEN}Tu respuesta: {Style.RESET_ALL}").strip()
            
            if respuesta_usuario.lower() in respuesta.lower():
                print(f"{Fore.GREEN}✓ ¡Correcto!\n")
                puntos += 1
            else:
                print(f"{Fore.RED}✗ Incorrecto")
                print(f"{Fore.CYAN}Respuesta correcta: {respuesta}\n")
        
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}PUNTUACIÓN: {puntos}/{total}")
        porcentaje = (puntos / total) * 100
        print(f"{Fore.YELLOW}Resultado: {porcentaje:.0f}%\n")
        print(f"{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")
    
    def mostrar_progreso(self):
        """Mostrar progreso del usuario."""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.GREEN}PROGRESO")
        print(f"{Fore.CYAN}{'='*60}\n")
        
        print(f"{Fore.YELLOW}Usuario: {self.usuario['nombre']}")
        print(f"📚 Palabras aprendidas: {self.usuario['palabras']}")
        print(f"✅ Lecciones completadas: {self.usuario['lecciones']}")
        
        if self.usuario['palabras'] > 0:
            print(f"\n{Fore.GREEN}¡Excelente progreso! 🎉")
        else:
            print(f"\n{Fore.YELLOW}¡Comienza estudiando una lección!")
        
        print(f"\n{Fore.CYAN}{'='*60}")
        input(f"{Fore.YELLOW}Presiona Enter para continuar...")

def main():
    """Función principal."""
    learner = LanguageLearnerOffline()
    learner.menu_principal()

if __name__ == "__main__":
    main()
