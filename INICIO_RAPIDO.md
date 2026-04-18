# 🎯 GUÍA DE INICIO RÁPIDO

## ⚡ Instalación en 3 Pasos

### Paso 1: Obtener Clave API
1. Ve a [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Crea una cuenta o inicia sesión
3. Copia tu clave API (comienza con `sk-`)

### Paso 2: Configurar
```bash
# Editar .env con tu clave
echo "OPENAI_API_KEY=sk-tu-clave-aqui" > .env
```

### Paso 3: Ejecutar
```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar programa
python language_learner.py
```

---

## 🎮 Tu Primer Uso

### Flujo Básico
1. **Selecciona un idioma** (ejemplo: Inglés)
2. **Elige una actividad** (ejemplo: Lección interactiva)
3. **Selecciona un nivel** (ejemplo: A1 - Principiante)
4. **¡Aprende!** El sistema genera el contenido automáticamente

### Ejemplo Completo
```
Selecciona idioma: Inglés
Selecciona actividad: Lección interactiva
Selecciona nivel: A1
↓
✓ Recibes vocabulario nuevo
✓ Recibes frases prácticas
✓ Recibes un diálogo de ejemplo
✓ Respondes preguntas de comprensión
```

---

## 📚 Plan Recomendado para Semana 1

| Día | Actividad | Duración | Tema |
|-----|-----------|----------|------|
| 1 | Lección A1 | 10 min | Saludos |
| 2 | Vocabulario | 8 min | Presentación |
| 3 | Lección A1 | 10 min | Números |
| 3 | Conversación | 8 min | Presentarse |
| 4 | Ejercicios | 8 min | Gramática básica |
| 5 | Lección A1 | 10 min | Comida |
| 5 | Flashcards | 8 min | Revisión |
| 6 | Conversación | 8 min | En un restaurante |
| 7 | Lección A1 | 10 min | Direcciones |
| 7 | Ejercicios | 8 min | Traducción |

**Total: ~80 minutos en 7 días = 12 min/día promedio**

---

## ⚠️ Solución de Problemas Comunes

### "ModuleNotFoundError: No module named 'openai'"
```bash
pip install -r requirements.txt
```

### "Error: API key not found"
```bash
# Verifica que .env exista y tenga:
cat .env
# Debe mostrar: OPENAI_API_KEY=sk-...
```

### "Connection error to OpenAI"
- Verifica tu conexión a internet
- Verifica que tu API key sea válida
- Verifica en https://status.openai.com

### El programa dice "Empty response"
- Tu clave API puede no tener crédito
- Ve a https://platform.openai.com/account/billing/usage

---

## 💡 Consejos de Éxito

### ✅ Mejor Práctica
- **Practica 15-30 minutos diarios** (mejor que 2 horas una vez por semana)
- **Varía las actividades** (no solo lecciones)
- **Revisa vocabulario antiguo** (spaced repetition)
- **Usa la conversación práctica** (crucial para fluidez)
- **Lee las explicaciones** (no saltes el contexto)

### 🚫 Evita
- ❌ Practicar solo una actividad
- ❌ Saltar niveles demasiado rápido
- ❌ Ignorar la pronunciación
- ❌ Dejar pasar más de 2 días sin practicar
- ❌ Traducir palabra por palabra (aprende contexto)

---

## 🎓 Qué Esperar por Nivel

### A1 (Principiante) - 2-3 semanas
✓ Saludar y presentarse
✓ Números básicos y hora
✓ Pedir cosas simples
✓ Vocabulario: 500-700 palabras

### A2 (Elemental) - 2-3 semanas más
✓ Hablar sobre familia
✓ Comprender textos simples
✓ Describir personas y cosas
✓ Vocabulario: 1000-1500 palabras

### B1 (Intermedio) - 4-5 semanas más
✓ Conversaciones variadas
✓ Expresar opiniones
✓ Contar historias
✓ Vocabulario: 2500-3500 palabras

### B2 (Intermedio-Alto) - 5-6 semanas más
✓ Discusiones complejas
✓ Matices del lenguaje
✓ Fluides conversacional
✓ Vocabulario: 4000-5000 palabras

---

## 🌟 Características Especiales

### Generación Dinámica con IA
Cada sesión genera contenido único, nunca repites exactamente lo mismo

### Pronunciación Aproximada
Todas las palabras incluyen guía de pronunciación en español

### Contexto Cultural
Aprende no solo el idioma, sino la cultura del país

### Seguimiento Inteligente
El sistema mantiene tu progreso y recomendaciones personalizadas

### Múltiples Idiomas
Aprende varios idiomas manteniendo el progreso separado en cada uno

---

## 🔄 Flujo Típico de una Sesión

```
30 minutos diarios

08:00 - 08:10: Lección
  ├─ Nuevo tema/vocabulario
  ├─ Frases prácticas
  ├─ Diálogo de ejemplo
  └─ Preguntas de comprensión

08:10 - 08:18: Vocabulario
  ├─ Flashcards de temas anteriores
  ├─ Pronunciación
  └─ Ejemplos en contexto

08:18 - 08:26: Conversación
  ├─ Situación realista
  ├─ 3-4 turnos de diálogo
  └─ Correcciones

08:26 - 08:30: Ejercicios
  ├─ Traducción o gramática
  ├─ Explicaciones
  └─ Guardar progreso

RESULTADO: 30 min de aprendizaje óptimo
```

---

## 🎯 Objetivo Final

Después de completar todos los niveles (12-16 semanas):
- 📖 Puedes leer textos en el idioma
- 💬 Puedes mantener conversaciones reales
- 🎧 Puedes entender películas/podcasts simples
- ✍️ Puedes escribir emails básicos
- 🌍 Puedes viajar con confianza

---

## 📞 Próximos Pasos

1. **Haz la instalación** (5 minutos)
2. **Ejecuta el programa** (1 comando)
3. **Elige un idioma** (toma 10 segundos)
4. **Empieza tu primera lección** (¡ya!)
5. **Practica 15 minutos hoy**
6. **Vuelve mañana** (consistencia = clave)

---

## 🎉 ¡Listo para Comenzar!

```bash
python language_learner.py
```

**¡Que disfrutes aprendiendo! 🌍** 

---

*Última actualización: Febrero 2026*
*Sistema de Aprendizaje de Idiomas con IA v1.0*
