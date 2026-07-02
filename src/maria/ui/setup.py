# -*- coding: utf-8 -*-
"""
Gestor de Configuración Inicial (TUI - Capa de Preferencias)
Verifica si el sistema ya fue configurado (idioma, modelo) o lanza el asistente.
"""

from typing import Dict
from maria.config import ARCHIVO_CACHE
from maria.utils.helpers import cargar_json, guardar_json


def _pedir_idioma() -> str:
    """Muestra el menú interactivo de selección de idioma."""
    print("\n🌐 SELECCIÓN DE IDIOMA PRINCIPAL / MAIN LANGUAGE SELECTION")
    print("----------------------------------------------------------")
    print("1) Español (Recomendado para Humanidades / Literatura)")
    print("2) English (Recomendado para Ciencia / Programación)")
    print("3) Français")

    while True:
        opcion = input("\nSelecciona un número [1-3] > ").strip()
        if opcion == "1":
            return "es"
        elif opcion == "2":
            return "en"
        elif opcion == "3":
            return "fr"
        else:
            print("❌ Opción inválida. Intenta de nuevo.")


def verificar_configuracion() -> Dict:
    """
    Lee el archivo de caché. Si no existe la configuración inicial,
    ejecuta el setup y la guarda. Retorna la configuración activa.
    """
    cache_data = cargar_json(ARCHIVO_CACHE)

    # Si la clave "preferencias" no existe en el JSON, es la primera vez que se ejecuta
    if "preferencias" not in cache_data:
        print("\n[!] INICIANDO ASISTENTE DE PRIMERA CONFIGURACIÓN...")
        idioma_elegido = _pedir_idioma()

        # Guardamos en caché para no volver a preguntar
        cache_data["preferencias"] = {
            "idioma_global": idioma_elegido,
            "tema_visual": "dark",  # Preparado para futuras actualizaciones
        }
        guardar_json(ARCHIVO_CACHE, cache_data)
        print("\n✅ Configuración guardada en el disco. Arrancando núcleo...\n")

    return cache_data["preferencias"]
