# -*- coding: utf-8 -*-
"""
Módulo de Telemetría (Monitor de Hardware Lógico)
Calcula promedios históricos de Tokens/Segundo para predecir fatiga térmica o de RAM.
"""

from maria.config import ARCHIVO_VELOCIDAD
from maria.utils.helpers import cargar_json, guardar_json


def obtener_velocidad_promedio() -> float:
    """Devuelve la velocidad histórica promedio en tokens por segundo."""
    datos = cargar_json(str(ARCHIVO_VELOCIDAD))
    return datos.get("tok_sec", 0.75)  # Retorna 0.75 como valor por defecto si es nuevo


def actualizar_velocidad(velocidad_nueva: float) -> None:
    """
    Usa un promedio ponderado (70% histórico, 30% nuevo) para actualizar
    la velocidad del sistema sin que picos repentinos afecten demasiado la métrica.
    """
    if velocidad_nueva <= 0:
        return

    velocidad_actual = obtener_velocidad_promedio()
    # Fórmula de suavizado exponencial
    velocidad_suavizada = round((velocidad_actual * 0.7) + (velocidad_nueva * 0.3), 3)

    guardar_json(str(ARCHIVO_VELOCIDAD), {"tok_sec": velocidad_suavizada})
