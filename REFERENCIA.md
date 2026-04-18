# 📋 REFERENCIA COMPLETA DEL SISTEMA

## 📂 Estructura de Archivos

```
JORGE/
├── language_learner.py       # Programa principal
├── utils.py                  # Funciones auxiliares
├── config.py                 # Configuración avanzada
├── requirements.txt          # Dependencias Python
├── .env.example              # Plantilla de variables de entorno
├── .env                      # Tu clave API (no compartir)
├── user_data.json            # Tus datos de aprendizaje
├── run.sh                    # Script para ejecutar en Mac/Linux
│
├── README.md                 # Introducción general
├── INICIO_RAPIDO.md          # Guía de inicio en 3 pasos
├── METODOLOGIA.md            # Teoría educativa detrás del sistema
├── EJEMPLOS.md               # Ejemplos de uso
├── DATOS.md                  # Información sobre almacenamiento
├── REFERENCIA.md             # Este archivo
│
└── (Genera automáticamente)
    └── user_data_backup_*.json  # Respaldos automáticos
```

---

## 🚀 Comandos Principales

### Instalación Inicial
```bash
# Instalar dependencias
pip install -r requirements.txt

# O usar el script de configuración
python setup.py
```

### Ejecución
```bash
# Ejecutar el programa
python language_learner.py

# O usar el script (Mac/Linux)
bash run.sh

# Con Python específico
python3 language_learner.py
```

### Configuración
```bash
# Editar archivo de entorno
nano .env  # o vi, code, etc.

# Exportar datos
python -c "from utils import *; LanguageLearnerUtils.export_progress()"

# Hacer respaldo
python -c "from utils import *; LanguageLearnerUtils.create_backup()"
```

---

## 🎮 Navegación del Programa

### Menú Principal
```
1. Alemán      4. Italiano
2. Inglés      5. Portugués
3. Francés     6. Catalán
0. Salir
```

### Menú de Idioma
```
1. Lección interactiva      4. Traducción y ejercicios
2. Vocabulario (Flashcards)  5. Evaluar progreso
3. Conversación práctica    6. Volver
```

### Niveles Disponibles
- **A1**: Principiante (0-500 palabras)
- **A2**: Elemental (500-1000 palabras)
- **B1**: Intermedio (1000-2500 palabras)
- **B2**: Intermedio-Alto (2500+ palabras)

---

## 📊 Estructura de Datos de Usuario

### Archivo: user_data.json

```json
{
  "languages": {
    "en": {
      "level": "A1",
      "started": "2024-01-15",
      "last_studied": "2024-01-18"
    }
  },
  "vocabulary": {
    "en": [
      {
        "word": "coffee",
        "translation": "café",
        "learned_date": "2024-01-15",
        "repetitions": 3,
        "next_review": "2024-01-18"
      }
    ]
  },
  "progress": {
    "en": {
      "lessons": 5,
      "vocabulary": 8,
      "conversations": 3,
      "exercises": 12
    }
  }
}
```

---

## 🔧 Configuración Personalizada

Edita `config.py` para personalizar:

```python
# Cambiar modelo de IA
AI_MODEL = "gpt-3.5-turbo"  # Más rápido y económico

# Cambiar creatividad
TEMPERATURE_LESSON = 0.5  # Más consistente
TEMPERATURE_CONVERSATION = 0.9  # Más natural

# Cambiar intervalos de revisión
SPACED_REPETITION_INTERVALS = [1, 2, 4, 8, 16]

# Activar modo debug
DEBUG_MODE = True
```

---

## 🎯 Modalidades de Aprendizaje

### 1️⃣ Lecciones Interactivas
- **Duración**: ~10 minutos
- **Incluye**: Vocabulario, frases, diálogo, pronunciación
- **Mejor para**: Aprender nuevos temas
- **Frecuencia**: 3-4 por semana

### 2️⃣ Vocabulario (Flashcards)
- **Duración**: ~8 minutos
- **Incluye**: Palabras, pronunciación, ejemplos
- **Mejor para**: Consolidar memoria
- **Frecuencia**: 4-5 por semana

### 3️⃣ Conversación Práctica
- **Duración**: ~8 minutos
- **Incluye**: Diálogos reales, correcciones
- **Mejor para**: Fluidez y confianza
- **Frecuencia**: 3-4 por semana

### 4️⃣ Ejercicios
- **Duración**: ~6 minutos
- **Incluye**: Traducción, gramática, análisis
- **Mejor para**: Comprensión profunda
- **Frecuencia**: 2-3 por semana

---

## 📈 Métricas de Progreso

El sistema rastraea automáticamente:

```python
{
  "lessons": 5,              # Lecciones completadas
  "vocabulary": 8,           # Sesiones de vocabulario
  "conversations": 3,        # Prácticas de conversación
  "exercises": 12            # Ejercicios completados
}
```

