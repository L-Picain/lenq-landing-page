# 📊 Registro de Datos de Usuario

Este archivo documenta cómo se almacenan y rastrean los datos de aprendizaje.

## Estructura JSON de `user_data.json`

```json
{
  "languages": {
    "en": {
      "level": "A1",
      "started": "2024-01-15",
      "last_studied": "2024-01-18"
    },
    "de": {
      "level": "A1",
      "started": "2024-01-16"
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
  },
  "last_review": {
    "en": {
      "lesson": "2024-01-18T10:30:00",
      "vocabulary": "2024-01-18T10:25:00"
    }
  }
}
```

## Privacidad

- Todos los datos se guardan localmente en tu computadora
- No se envían datos personales a servidores externos
- Solo se envía el contenido de las lecciones a OpenAI para generación de IA

## Exportación de Datos

Para exportar tus datos:
```bash
cp user_data.json user_data_backup.json
```

---

**Tu aprendizaje, tu datos, tu privacidad.** 🔒
