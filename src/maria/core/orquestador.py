# -*- coding: utf-8 -*-
"""
Orquestador Principal de M.A.R.I.A.
Incluye Interceptación de Memoria Caché (Hipocampo).
"""

import time
import json
import hashlib
from typing import Tuple

from maria.plugins.rapidos import interceptor_heuristico
from maria.routing.enrutador import analizar_intencion, traducir_termino
from maria.utils.helpers import purificar_keywords
from maria.rag.sqlite_fts import buscar_en_sqlite
from maria.rag.kiwix_api import buscar_en_kiwix
from maria.rag.deduplicator import deduplicar_y_filtrar_bm25
from maria.ollama.escritor import redactar_ensayo_streaming
from maria.config import MAX_TOKENS_NORMAL, MAX_FRAGMENTOS_RAG, ARCHIVO_CACHE

C_DIM = "\033[90m"
C_GREEN = "\033[92m"
C_RESET = "\033[0m"


def cargar_cache() -> dict:
    if ARCHIVO_CACHE.exists():
        with open(ARCHIVO_CACHE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def guardar_cache(cache_data: dict):
    with open(ARCHIVO_CACHE, "w", encoding="utf-8") as f:
        json.dump(cache_data, f, ensure_ascii=False, indent=4)


def procesar_consulta_completa(
    pregunta: str,
    modelo_forzado: str = None,
    idioma_sistema: str = "es",
    fuente_forzada: str = "auto",
) -> Tuple[str, str]:
    t_inicio = time.time()

    # 0.5 Intercepción Heurística (Plugins rápidos de 0 tokens)
    respuesta_rapida = interceptor_heuristico(pregunta)
    if respuesta_rapida:
        print(
            f"{C_GREEN}⚡ [Plugin] Resuelto por heurística nativa (0 tokens).{C_RESET}"
        )
        return respuesta_rapida, "Módulo Interno de Python"

    # 0. Intercepción del Hipocampo (Caché MD5)
    hash_pregunta = hashlib.md5(pregunta.lower().encode("utf-8")).hexdigest()
    cache_data = cargar_cache()

    if hash_pregunta in cache_data and fuente_forzada == "auto":
        print(f"{C_GREEN}⚡ [Hipocampo] Memoria recuperada instantáneamente.{C_RESET}")
        return (
            cache_data[hash_pregunta]["respuesta"],
            cache_data[hash_pregunta]["fuentes"],
        )

    # 1. Enrutamiento Lógico
    dominio, idioma_fuente, zims, modelo_ia_auto, temperatura = analizar_intencion(
        pregunta
    )
    modelo_ia = modelo_forzado if modelo_forzado else modelo_ia_auto
    print(
        f"{C_DIM}[Router] Dominio: {dominio} | Modelo Activo: {modelo_ia} | Temp: {temperatura}{C_RESET}"
    )

    # 2. Extracción y RAG
    kw_puras = purificar_keywords(pregunta)
    keywords = traducir_termino(kw_puras, idioma_fuente)
    textos_crudos, fuentes_crudas = [], []
    max_fragmentos = MAX_FRAGMENTOS_RAG

    if fuente_forzada in ["auto", "apuntes"]:
        t_sql, f_sql = buscar_en_sqlite(keywords, max_fragmentos)
        textos_crudos.extend(t_sql)
        fuentes_crudas.extend(f_sql)

    if fuente_forzada in ["auto", "kiwix"] and (
        not textos_crudos or fuente_forzada == "kiwix"
    ):
        t_kwx, f_kwx = buscar_en_kiwix(keywords, zims)
        textos_crudos.extend(t_kwx)
        fuentes_crudas.extend(f_kwx)

    # 3. Filtrado
    if textos_crudos:
        contexto_final, fuentes_str = deduplicar_y_filtrar_bm25(
            textos_crudos, fuentes_crudas, keywords, max_fragmentos
        )
    else:
        contexto_final = ""
        fuentes_str = (
            "Memoria Paramétrica"
            if fuente_forzada in ["ia", "internet"]
            else "Sin resultados"
        )

    # 4. Redacción Final
    respuesta, tps = redactar_ensayo_streaming(
        pregunta=pregunta,
        contexto=contexto_final,
        dominio=dominio,
        modelo=modelo_ia,
        temperatura=temperatura,
        limite_tokens=MAX_TOKENS_NORMAL,
        idioma=idioma_sistema,
    )

    t_total = time.time() - t_inicio
    print(
        f"{C_DIM}📊 Telemetría: Tiempo {t_total:.1f}s | Velocidad IA: {tps:.2f} tokens/s{C_RESET}\n"
    )

    # 5. Persistencia en Hipocampo
    if fuente_forzada == "auto":
        cache_data[hash_pregunta] = {"respuesta": respuesta, "fuentes": fuentes_str}
        guardar_cache(cache_data)

    return respuesta, fuentes_str
