"""
Configuración Avanzada del Sistema de Aprendizaje

Personaliza estos parámetros según tus preferencias
"""

# ============================================
# CONFIGURACIÓN DE IA
# ============================================

# Modelo de OpenAI a usar
AI_MODEL = "gpt-4"  # Opciones: "gpt-4", "gpt-3.5-turbo"

# Temperatura (creatividad)
# 0.0 = determinístico, 1.0 = muy creativo
TEMPERATURE_LESSON = 0.7        # Lecciones
TEMPERATURE_CONVERSATION = 0.8   # Conversación
TEMPERATURE_EXERCISES = 0.5      # Ejercicios (más consistentes)

# Tokens máximos por respuesta
MAX_TOKENS_LESSON = 2000
MAX_TOKENS_CONVERSATION = 300
MAX_TOKENS_EXERCISE = 1500

# ============================================
# CONFIGURACIÓN DE APRENDIZAJE
# ============================================

# Spaced Repetition - Intervalos de revisión (en días)
SPACED_REPETITION_INTERVALS = [1, 3, 7, 14, 30]

# Vocabulario
WORDS_PER_FLASHCARD_SET = 10
VOCABULARY_TOPICS = [
    "saludos_y_cortesia",
    "numeros_y_tiempo",
    "comida_y_bebidas",
    "viajes_y_ubicaciones",
    "familia_y_relaciones",
    "profesiones_y_trabajo",
    "compras",
    "salud",
    "educacion",
    "deporte"
]

# Conversación
CONVERSATION_TURNS_PER_SESSION = 5
CONVERSATION_SITUATIONS = [
    "cafeteria",
    "presentarse",
    "direcciones",
    "restaurante",
    "compras",
    "casual",
    "hotel",
    "farmacia",
    "taxi",
    "parque"
]

# Lecciones
LESSON_LEVELS = ["A1", "A2", "B1", "B2"]
VOCAB_PER_LESSON = 8
PHRASES_PER_LESSON = 5

# ============================================
# CONFIGURACIÓN DE INTERFAZ
# ============================================

# Habilitar colores en terminal
USE_COLORS = True

# Habilitar animaciones/efectos visuales
USE_ANIMATIONS = True

# Velocidad de escritura (0 = instantáneo, 1.0 = lento)
TYPING_SPEED = 0.0  # Cambiar a 0.05 para efecto de escritura

# ============================================
# CONFIGURACIÓN DE GAMIFICACIÓN
# ============================================

# Sistema de puntos
POINTS_PER_LESSON = 10
POINTS_PER_VOCABULARY = 5
POINTS_PER_CONVERSATION = 15
POINTS_PER_EXERCISE = 8

# Streaks (rachas)
TRACK_CONSECUTIVE_DAYS = True
STREAK_BONUS_MULTIPLIER = 1.5

# Badges (insignias)
ENABLE_BADGES = True
BADGES_CONFIG = {
    "first_lesson": "Primeros Pasos",
    "week_warrior": "Guerrero de la Semana (7 días consecutivos)",
    "vocabulary_master": "Maestro de Vocabulario (100+ palabras)",
    "conversation_pro": "Pro de Conversación (10+ conversaciones)",
    "polyglot": "Políglota (3+ idiomas)"
}

# ============================================
# CONFIGURACIÓN DE DATOS
# ============================================

# Archivo de datos del usuario
USER_DATA_FILE = "user_data.json"

# Crear respaldo automático
AUTO_BACKUP = True
BACKUP_FREQUENCY = 5  # Hacer respaldo cada N sesiones

# ============================================
# IDIOMAS SOPORTADOS
# ============================================

