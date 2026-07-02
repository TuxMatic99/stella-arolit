# -*- coding: utf-8 -*-
"""
Enrutador Cognitivo de M.A.R.I.A.
Analiza la intención de la pregunta y asigna los recursos correspondientes.
"""

from typing import Tuple, List
from maria.config import AGENTE_PESADO, AGENTE_LITE, AGENTE_PREFRONTAL

# Diccionario para traducciones técnicas forzadas al buscar en inglés
MAPEO_TERMINOS = {
    "entrelazamiento cuántico": "quantum entanglement",
    "agujero negro": "black hole",
    "epistemología": "epistemology",
    "fotosintesis": "photosynthesis",
}


def analizar_intencion(pregunta: str) -> Tuple[str, str, List[str], str, float]:
    """
    Determina la naturaleza de la pregunta basándose en heurísticas (palabras clave).

    Returns:
        Tupla conteniendo:
        - Dominio (str): Ej. "FILOSOFIA", "CIENCIA".
        - Idioma_Búsqueda (str): "es" o "en".
        - ZIMs_Prioridad (List[str]): Lista de ZIMs a consultar en orden.
        - Modelo_Asignado (str): El nombre del modelo Ollama a utilizar.
        - Temperatura (float): Creatividad del modelo (0.0 a 1.0).
    """
    q = pregunta.lower()

    # 1. Humanidades y Pensamiento Profundo (Requiere modelo pesado y alta creatividad)
    if any(
        w in q
        for w in [
            "filosófica",
            "filosofía",
            "epistemología",
            "ética",
            "ontología",
            "metafísica",
            "platón",
            "aristóteles",
            "moral",
            "verdad",
            "lógica",
            "razón",
            "conciencia",
        ]
    ):
        return (
            "FILOSOFIA",
            "es",
            ["wikipedia_es", "wikiversity_es", "wikibooks_es"],
            AGENTE_PESADO,
            0.45,
        )

    # 2. Ciencias Exactas (Búsqueda en inglés recomendada por calidad de fuentes)
    if any(
        w in q
        for w in [
            "cuántico",
            "física",
            "célula",
            "biología",
            "termodinámica",
            "ciencia",
            "química",
            "astronomía",
        ]
    ):
        return "CIENCIA", "en", ["wikipedia_en", "wikiversity_en"], AGENTE_PESADO, 0.3

    # 3. Informática de Sistemas
    if any(w in q for w in ["tcp", "ip", "dns", "protocolo", "red", "redes", "router"]):
        return "REDES", "en", ["stackoverflow.com_en", "wikipedia_es"], AGENTE_LITE, 0.2

    if any(w in q for w in ["linux", "terminal", "comando", "bash", "ubuntu"]):
        return "LINUX", "es", ["es.stackoverflow.com_mul", "ubuntu"], AGENTE_LITE, 0.2

    # 4. Programación y Bases de Datos
    if any(w in q for w in ["sql", "mysql", "mongodb", "base de datos"]):
        return "BASE_DATOS", "en", ["stackoverflow.com_en"], AGENTE_PREFRONTAL, 0.2

    if any(w in q for w in ["python", "java", "código", "html", "css", "javascript"]):
        return "PROGRAMACION", "es", ["es.stackoverflow.com_mul"], AGENTE_LITE, 0.2

    # 5. Oficios y Reparación (Baja creatividad, modelo rápido)
    if any(w in q for w in ["reparar", "motor", "hardware", "soldar", "mecanismo"]):
        return "MECANICA", "es", ["ifixit_es", "wikipedia_es"], AGENTE_PREFRONTAL, 0.2

    # 6. Arte y Cultura
    if any(
        w in q for w in ["libro", "novela", "literatura", "arte", "pintura", "poesía"]
    ):
        return "CULTURA", "es", ["gutenberg_es", "wikipedia_es"], AGENTE_PESADO, 0.4

    # 7. Fallback General (El comodín)
    return "GENERAL", "es", ["wikipedia_es", "wikibooks_es"], AGENTE_LITE, 0.3


def traducir_termino(termino: str, idioma_destino: str) -> str:
    """Si la heurística exige buscar en inglés, aplica la traducción dura."""
    if idioma_destino == "en":
        return MAPEO_TERMINOS.get(termino.lower(), termino)
    return termino
