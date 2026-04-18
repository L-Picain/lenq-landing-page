#!/usr/bin/env python3
"""
SISTEMA DE APRENDIZAJE DE IDIOMAS - APP LOCAL CON GUI
Interfaz gráfica completa usando tkinter
100% offline, sin API, sin internet
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from tkinter import font as tkFont

class LanguageLearnerApp:
    """Aplicación GUI completa para aprendizaje de idiomas."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🌍 Sistema de Aprendizaje de Idiomas")
        self.root.geometry("900x700")
        self.root.configure(bg="#1e1e1e")
        
        # Datos del usuario
        self.usuario = {"nombre": "Estudiante", "palabras": 0, "lecciones": 0}
        self.cargar_usuario()
        
        # Lecciones
        self.lecciones = self.cargar_lecciones()
        
        # Variables de estado
        self.idioma_actual = None
        self.leccion_actual = None
        self.vocab_index = 0
        self.frases_index = 0
        self.ejercicio_index = 0
        self.puntos = 0
        
        # Crear menú principal
        self.crear_menu_principal()
    
    def cargar_usuario(self):
        """Cargar datos del usuario."""
        if os.path.exists("usuario_offline.json"):
            with open("usuario_offline.json", "r", encoding="utf-8") as f:
                self.usuario = json.load(f)
    
    def guardar_usuario(self):
        """Guardar progreso del usuario."""
        with open("usuario_offline.json", "w", encoding="utf-8") as f:
            json.dump(self.usuario, f, indent=2, ensure_ascii=False)
    
    def cargar_lecciones(self):
        """Cargar lecciones."""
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
                    "dialogo": "A: Tell me about your family\nB: I have two brothers and one sister\nA: What do they do?\nB: My brothers are engineers. My sister is a doctor",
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
                    "dialogo": "A: Guten Morgen! Ich bin Petra.\nB: Guten Morgen, Petra. Ich bin Thomas.\nA: Freut mich, dich kennenzulernen!\nB: Wie geht es dir?",
                    "ejercicios": [
                        ("¿Cómo se dice 'buenos días'?", "Guten Morgen"),
                        ("¿Cómo se dice 'gracias'?", "Danke"),
                        ("¿Cómo se dice 'adiós'?", "Auf Wiedersehen"),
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
                    "dialogo": "A: Bonjour! Je m'appelle Marie.\nB: Enchanté, Marie. Je suis Jean.\nA: Comment allez-vous?\nB: Je vais bien, merci!",
                    "ejercicios": [
                        ("¿Cómo se dice 'buenos días'?", "Bonjour"),
                        ("¿Cómo se dice 'gracias'?", "Merci"),
                        ("¿Cómo se dice 'adiós'?", "Au revoir"),
                    ]
                }
            }
        }
    
    def limpiar_ventana(self):
        """Limpiar la ventana."""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def crear_menu_principal(self):
        """Crear menú principal."""
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="🌍 SISTEMA DE APRENDIZAJE DE IDIOMAS",
            font=("Arial", 20, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Información del usuario
        info = tk.Label(
            self.root,
            text=f"👤 {self.usuario['nombre']} | 📚 {self.usuario['palabras']} palabras | ✅ {self.usuario['lecciones']} lecciones",
            font=("Arial", 12),
            bg="#1e1e1e",
            fg="#FFFF00"
        )
        info.pack(pady=10)
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(expand=True, fill="both", padx=50, pady=30)
        
        # Botón estudiar
        btn_estudiar = tk.Button(
            frame_botones,
            text="📖 ESTUDIAR UN IDIOMA",
            font=("Arial", 14, "bold"),
            bg="#0066FF",
            fg="white",
            padx=20,
            pady=15,
            command=self.seleccionar_idioma
        )
        btn_estudiar.pack(fill="x", pady=10)
        
        # Botón progreso
        btn_progreso = tk.Button(
            frame_botones,
            text="📊 VER PROGRESO",
            font=("Arial", 14, "bold"),
            bg="#FF6600",
            fg="white",
            padx=20,
            pady=15,
            command=self.mostrar_progreso
        )
        btn_progreso.pack(fill="x", pady=10)
        
        # Botón cambiar nombre
        btn_nombre = tk.Button(
            frame_botones,
            text="👤 CAMBIAR NOMBRE",
            font=("Arial", 14, "bold"),
            bg="#9933FF",
            fg="white",
            padx=20,
            pady=15,
            command=self.cambiar_nombre
        )
        btn_nombre.pack(fill="x", pady=10)
        
        # Botón salir
        btn_salir = tk.Button(
            frame_botones,
            text="🚪 SALIR",
            font=("Arial", 14, "bold"),
            bg="#FF3333",
            fg="white",
            padx=20,
            pady=15,
            command=self.root.quit
        )
        btn_salir.pack(fill="x", pady=10)
    
    def seleccionar_idioma(self):
        """Seleccionar idioma."""
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="SELECCIONA UN IDIOMA",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(expand=True, fill="both", padx=50, pady=20)
        
        idiomas = list(self.lecciones.keys())
        
        for idioma in idiomas:
            btn = tk.Button(
                frame_botones,
                text=f"🗣️ {idioma}",
                font=("Arial", 12, "bold"),
                bg="#0099FF",
                fg="white",
                padx=20,
                pady=12,
                command=lambda i=idioma: self.seleccionar_leccion(i)
            )
            btn.pack(fill="x", pady=8)
        
        # Botón volver
        btn_volver = tk.Button(
            frame_botones,
            text="⬅️ VOLVER",
            font=("Arial", 12),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=self.crear_menu_principal
        )
        btn_volver.pack(fill="x", pady=15, side="bottom")
    
    def seleccionar_leccion(self, idioma):
        """Seleccionar lección."""
        self.idioma_actual = idioma
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text=f"LECCIONES - {idioma}",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(expand=True, fill="both", padx=50, pady=20)
        
        lecciones = list(self.lecciones[idioma].keys())
        
        for leccion in lecciones:
            btn = tk.Button(
                frame_botones,
                text=f"📖 {leccion}",
                font=("Arial", 12, "bold"),
                bg="#00CC00",
                fg="white",
                padx=20,
                pady=12,
                command=lambda l=leccion: self.menu_leccion(l)
            )
            btn.pack(fill="x", pady=8)
        
        # Botón volver
        btn_volver = tk.Button(
            frame_botones,
            text="⬅️ VOLVER",
            font=("Arial", 12),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=self.seleccionar_idioma
        )
        btn_volver.pack(fill="x", pady=15, side="bottom")
    
    def menu_leccion(self, leccion):
        """Menú de la lección."""
        self.leccion_actual = leccion
        self.vocab_index = 0
        self.frases_index = 0
        self.ejercicio_index = 0
        self.puntos = 0
        
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text=f"{leccion.upper()} - {self.idioma_actual}",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(expand=True, fill="both", padx=50, pady=20)
        
        # Botones de actividades
        btn_vocab = tk.Button(
            frame_botones,
            text="📝 VER VOCABULARIO",
            font=("Arial", 12, "bold"),
            bg="#3366FF",
            fg="white",
            padx=20,
            pady=12,
            command=self.mostrar_vocabulario
        )
        btn_vocab.pack(fill="x", pady=8)
        
        btn_dialogo = tk.Button(
            frame_botones,
            text="💬 LEER DIÁLOGO",
            font=("Arial", 12, "bold"),
            bg="#FF9900",
            fg="white",
            padx=20,
            pady=12,
            command=self.mostrar_dialogo
        )
        btn_dialogo.pack(fill="x", pady=8)
        
        btn_frases = tk.Button(
            frame_botones,
            text="🗣️ PRACTICAR FRASES",
            font=("Arial", 12, "bold"),
            bg="#00CC99",
            fg="white",
            padx=20,
            pady=12,
            command=self.practicar_frases
        )
        btn_frases.pack(fill="x", pady=8)
        
        btn_ejercicios = tk.Button(
            frame_botones,
            text="🎯 HACER EJERCICIOS",
            font=("Arial", 12, "bold"),
            bg="#FF3366",
            fg="white",
            padx=20,
            pady=12,
            command=self.hacer_ejercicios
        )
        btn_ejercicios.pack(fill="x", pady=8)
        
        # Botón volver
        btn_volver = tk.Button(
            frame_botones,
            text="⬅️ VOLVER",
            font=("Arial", 12),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.seleccionar_leccion(self.idioma_actual)
        )
        btn_volver.pack(fill="x", pady=15, side="bottom")
    
    def mostrar_vocabulario(self):
        """Mostrar vocabulario."""
        leccion = self.lecciones[self.idioma_actual][self.leccion_actual]
        vocab = leccion["vocabulario"]
        
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="VOCABULARIO",
            font=("Arial", 16, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=15)
        
        # Frame con scroll
        frame_scroll = tk.Frame(self.root, bg="#1e1e1e")
        frame_scroll.pack(expand=True, fill="both", padx=20, pady=10)
        
        canvas = tk.Canvas(frame_scroll, bg="#1e1e1e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame_scroll, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1e1e1e")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Agregar vocabulario
        for palabra, (pronunciacion, significado) in vocab.items():
            frame_palabra = tk.Frame(scrollable_frame, bg="#2a2a2a", relief="ridge", bd=1)
            frame_palabra.pack(fill="x", pady=5, padx=5)
            
            palabra_label = tk.Label(
                frame_palabra,
                text=f"🔤 {palabra}",
                font=("Arial", 11, "bold"),
                bg="#2a2a2a",
                fg="#00FF00"
            )
            palabra_label.pack(anchor="w", padx=10, pady=5)
            
            pronunciacion_label = tk.Label(
                frame_palabra,
                text=f"🔊 {pronunciacion}",
                font=("Arial", 10),
                bg="#2a2a2a",
                fg="#FFFF00"
            )
            pronunciacion_label.pack(anchor="w", padx=20)
            
            significado_label = tk.Label(
                frame_palabra,
                text=f"📝 {significado}",
                font=("Arial", 10),
                bg="#2a2a2a",
                fg="#0099FF"
            )
            significado_label.pack(anchor="w", padx=20, pady=(0, 5))
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Botón volver
        btn_volver = tk.Button(
            self.root,
            text="⬅️ VOLVER",
            font=("Arial", 11),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.menu_leccion(self.leccion_actual)
        )
        btn_volver.pack(pady=10)
    
    def mostrar_dialogo(self):
        """Mostrar diálogo."""
        leccion = self.lecciones[self.idioma_actual][self.leccion_actual]
        dialogo = leccion["dialogo"]
        
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="DIÁLOGO",
            font=("Arial", 16, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Texto del diálogo
        texto_frame = tk.Frame(self.root, bg="#2a2a2a", relief="sunken", bd=2)
        texto_frame.pack(expand=True, fill="both", padx=30, pady=20)
        
        texto = tk.Text(
            texto_frame,
            font=("Arial", 12),
            bg="#2a2a2a",
            fg="#0099FF",
            height=15,
            width=50,
            wrap="word"
        )
        texto.pack(expand=True, fill="both", padx=10, pady=10)
        texto.insert("1.0", dialogo)
        texto.config(state="disabled")
        
        # Botón volver
        btn_volver = tk.Button(
            self.root,
            text="⬅️ VOLVER",
            font=("Arial", 11),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.menu_leccion(self.leccion_actual)
        )
        btn_volver.pack(pady=10)
    
    def practicar_frases(self):
        """Practicar frases."""
        leccion = self.lecciones[self.idioma_actual][self.leccion_actual]
        frases = leccion["frases"]
        
        if self.frases_index >= len(frases):
            messagebox.showinfo("Completado", "¡Práctica de frases completada!\n\nTu progreso se ha guardado.")
            self.usuario['palabras'] += len(leccion['vocabulario'])
            self.usuario['lecciones'] += 1
            self.guardar_usuario()
            self.menu_leccion(self.leccion_actual)
            return
        
        frase, traduccion = frases[self.frases_index]
        
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text=f"FRASES PRÁCTICAS ({self.frases_index + 1}/{len(frases)})",
            font=("Arial", 16, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Frase
        frase_frame = tk.Frame(self.root, bg="#2a2a2a", relief="sunken", bd=2)
        frase_frame.pack(expand=True, fill="both", padx=30, pady=20)
        
        frase_label = tk.Label(
            frase_frame,
            text=f"🗣️ {frase}",
            font=("Arial", 13, "bold"),
            bg="#2a2a2a",
            fg="#00FF00",
            wraplength=500
        )
        frase_label.pack(expand=True, pady=30)
        
        # Variable para mostrar traducción
        self.mostrar_traduccion = tk.BooleanVar(value=False)
        
        def mostrar_trad():
            if self.mostrar_traduccion.get():
                trad_label.pack(expand=True, pady=30)
            else:
                trad_label.pack_forget()
        
        # Checkbox para traducción
        check_trad = tk.Checkbutton(
            frase_frame,
            text="Ver traducción",
            font=("Arial", 11),
            bg="#2a2a2a",
            fg="#FFFF00",
            selectcolor="#2a2a2a",
            variable=self.mostrar_traduccion,
            command=mostrar_trad
        )
        check_trad.pack(pady=10)
        
        trad_label = tk.Label(
            frase_frame,
            text=f"📝 {traduccion}",
            font=("Arial", 12),
            bg="#2a2a2a",
            fg="#0099FF"
        )
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(fill="x", padx=50, pady=20)
        
        btn_siguiente = tk.Button(
            frame_botones,
            text="➡️ SIGUIENTE",
            font=("Arial", 11, "bold"),
            bg="#00CC00",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.siguiente_frase()
        )
        btn_siguiente.pack(side="right", padx=5)
        
        btn_volver = tk.Button(
            frame_botones,
            text="⬅️ VOLVER",
            font=("Arial", 11),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.menu_leccion(self.leccion_actual)
        )
        btn_volver.pack(side="left", padx=5)
    
    def siguiente_frase(self):
        """Siguiente frase."""
        self.frases_index += 1
        self.practicar_frases()
    
    def hacer_ejercicios(self):
        """Hacer ejercicios."""
        leccion = self.lecciones[self.idioma_actual][self.leccion_actual]
        ejercicios = leccion["ejercicios"]
        
        if self.ejercicio_index >= len(ejercicios):
            porcentaje = (self.puntos / len(ejercicios)) * 100
            messagebox.showinfo(
                "Ejercicios Completados",
                f"Puntuación: {self.puntos}/{len(ejercicios)}\nResultado: {porcentaje:.0f}%\n\n¡Muy bien!"
            )
            self.usuario['palabras'] += len(leccion['vocabulario'])
            self.usuario['lecciones'] += 1
            self.guardar_usuario()
            self.menu_leccion(self.leccion_actual)
            return
        
        pregunta, respuesta = ejercicios[self.ejercicio_index]
        
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text=f"EJERCICIOS ({self.ejercicio_index + 1}/{len(ejercicios)})",
            font=("Arial", 16, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Puntuación actual
        puntuacion = tk.Label(
            self.root,
            text=f"Puntuación: {self.puntos}/{self.ejercicio_index}",
            font=("Arial", 12),
            bg="#1e1e1e",
            fg="#FFFF00"
        )
        puntuacion.pack(pady=5)
        
        # Pregunta
        pregunta_frame = tk.Frame(self.root, bg="#2a2a2a", relief="sunken", bd=2)
        pregunta_frame.pack(expand=True, fill="both", padx=30, pady=20)
        
        pregunta_label = tk.Label(
            pregunta_frame,
            text=f"❓ {pregunta}",
            font=("Arial", 13, "bold"),
            bg="#2a2a2a",
            fg="#00FF00",
            wraplength=500
        )
        pregunta_label.pack(expand=True, pady=20)
        
        # Input de respuesta
        respuesta_entry = tk.Entry(
            pregunta_frame,
            font=("Arial", 12),
            width=40
        )
        respuesta_entry.pack(pady=20, ipady=8)
        respuesta_entry.focus()
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#1e1e1e")
        frame_botones.pack(fill="x", padx=50, pady=20)
        
        def verificar_respuesta():
            entrada = respuesta_entry.get().strip().lower()
            respuesta_correcta = respuesta.lower()
            
            if entrada in respuesta_correcta or respuesta_correcta in entrada:
                messagebox.showinfo("Correcto", "✓ ¡Respuesta correcta!")
                self.puntos += 1
            else:
                messagebox.showerror(
                    "Incorrecto",
                    f"✗ Respuesta incorrecta\n\nRespuesta correcta: {respuesta}"
                )
            
            self.ejercicio_index += 1
            self.hacer_ejercicios()
        
        btn_enviar = tk.Button(
            frame_botones,
            text="✓ ENVIAR",
            font=("Arial", 11, "bold"),
            bg="#00CC00",
            fg="white",
            padx=20,
            pady=10,
            command=verificar_respuesta
        )
        btn_enviar.pack(side="right", padx=5)
        
        btn_volver = tk.Button(
            frame_botones,
            text="⬅️ VOLVER",
            font=("Arial", 11),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=lambda: self.menu_leccion(self.leccion_actual)
        )
        btn_volver.pack(side="left", padx=5)
    
    def mostrar_progreso(self):
        """Mostrar progreso."""
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="📊 TU PROGRESO",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Información
        info_frame = tk.Frame(self.root, bg="#2a2a2a", relief="sunken", bd=2)
        info_frame.pack(expand=True, fill="both", padx=50, pady=30)
        
        nombre_label = tk.Label(
            info_frame,
            text=f"👤 Usuario: {self.usuario['nombre']}",
            font=("Arial", 14, "bold"),
            bg="#2a2a2a",
            fg="#00FF00"
        )
        nombre_label.pack(pady=15)
        
        palabras_label = tk.Label(
            info_frame,
            text=f"📚 Palabras aprendidas: {self.usuario['palabras']}",
            font=("Arial", 14),
            bg="#2a2a2a",
            fg="#0099FF"
        )
        palabras_label.pack(pady=10)
        
        lecciones_label = tk.Label(
            info_frame,
            text=f"✅ Lecciones completadas: {self.usuario['lecciones']}",
            font=("Arial", 14),
            bg="#2a2a2a",
            fg="#00FF00"
        )
        lecciones_label.pack(pady=10)
        
        if self.usuario['palabras'] > 0:
            felicitaciones = tk.Label(
                info_frame,
                text="¡Excelente progreso! 🎉",
                font=("Arial", 12, "italic"),
                bg="#2a2a2a",
                fg="#FFFF00"
            )
            felicitaciones.pack(pady=15)
        
        # Botón volver
        btn_volver = tk.Button(
            self.root,
            text="⬅️ VOLVER",
            font=("Arial", 12),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=self.crear_menu_principal
        )
        btn_volver.pack(pady=20)
    
    def cambiar_nombre(self):
        """Cambiar nombre."""
        self.limpiar_ventana()
        
        # Encabezado
        encabezado = tk.Label(
            self.root,
            text="CAMBIAR NOMBRE",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#00FF00"
        )
        encabezado.pack(pady=20)
        
        # Frame principal
        frame = tk.Frame(self.root, bg="#2a2a2a", relief="sunken", bd=2)
        frame.pack(expand=True, fill="both", padx=50, pady=30)
        
        # Nombre actual
        nombre_actual = tk.Label(
            frame,
            text=f"Nombre actual: {self.usuario['nombre']}",
            font=("Arial", 12),
            bg="#2a2a2a",
            fg="#FFFF00"
        )
        nombre_actual.pack(pady=20)
        
        # Label
        label = tk.Label(
            frame,
            text="Escribe tu nuevo nombre:",
            font=("Arial", 12),
            bg="#2a2a2a",
            fg="#0099FF"
        )
        label.pack(pady=10)
        
        # Entry
        entrada = tk.Entry(
            frame,
            font=("Arial", 12),
            width=30
        )
        entrada.pack(pady=10, ipady=8)
        entrada.focus()
        
        # Frame para botones
        frame_botones = tk.Frame(frame, bg="#2a2a2a")
        frame_botones.pack(fill="x", pady=20)
        
        def guardar_nombre():
            nuevo_nombre = entrada.get().strip()
            if nuevo_nombre:
                self.usuario['nombre'] = nuevo_nombre
                self.guardar_usuario()
                messagebox.showinfo("Éxito", "✓ Nombre actualizado!")
                self.crear_menu_principal()
            else:
                messagebox.showerror("Error", "El nombre no puede estar vacío")
        
        btn_guardar = tk.Button(
            frame_botones,
            text="✓ GUARDAR",
            font=("Arial", 11, "bold"),
            bg="#00CC00",
            fg="white",
            padx=20,
            pady=10,
            command=guardar_nombre
        )
        btn_guardar.pack(side="right", padx=5)
        
        # Botón volver (fuera del frame)
        btn_volver = tk.Button(
            self.root,
            text="⬅️ VOLVER",
            font=("Arial", 12),
            bg="#666666",
            fg="white",
            padx=20,
            pady=10,
            command=self.crear_menu_principal
        )
        btn_volver.pack(pady=10)

def main():
    """Función principal."""
    root = tk.Tk()
    app = LanguageLearnerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