IDIOMAS = {
    "de": {
        "nombre": "Alemán",
        "flag": "🇩🇪",
        "familia": "Germánica",
        "dificultad": "Intermedia"
    },
    "en": {
        "nombre": "Inglés",
        "flag": "🇬🇧",
        "familia": "Germánica",
        "dificultad": "Fácil"
    },
    "fr": {
        "nombre": "Francés",
        "flag": "🇫🇷",
        "familia": "Románica",
        "dificultad": "Intermedia"
    },
    "it": {
        "nombre": "Italiano",
        "flag": "🇮🇹",
        "familia": "Románica",
        "dificultad": "Fácil"
    },
    "pt": {
        "nombre": "Portugués",
        "flag": "🇵🇹",
        "familia": "Románica",
        "dificultad": "Media"
    },
    "ca": {
        "nombre": "Catalán",
        "flag": "🇪🇸",
        "familia": "Románica",
        "dificultad": "Media"
    }
}

# ============================================
# OBJETIVOS POR NIVEL
# ============================================

NIVEL_OBJETIVOS = {
    "A1": {
        "nombre": "Principiante",
        "palabras_objetivo": 500,
        "horas_objetivo": 60,
        "temas_principales": [
            "Presentación personal",
            "Información básica",
            "Situaciones cotidianas",
            "Números y tiempo"
        ]
    },
    "A2": {
        "nombre": "Elemental",
        "palabras_objetivo": 1000,
        "horas_objetivo": 120,
        "temas_principales": [
            "Familia y relaciones",
            "Trabajo y estudio",
            "Compras y dinero",
            "Viajes y ubicaciones"
        ]
    },
    "B1": {
        "nombre": "Intermedio",
        "palabras_objetivo": 2500,
        "horas_objetivo": 240,
        "temas_principales": [
            "Temas abstractos",
            "Opiniones y argumentos",
            "Historias y experiencias",
            "Cuestiones sociales"
        ]
    },
    "B2": {
        "nombre": "Intermedio-Alto",
        "palabras_objetivo": 4000,
        "horas_objetivo": 360,
        "temas_principales": [
            "Discusiones complejas",
            "Matices del lenguaje",
            "Cultura y literatura",
            "Temas especializados"
        ]
    }
}

# ============================================
# RECORDATORIOS Y NOTIFICACIONES
# ============================================

# Recordar practicar
ENABLE_REMINDERS = False
REMINDER_INTERVAL_HOURS = 24

# Sugerir cambio de nivel
SUGGEST_LEVEL_CHANGE = True
LEVEL_CHANGE_THRESHOLD = 0.80  # 80% de acierto

# ============================================
# MODO DESARROLLADOR
# ============================================

# Modo debug
DEBUG_MODE = False

# Guardar conversaciones para análisis
LOG_CONVERSATIONS = False
CONVERSATION_LOG_FILE = "conversation_logs.json"

# Usar respuestas de prueba (sin API)
USE_MOCK_AI = False

# ============================================
# ESTADÍSTICAS
# ============================================

# Rastrear de forma granular
DETAILED_STATISTICS = True

# Tipos de datos a rastrear
TRACK_METRICS = [
    "tiempo_promedio_ejercicio",
    "tasa_exito",
    "palabras_por_minuto",
    "consistencia_diaria",
    "progresion_nivel",
    "idiomas_activos"
]

# ============================================
# PERSONALIZACIÓN AVANZADA
# ============================================

# Permitir crear lecciones personalizadas
CUSTOM_LESSONS_ENABLED = True

# Importar vocabulario personalizado
IMPORT_CUSTOM_VOCABULARY = True

# Conectar con bases de datos de idiomas (futuro)
ENABLE_EXTERNAL_SOURCES = False

"""
USO DE ESTA CONFIGURACIÓN
==========================

Para usar esta configuración, importa en language_learner.py:

    from config import *

Luego usa las constantes en tu código:

    response = openai.ChatCompletion.create(
        model=AI_MODEL,
        temperature=TEMPERATURE_LESSON,
        max_tokens=MAX_TOKENS_LESSON,
        ...
    )

VARIABLES DE ENTORNO
====================

También puedes usar variables de entorno para override:

    export AI_MODEL=gpt-3.5-turbo
    export DEBUG_MODE=true
    python language_learner.py

"""