### Cálculos Derivados

| Métrica | Fórmula | Significado |
|---------|---------|-------------|
| Tiempo Total | lessons×10 + vocab×8 + conv×8 + ex×6 | Minutos de estudio |
| Actividades | sum de todas las actividades | Total de actividades |
| Progreso A1 | actividades / 20 × 100% | Porcentaje de nivel |
| Velocidad | actividades / días | Ritmo de aprendizaje |

---

## 🐛 Solución de Problemas

### "No module named 'openai'"
```bash
pip install --upgrade openai
```

### "Invalid API key"
- Verifica que tu clave comience con `sk-`
- Ve a https://platform.openai.com/account/api-keys
- Copia la clave completa sin espacios

### "Rate limited"
- Espera 5-10 minutos
- OpenAI tiene límites de velocidad
- Considera usar `gpt-3.5-turbo` en config.py (más económico)

### "Empty response from AI"
- Tu API key no tiene crédito
- Ve a https://platform.openai.com/account/billing/overview
- Agrega método de pago

### Archivo user_data.json corrupto
```bash
# Restaurar desde respaldo
cp user_data_backup_*.json user_data.json
```

---

## 🔐 Seguridad y Privacidad

### Tus Datos
- ✅ Se almacenan **localmente** en tu computadora
- ✅ NO se envían a servidores ajenos
- ✅ Solo se envía prompt a OpenAI para generar IA
- ✅ Tu API key es privada (en .env)

### Respaldos
```bash
# Crear respaldo manual
cp user_data.json user_data_backup_manual.json

# Exportar a archivo JSON
python -c "from utils import *; LanguageLearnerUtils.export_progress(load_json())"
```

### .env - Nunca Compartir
```
❌ NO: Subir .env a GitHub
❌ NO: Compartir el archivo .env
❌ NO: Mostrar tu API key a otros
✅ SÍ: Mantener .env en .gitignore
✅ SÍ: Usar .env.example como plantilla
```

---

## 🚀 Optimización de Costo de API

OpenAI cobra por tokens (palabras procesadas).

### Economizar
1. **Usar gpt-3.5-turbo** (10x más económico que gpt-4)
2. **Reducir max_tokens** en config.py
3. **Agrupar ejercicios** (en lugar de 5 ejercicios, pedir todos)
4. **Cachear respuestas** (guardar respuestas frecuentes)

### Estimado de Costo
- Lección típica: 1000-2000 tokens ≈ $0.01-0.02
- Práctica de vocabulario: 500-1000 tokens ≈ $0.005-0.01
- Conversación: 300-500 tokens ≈ $0.003-0.005
- Ejercicios: 1000-1500 tokens ≈ $0.01-0.015

**Uso mensual estimado**: 20-30 minutos/día = $10-20/mes

---

## 🎓 Roadmap Futuro

### Próximas Versiones
- [ ] Interfaz web (Flask/Django)
- [ ] Reconocimiento de voz
- [ ] Integración con bases de datos de idiomas
- [ ] Gamificación avanzada (badges, leaderboards)
- [ ] Exportar a Anki para spaced repetition
- [ ] API pública para desarrolladores
- [ ] Soporte para más idiomas
- [ ] Machine learning personalizado
- [ ] Sincronización en la nube (opcional)
- [ ] Modo offline con caché

---

## 📞 Soporte

### Si Algo No Funciona
1. Revisa los archivos `.md` de documentación
2. Verifica INICIO_RAPIDO.md para problemas comunes
3. Confirma que setup.py se ejecutó correctamente
4. Verifica logs (si DEBUG_MODE=True)

### Contacto / Reportar Bugs
Este es un proyecto educativo de código abierto.

---

## 📚 Referencias Útiles

- [OpenAI Documentation](https://platform.openai.com/docs)
- [Python 3 Docs](https://docs.python.org/3/)
- [Language Learning Theory](https://en.wikipedia.org/wiki/Language_acquisition)
- [Spaced Repetition Research](https://en.wikipedia.org/wiki/Spaced_repetition)

---

## ✅ Checklist de Configuración

- [ ] Python 3.8+ instalado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Archivo `.env` configurado con API key
- [ ] Primer idioma seleccionado
- [ ] Primera lección completada
- [ ] Datos de usuario guardados en `user_data.json`

---

## 📄 Información de Versión

```
Sistema de Aprendizaje de Idiomas con IA
Versión: 1.0
Fecha: Febrero 2026
Idiomas: 6 (Alemán, Inglés, Francés, Italiano, Portugués, Catalán)
Niveles: 4 (A1, A2, B1, B2)
Metodologías: Spaced Repetition, Active Recall, Aprendizaje Contextual
Estado: Completamente Funcional
```

---

**¡Gracias por usar nuestro sistema de aprendizaje! 🌍**

*Última actualización: Febrero 2026*
