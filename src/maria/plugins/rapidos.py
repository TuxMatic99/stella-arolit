# -*- coding: utf-8 -*-
"""
Plugins Heurísticos de Respuesta Inmediata.
Ahorra ciclos de CPU resolviendo tareas deterministas sin IA.
"""

import re
from datetime import datetime


def interceptor_heuristico(pregunta: str) -> str | None:
    q = pregunta.lower()

    # 1. Plugin de Fecha y Hora
    if "qué hora es" in q or "hora actual" in q:
        return f"🕒 [Reloj del Sistema]: {datetime.now().strftime('%H:%M:%S')}"
    if "qué día es" in q or "fecha actual" in q:
        return (
            f"📅 [Calendario del Sistema]: {datetime.now().strftime('%d de %B del %Y')}"
        )

    # 2. Plugin de Calculadora Matemática Automática
    # Busca expresiones como "cuanto es 150 * 3" o "12 + 45"
    match_math = re.search(r"(\d+(?:\.\d+)?\s*[+\-*/^]\s*\d+(?:\.\d+)?)", pregunta)
    if match_math:
        expr = match_math.group(1).replace("^", "**")
        try:
            # Función segura para evaluar matemáticas
            resultado = eval(expr, {"__builtins__": None}, {})
            return f"🧮 [Cálculo Rápido]: {match_math.group(1)} = {resultado}"
        except Exception:
            pass

    return None
