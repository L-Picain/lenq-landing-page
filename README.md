# Sitio web estático para LENQ

Archivos incluidos:

- `index.html` — página principal (Home, Productos, Contacto).
- `styles.css` — estilos.
- `script.js` — manejo del botón de WhatsApp y selección de variante.
- `assets/` — aquí van el logo y las imágenes de producto (ver instrucciones).

Instrucciones rápidas:

1. Coloca tus imágenes en la carpeta `assets/` con estos nombres:
   - `logo.png` — el logo (attachment: Gemini_Generated_Image)
   - `proyector.png` — imagen del proyector
   - `tendedero.png` — imagen del tendedero
   - `limpiador.jpg` — imagen del limpiador ultrasónico

2. Abrir `index.html` en un navegador para ver el sitio.

3. Para desplegar en GitHub Pages o Netlify, sube todo el repo; no hay dependencias.

Personalización futura recomendada:
- Añadir formulario de pedido o integración con pasarela de pagos.
- Mejorar accesibilidad (atributos ARIA) y meta tags para SEO.
# 🌍 Sistema de Aprendizaje de Idiomas con IA

Un programa interactivo impulsado por IA para aprender **Alemán, Inglés, Francés, Italiano, Portugués y Catalán** utilizando las mejores metodologías pedagógicas actuales.

## ✨ Características Principales

### 🎯 Metodologías Implementadas
- **Spaced Repetition**: Flashcards diseñadas para optimizar la retención de memoria
- **Active Recall**: Ejercicios que requieren recuperación activa de conocimiento
- **Aprendizaje Contextual**: Conversaciones y diálogos en situaciones reales
- **Inmersión Progresiva**: Lecciones de nivel A1 a B2
- **Feedback Inteligente**: Correcciones y explicaciones personalizadas

### 📚 Módulos de Aprendizaje

1. **Lecciones Interactivas**
   - Temas culturales y prácticos
   - Vocabulario con pronunciación aproximada
   - Diálogos de ejemplo
   - Frases útiles
   - Información cultural

2. **Práctica de Vocabulario**
   - Flashcards por temas (saludos, comida, viajes, etc.)
   - Pronunciación aproximada
   - Ejemplos en contexto
   - Temas organizados por utilidad

3. **Conversación Práctica**
   - Situaciones reales (cafetería, tienda, presentaciones)
   - Diálogo interactivo en tiempo real
   - Correcciones amables
   - 5 turnos de conversación por sesión

4. **Ejercicios de Traducción**
   - Traducción bidireccional
   - Ejercicios de gramática
   - Dictados
   - Explicaciones gramaticales

5. **Seguimiento de Progreso**
   - Estadísticas de actividades
   - Registro de aprendizaje
   - Recomendaciones personalizadas

## 🚀 Requisitos Previos

- Python 3.8 o superior
- Clave API de OpenAI (obtén una en https://platform.openai.com/api-keys)

## 📦 Instalación

1. **Clonar o descargar el proyecto**
```bash
cd /Users/pika/Documents/JORGE
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

3. **Configurar la clave API**
```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env y agregar tu clave API de OpenAI
# OPENAI_API_KEY=sk-... (tu clave aquí)
```

## 🎮 Cómo Usar

Ejecutar el programa:
```bash
python language_learner.py
```

### Flujo Principal
1. Selecciona el idioma que deseas aprender
2. Elige el tipo de actividad:
   - Lección interactiva (A1-B2)
   - Práctica de vocabulario
   - Conversación práctica
   - Ejercicios de traducción
   - Ver progreso

3. Sigue las instrucciones en pantalla
4. El sistema genera contenido dinámico con IA en tiempo real

## 🧠 Teoría Educativa Implementada

### 1. **Spaced Repetition (Repetición Espaciada)**
Los flashcards se generan dinámicamente y deben revisarse en intervalos específicos para máxima retención.

### 2. **Active Recall (Recuperación Activa)**
Cada ejercicio requiere que el estudiante recuerde y produzca información, no solo que la reconozca.

### 3. **Aprendizaje Contextual**
Las palabras y frases se enseñan en contextos realistas y situaciones prácticas.

### 4. **Aprendizaje Interleaved**
Las actividades varían entre lecciones, vocabulario, conversación y ejercicios para mejorar la retención.

### 5. **Gamificación**
Sistema de progreso, estadísticas y múltiples actividades para mantener la motivación.

### 6. **Retroalimentación Inmediata**
Cada ejercicio incluye explicaciones gramaticales y de pronunciación.

### 7. **Aprendizaje Multimodal**
Texto, ejemplos, pronunciación aproximada y contextos culturales.

## 💡 Consejos para Maximizar tu Aprendizaje

1. **Consistencia**: Practica 15-30 minutos diarios
2. **Variedad**: Alterna entre diferentes tipos de actividades
3. **Progresión**: Comienza con A1 y avanza gradualmente
4. **Reproducción**: Revisa regularmente vocabulario anterior
5. **Inmersión**: Intenta pensar en el idioma mientras practicas
6. **Conversación**: Las prácticas de conversación son cruciales

## 🗣️ Idiomas Soportados

- 🇩🇪 **Alemán** (Deutsch)
- 🇬🇧 **Inglés** (English)
- 🇫🇷 **Francés** (Français)
- 🇮🇹 **Italiano** (Italiano)
- 🇵🇹 **Portugués** (Português)
- 🇪🇸 **Catalán** (Català)

## 📊 Niveles de Proficiencia

- **A1**: Principiante - Puedo usar frases simples
- **A2**: Elemental - Comunicación básica
- **B1**: Intermedio - Puedo hablar sobre temas variados
- **B2**: Intermedio-Alto - Conversación fluida

## 🔧 Requisitos Técnicos

- `openai`: API de OpenAI para generación de contenido con IA
- `python-dotenv`: Gestión de variables de entorno
- `colorama`: Colores en la terminal
- `requests`: Peticiones HTTP

## 📝 Estructura de Datos

El programa almacena automáticamente:
- Progreso por idioma
- Vocabulario aprendido
- Historial de actividades
- Última revisión de temas

Datos guardados en: `user_data.json`

## 🆘 Solución de Problemas

### "Error: API key not found"
- Asegúrate de tener un archivo `.env` con tu `OPENAI_API_KEY`

### "Rate limit exceeded"
- OpenAI tiene límites de velocidad. Espera unos minutos antes de reintentar

### "Empty response from API"
- La clave API puede no tener suficiente crédito. Verifica en tu cuenta de OpenAI

## 🎓 Recursos Adicionales

- [OpenAI Documentation](https://platform.openai.com/docs)
- [Metodologías de Aprendizaje de Idiomas](https://www.cambridge.org/elt)
- [Teoría de Spaced Repetition](https://en.wikipedia.org/wiki/Spaced_repetition)

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Puedes mejorar ejercicios, agregar nuevos idiomas o metodologías.

## ✅ Checklist de Funcionalidades

- ✅ Lecciones interactivas con IA
- ✅ Práctica de vocabulario con flashcards
- ✅ Conversación interactiva
- ✅ Ejercicios de traducción
- ✅ Seguimiento de progreso
- ✅ Soporte para 6 idiomas
- ✅ Niveles de dificultad (A1-B2)
- ✅ Interfaz amigable con colores
- ✅ Pronunciación aproximada
- ✅ Información cultural
- ✅ Almacenamiento de datos

---

**¡Comienza tu viaje de aprendizaje hoy! 🌟**
