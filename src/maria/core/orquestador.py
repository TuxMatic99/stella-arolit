# -*- coding: utf-8 -*-
"""
Orquestador Principal de M.A.R.I.A.
El corazón del sistema. Une el Enrutador, el RAG y los Modelos IA.
"""

import time
from typing import Tuple

from maria.routing.enrutador import analizar_intencion, traducir_termino
from maria.utils.helpers import purificar_keywords
from maria.rag.sqlite_fts import buscar_en_sqlite
from maria.rag.kiwix_api import buscar_en_kiwix
from maria.rag.deduplicator import deduplicar_y_filtrar_bm25
from maria.ollama.escritor import redactar_ensayo_streaming
from maria.config import MAX_TOKENS_NORMAL

# Códigos de color ANSI para debug
C_DIM = "\033[90m"
C_GREEN = "\033[92m"
C_RESET = "\033[0m"


def procesar_consulta_completa(pregunta: str) -> Tuple[str, str]:
    """
    Ejecuta el ciclo de cognición completo de Stella Arolit.
    Returns:
        (Respuesta_Generada, Fuentes_Consultadas)
    """
    t_inicio = time.time()

    # 1. Enrutamiento Lógico
    dominio, idioma_fuente, zims, modelo_ia, temperatura = analizar_intencion(pregunta)
    print(
        f"{C_DIM}[Router] Dominio: {dominio} | Modelo: {modelo_ia} | Temp: {temperatura}{C_RESET}"
    )

    # 2. Extracción de Keywords y Traducción
    kw_puras = purificar_keywords(pregunta)
    keywords = traducir_termino(kw_puras, idioma_fuente)
    print(f"{C_DIM}[Cognición] Keywords de Búsqueda: '{keywords}'{C_RESET}")

    # 3. Fase de Recuperación (RAG)
    textos_crudos = []
    fuentes_crudas = []
    max_fragmentos = 16 if dominio == "FILOSOFIA" else 8

    # Capa 1: Memoria Personal
    print(f"{C_DIM}[RAG] Consultando Hipocampo (SQLite)...{C_RESET}")
    t_sql, f_sql = buscar_en_sqlite(keywords, max_fragmentos)
    textos_crudos.extend(t_sql)
    fuentes_crudas.extend(f_sql)

    # Capa 2: Biblioteca Externa
    if not textos_crudos:
        print(f"{C_DIM}[RAG] Consultando Biblioteca Offline (Kiwix)...{C_RESET}")
        t_kwx, f_kwx = buscar_en_kiwix(keywords, zims)
        textos_crudos.extend(t_kwx)
        fuentes_crudas.extend(f_kwx)

    if not textos_crudos:
        fallback = "Lo siento, no he encontrado información en mi base de datos local (SQLite) ni en la biblioteca offline (Kiwix) sobre este tema."
        print(f"\nStella Arolit: {fallback}\n")
        return fallback, "Sin fuentes"

    # 4. Fase de Filtrado (Deduplicación)
    print(
        f"{C_DIM}[Filtro] Deduplicando {len(textos_crudos)} fragmentos con BM25/Jaccard...{C_RESET}"
    )
    contexto_limpio, fuentes_str = deduplicar_y_filtrar_bm25(
        textos_crudos, fuentes_crudas, keywords, max_fragmentos
    )

    print(f"\n{C_GREEN}💾 FUENTES RECUPERADAS:{C_RESET}\n{fuentes_str}\n" + "-" * 60)

    # 5. Fase de Destilación (Opcional - Usar Prefrontal para reducir tokens si es muy largo)
    # Por ahora usaremos el contexto limpio directo para no gastar doble tiempo de CPU.
    contexto_final = contexto_limpio

    # 6. Redacción Final (Ollama Streaming)
    print(f"{C_DIM}[Inferencia] Encendiendo motor {modelo_ia}...{C_RESET}")
    respuesta, tps = redactar_ensayo_streaming(
        pregunta=pregunta,
        contexto=contexto_final,
        dominio=dominio,
        modelo=modelo_ia,
        temperatura=temperatura,
        limite_tokens=MAX_TOKENS_NORMAL,
    )

    t_total = time.time() - t_inicio
    print(
        f"{C_DIM}📊 Telemetría: Tiempo total {t_total:.1f}s | Velocidad IA: {tps:.2f} tokens/s{C_RESET}\n"
    )

    return respuesta, fuentes_str
