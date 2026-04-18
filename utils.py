#!/usr/bin/env python3
"""
Utilidades para el Sistema de Aprendizaje de Idiomas
Incluye funciones de apoyo para logging, estadísticas y análisis
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional
import hashlib

class LanguageLearnerUtils:
    """Funciones auxiliares para el sistema de aprendizaje."""
    
    @staticmethod
    def calculate_streak(user_data: Dict) -> Dict[str, int]:
        """Calcula la racha de práctica consecutiva por idioma."""
        streaks = {}
        if "progress" in user_data:
            for lang, activities in user_data["progress"].items():
                # Implementación básica: contar actividades en últimos días
                total_activities = sum(activities.values())
                streaks[lang] = total_activities // 3  # Aproximación
        return streaks
    
    @staticmethod
    def estimate_level_progress(user_data: Dict, language: str) -> float:
        """Estima el progreso en porcentaje para el nivel actual."""
        if language not in user_data.get("progress", {}):
            return 0.0
        
        activities = user_data["progress"][language]
        total = sum(activities.values())
        
        # A1 requiere ~20 actividades
        if total < 20:
            return (total / 20) * 100
        # A2 requiere otras 20
        elif total < 40:
            return ((total - 20) / 20) * 100
        # Etc.
        else:
            return min(100.0, (total / 60) * 100)
    
    @staticmethod
    def get_vocabulary_count(user_data: Dict, language: str) -> int:
        """Retorna el número de palabras aprendidas."""
        if language not in user_data.get("vocabulary", {}):
            return 0
        return len(user_data["vocabulary"][language])
    
    @staticmethod
    def get_total_study_time_estimate(user_data: Dict, language: str) -> float:
        """Estima el tiempo total de estudio en minutos."""
        if language not in user_data.get("progress", {}):
            return 0.0
        
        activities = user_data["progress"][language]
        # Estimación: lecciones (10 min), vocab (8 min), conversación (8 min), ejercicios (6 min)
        estimate = (
            activities.get("lessons", 0) * 10 +
            activities.get("vocabulary", 0) * 8 +
            activities.get("conversations", 0) * 8 +
            activities.get("exercises", 0) * 6
        )
        return estimate
    
    @staticmethod
    def format_time_estimate(minutes: float) -> str:
        """Formatea minutos a formato legible."""
        if minutes < 60:
            return f"{int(minutes)} minutos"
        hours = minutes / 60
        if hours < 24:
            return f"{hours:.1f} horas"
        days = hours / 24
        return f"{days:.1f} días"
    
    @staticmethod
    def get_recommendations(user_data: Dict, language: str) -> List[str]:
        """Genera recomendaciones personalizadas."""
        recommendations = []
        
        if language not in user_data.get("progress", {}):
            recommendations.append("¡Comienza tu primer lección!")
            return recommendations
        
        activities = user_data["progress"][language]
        total = sum(activities.values())
        
        # Falta vocabulario
        if activities.get("vocabulary", 0) < activities.get("lessons", 0):
            recommendations.append("Practica más vocabulario para solidificar el aprendizaje")
        
        # Falta conversación
        if activities.get("conversations", 0) < total * 0.2:
            recommendations.append("La conversación práctica es crucial - practica más")
        
        # Falta ejercicios
        if activities.get("exercises", 0) < activities.get("lessons", 0):
            recommendations.append("Completa ejercicios para practicar gramática")
        
        # Buena actividad general
        if total >= 30:
            recommendations.append("¡Excelente consistencia! Considera subir de nivel")
        
        # Motivación
        if total < 5:
            recommendations.append("¡No abandones! El primer paso es el más importante")
        
        return recommendations if recommendations else ["Sigue practicando regularmente"]
    
    @staticmethod
    def export_progress(user_data: Dict, filename: str = "progress_export.json"):
        """Exporta el progreso a un archivo JSON."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(user_data, f, ensure_ascii=False, indent=2)
        return filename
    
    @staticmethod
    def create_backup(source_file: str = "user_data.json") -> Optional[str]:
        """Crea un respaldo de los datos del usuario."""
        if not os.path.exists(source_file):
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = f"user_data_backup_{timestamp}.json"
        
        with open(source_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        with open(backup_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        return backup_file
    
    @staticmethod
    def get_learning_stats(user_data: Dict) -> Dict:
        """Retorna estadísticas agregadas de aprendizaje."""
        stats = {
            "total_languages": len(user_data.get("progress", {})),
            "total_activities": 0,
            "languages": {}
        }
        
        for lang, activities in user_data.get("progress", {}).items():
            lang_total = sum(activities.values())
            stats["total_activities"] += lang_total
            
            stats["languages"][lang] = {
                "activities": lang_total,
                "study_time_estimate": LanguageLearnerUtils.get_total_study_time_estimate(user_data, lang),
                "vocabulary_count": LanguageLearnerUtils.get_vocabulary_count(user_data, lang),
                "level_progress": LanguageLearnerUtils.estimate_level_progress(user_data, lang)
            }
        
        return stats


class LanguageLearnerAnalytics:
    """Análisis avanzado del progreso de aprendizaje."""
    
    @staticmethod
    def calculate_learning_velocity(user_data: Dict, language: str) -> float:
        """Calcula velocidad de aprendizaje (actividades por día)."""
        if language not in user_data.get("progress", {}):
            return 0.0
        
        activities = user_data["progress"][language]
        total = sum(activities.values())
        
        # Estimación: si completó N actividades, en aprox N/2 días
        if total == 0:
            return 0.0
        return total / max(1, total / 2)
    
    @staticmethod
    def identify_weak_areas(user_data: Dict, language: str) -> List[str]:
        """Identifica áreas donde el usuario necesita más práctica."""
        weak_areas = []
        
        if language not in user_data.get("progress", {}):
            return ["Todas - ¡Comienza ahora!"]
        
        activities = user_data["progress"][language]
        avg = sum(activities.values()) / len(activities)
        
        for activity, count in activities.items():
            if count < avg:
                weak_areas.append(activity)
        
        return weak_areas if weak_areas else ["Ninguna - ¡Buen balance!"]
    
    @staticmethod
    def predict_next_milestone(user_data: Dict, language: str) -> str:
        """Predice el próximo hito a alcanzar."""
        total = sum(user_data.get("progress", {}).get(language, {}).values())
        
        milestones = [
            (0, "Comenzar"),
            (5, "Completar primer set de lecciones"),
            (15, "A1 básico dominado"),
            (30, "Considerar subir a A2"),
            (50, "A2 dominado"),
            (75, "Progresión a B1"),
            (100, "B1 en progreso")
        ]
        
        for threshold, milestone in milestones:
            if total >= threshold:
                continue
            return milestone
        
        return "¡Máximo nivel alcanzado!"


class SpacedRepetitionScheduler:
    """Administrador de programación de revisión espaciada."""
    
    INTERVALS = [1, 3, 7, 14, 30]  # Días
    
    @staticmethod
    def schedule_next_review(last_review: datetime) -> datetime:
        """Determina cuándo revisar una palabra basado en la curva de olvido."""
        # Implementación básica: revisar cada 3 días
        return last_review + timedelta(days=3)
    
    @staticmethod
    def get_words_to_review(user_data: Dict, language: str) -> List[str]:
        """Retorna palabras que necesitan revisión hoy."""
        if language not in user_data.get("vocabulary", {}):
            return []
        
        words_to_review = []
        today = datetime.now()
        
        for word_data in user_data["vocabulary"][language]:
            next_review = datetime.fromisoformat(word_data.get("next_review", "2000-01-01"))
            if next_review <= today:
                words_to_review.append(word_data)
        
        return words_to_review


# Funciones de utilidad general

def print_progress_bar(current: int, total: int, length: int = 40) -> str:
    """Crea una barra de progreso visual."""
    percent = current / total
    filled = int(length * percent)
    bar = "█" * filled + "░" * (length - filled)
    return f"[{bar}] {percent*100:.1f}%"


def hash_password(password: str) -> str:
    """Hash seguro de contraseña (para futuras características)."""
    return hashlib.sha256(password.encode()).hexdigest()


def get_language_name(code: str) -> str:
    """Obtiene el nombre completo del idioma."""
    languages = {
        "de": "Alemán",
        "en": "Inglés",
        "fr": "Francés",
        "it": "Italiano",
        "pt": "Portugués",
        "ca": "Catalán"
    }
    return languages.get(code, code.upper())


def get_language_flag(code: str) -> str:
    """Obtiene el emoji de bandera del idioma."""
    flags = {
        "de": "🇩🇪",
        "en": "🇬🇧",
        "fr": "🇫🇷",
        "it": "🇮🇹",
        "pt": "🇵🇹",
        "ca": "🇪🇸"
    }
    return flags.get(code, "🌐")
