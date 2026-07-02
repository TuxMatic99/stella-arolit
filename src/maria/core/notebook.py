# -*- coding: utf-8 -*-
"""
Gestor del Cuaderno de Estudio (Sistema de Notas)
Encargado de guardar notas en Markdown y exportar conversaciones en TXT.
"""

import time
from maria.config import NOTES_DIR

# Aseguramos que la carpeta de apuntes exista al cargar el módulo
NOTES_DIR.mkdir(parents=True, exist_ok=True)


def guardar_nota_markdown(texto: str) -> str:
    """Guarda una nota rápida en formato Markdown con marca de tiempo."""
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    fecha_legible = time.strftime("%Y-%m-%d %H:%M:%S")
    nombre_archivo = NOTES_DIR / f"nota_{timestamp}.md"

    contenido = f"# Nota Rápida\n**Fecha:** {fecha_legible}\n\n{texto}\n"

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(contenido)
        return str(nombre_archivo)
    except Exception as e:
        return f"Error al guardar: {e}"


def exportar_conversacion_txt(historial: list, tema: str = "general") -> str:
    """Exporta el historial de la conversación actual a un archivo TXT."""
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    nombre_archivo = NOTES_DIR / f"charla_{tema}_{timestamp}.txt"

    try:
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(f"=== SESIÓN M.A.R.I.A. ({timestamp}) ===\n\n")
            for rol, mensaje in historial:
                f.write(f"[{rol.upper()}]: {mensaje}\n\n")
        return str(nombre_archivo)
    except Exception as e:
        return f"Error al exportar: {e}"
