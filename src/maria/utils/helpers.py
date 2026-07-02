# -*- coding: utf-8 -*-
"""
Herramientas Universales de M.A.R.I.A.
Funciones puras para matemáticas, limpieza de texto y manejo de archivos.
"""

import json
import re
from collections import Counter


def cargar_json(ruta: str) -> dict:
    """Carga un archivo JSON de forma segura. Retorna diccionario vacío si falla."""
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def guardar_json(ruta: str, datos: dict) -> None:
    """Guarda un diccionario en un archivo JSON."""
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error al guardar JSON en {ruta}: {e}")


def jaccard(a: str, b: str) -> float:
    """
    Calcula la similitud de Jaccard entre dos cadenas de texto.
    1.0 = idénticos, 0.0 = completamente diferentes.
    """
    sa, sb = set(a.lower().split()), set(b.lower().split())
    union = len(sa | sb)
    return len(sa & sb) / union if union else 0.0


def purificar_keywords(pregunta: str) -> str:
    """
    Limpia la pregunta del usuario para extraer solo los sustantivos clave.
    """
    stop_words = {
        "qué",
        "es",
        "son",
        "el",
        "la",
        "de",
        "del",
        "en",
        "para",
        "cómo",
        "cuál",
        "diferencia",
        "entre",
    }
    # Eliminar signos de puntuación
    texto = re.sub(r"[^\w\s]", "", pregunta)
    # Filtrar palabras cortas y stop words
    kw = [w for w in texto.split() if w.lower() not in stop_words and len(w) > 2]
    return " ".join(kw) if kw else texto.strip()


def extraer_conceptos(texto: str) -> list[str]:
    """
    Extrae las 3 palabras clave más frecuentes de un texto (conceptos).
    """
    stop_words = {
        "de",
        "la",
        "el",
        "un",
        "una",
        "que",
        "es",
        "en",
        "y",
        "a",
        "se",
        "los",
        "las",
        "por",
        "con",
        "del",
        "para",
        "como",
        "este",
        "esta",
    }
    palabras = [
        w.lower()
        for w in re.findall(r"\b\w+\b", texto)
        if len(w) > 4 and w.lower() not in stop_words
    ]
    return [p for p, _ in Counter(palabras).most_common(3)]
