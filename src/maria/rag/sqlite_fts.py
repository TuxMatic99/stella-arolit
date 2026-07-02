# -*- coding: utf-8 -*-
"""
Módulo de Recuperación Local (RAG - Capa 1)
Especializado en consultas de texto completo (FTS5) sobre la base de datos personal.
"""

import sqlite3
from typing import List, Tuple
from maria.config import SQLITE_DB


def buscar_en_sqlite(
    palabras_clave: str, top_n: int = 8
) -> Tuple[List[str], List[str]]:
    """
    Busca coincidencias en indice_personal.db usando SQLite FTS5.

    Args:
        palabras_clave: La cadena purificada a buscar.
        top_n: Cantidad máxima de fragmentos a recuperar.

    Returns:
        Una tupla con (lista_de_textos, lista_de_fuentes).
    """
    if not SQLITE_DB.exists():
        print(f"⚠️ [SQLite] No se encontró la base de datos en: {SQLITE_DB}")
        return [], []

    textos = []
    fuentes = []

    try:
        # Extraemos palabras de más de 2 letras y armamos la consulta FTS "PALABRA OR PALABRA"
        terminos_validos = [
            w for w in palabras_clave.split() if w.isalpha() and len(w) > 2
        ]
        if not terminos_validos:
            return [], []

        query_fts = " OR ".join(terminos_validos)

        # Conexión contextual (se cierra sola al salir del bloque with)
        with sqlite3.connect(SQLITE_DB) as conn:
            cursor = conn.execute(
                "SELECT contenido, archivo FROM documentos WHERE documentos MATCH ? ORDER BY rank LIMIT ?",
                (query_fts, top_n),
            )
            resultados = cursor.fetchall()

            for contenido, archivo in resultados:
                textos.append(contenido)
                fuentes.append(f"Archivo Personal -> {archivo}")

        return textos, fuentes

    except sqlite3.OperationalError as e:
        print(f"❌ [SQLite] Error en la consulta FTS5: {e}")
        return [], []
    except Exception as e:
        print(f"❌ [SQLite] Error inesperado: {e}")
        return [], []
