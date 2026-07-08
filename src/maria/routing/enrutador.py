# -*- coding: utf-8 -*-
"""
Enrutador Cognitivo de M.A.R.I.A. (V16.1 - Matemático)
Analiza la intención sumando puntuaciones por dominio.
"""

import re
from typing import Tuple, List
from maria.config import AGENTE_PESADO, AGENTE_LITE, AGENTE_PREFRONTAL

MAPEO_TERMINOS = {
    "entrelazamiento cuántico": "quantum entanglement",
    "agujero negro": "black hole",
    "epistemología": "epistemology",
    "fotosintesis": "photosynthesis",
}

DOMINIOS_CONFIG = {
    "FILOSOFIA": (
        [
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
        ],
        "es",
        ["wikipedia_es", "wikiversity_es", "wikibooks_es"],
        AGENTE_PESADO,
        0.6,
    ),
    "CIENCIA": (
        [
            "cuántico",
            "física",
            "célula",
            "biología",
            "termodinámica",
            "ciencia",
            "química",
            "astronomía",
        ],
        "en",
        ["wikipedia_en", "wikiversity_en"],
        AGENTE_PESADO,
        0.6,
    ),
    "REDES": (
        ["tcp", "ip", "dns", "protocolo", "red", "redes", "router"],
        "en",
        ["stackoverflow.com_en", "wikipedia_es"],
        AGENTE_LITE,
        0.6,
    ),
    "LINUX": (
        ["linux", "terminal", "comando", "bash", "ubuntu"],
        "es",
        ["es.stackoverflow.com_mul", "ubuntu"],
        AGENTE_LITE,
        0.6,
    ),
    "BASE_DATOS": (
        ["sql", "mysql", "mongodb", "base de datos"],
        "en",
        ["stackoverflow.com_en"],
        AGENTE_PREFRONTAL,
        0.6,
    ),
    "PROGRAMACION": (
        ["python", "java", "código", "html", "css", "javascript"],
        "es",
        ["es.stackoverflow.com_mul"],
        AGENTE_LITE,
        0.6,
    ),
    "MECANICA": (
        ["reparar", "motor", "hardware", "soldar", "mecanismo"],
        "es",
        ["ifixit_es", "wikipedia_es"],
        AGENTE_PREFRONTAL,
        0.6,
    ),
    "CULTURA": (
        ["libro", "novela", "literatura", "arte", "pintura", "poesía"],
        "es",
        ["gutenberg_es", "wikipedia_es"],
        AGENTE_PESADO,
        0.6,
    ),
}


def analizar_intencion(pregunta: str) -> Tuple[str, str, List[str], str, float]:
    q = pregunta.lower()
    puntuaciones = {dom: 0 for dom in DOMINIOS_CONFIG.keys()}

    for dominio, (palabras, _, _, _, _) in DOMINIOS_CONFIG.items():
        for palabra in palabras:
            if re.search(rf"\b{re.escape(palabra)}\b", q):
                puntuaciones[dominio] += 1

    mejor_dominio = max(puntuaciones, key=puntuaciones.get)

    if puntuaciones[mejor_dominio] == 0:
        return "GENERAL", "es", ["wikipedia_es", "wikibooks_es"], AGENTE_LITE, 0.6

    _, idioma, zims, modelo, temp = DOMINIOS_CONFIG[mejor_dominio]
    return mejor_dominio, idioma, zims, modelo, temp


def traducir_termino(termino: str, idioma_destino: str) -> str:
    if idioma_destino == "en":
        return MAPEO_TERMINOS.get(termino.lower(), termino)
    return termino
