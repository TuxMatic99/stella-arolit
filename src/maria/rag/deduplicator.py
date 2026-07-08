# -*- coding: utf-8 -*-
"""
Módulo de Filtrado y Deduplicación (RAG - Post-Procesamiento)
Utiliza BM25 para rankear oraciones y Jaccard para eliminar redundancias.
"""

import re
from typing import List, Tuple
from rank_bm25 import BM25Okapi

from maria.utils.helpers import jaccard
from maria.config import UMBRAL_JACCARD_MINIMO


def deduplicar_y_filtrar_bm25(
    textos: List[str], fuentes: List[str], consulta: str, top_n: int
) -> Tuple[str, str]:
    """
    Toma fragmentos crudos, los divide en oraciones, los rankea por relevancia (BM25)
    y elimina los que dicen exactamente lo mismo (Jaccard).

    Returns:
        Tupla con (Contexto_Final_Limpio, Fuentes_Formateadas)
    """
    if not textos:
        return "", ""

    todas_oraciones = []
    fuente_por_oracion = []

    # 1. Fragmentación: Cortar párrafos gigantes en oraciones digeribles
    for i, texto in enumerate(textos):
        # Limpiamos dobles espacios y separamos por puntos
        texto_limpio = re.sub(r"\s+", " ", texto).strip()
        partes = re.split(r"(?<=[.!?])\s+", texto_limpio)

        # Ignorar "oraciones" que sean solo 3 o 4 palabras sueltas
        oraciones_validas = [o.strip() for o in partes if len(o.split()) > 5]

        todas_oraciones.extend(oraciones_validas)
        fuente_por_oracion.extend([fuentes[i]] * len(oraciones_validas))

    if not todas_oraciones:
        return "", ""

    # 2. Rankeo (BM25): Buscar qué oraciones responden mejor a la consulta
    corpus_tokenizado = [o.lower().split() for o in todas_oraciones]
    consulta_tokenizada = consulta.lower().split()

    bm25 = BM25Okapi(corpus_tokenizado)
    scores = bm25.get_scores(consulta_tokenizada)

    # Tomamos el doble del top_n para tener margen de descarte
    mejores_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[
        : top_n * 2
    ]

    oraciones_finales = []
    fuentes_finales = []

    # 3. Deduplicación (Jaccard): Eliminar repetidos
    for idx in mejores_indices:
        candidata = todas_oraciones[idx]

        # Si la candidata NO se parece a ninguna que ya hayamos aceptado...
        es_redundante = any(
            jaccard(candidata, aceptada) > UMBRAL_JACCARD_MINIMO
            for aceptada in oraciones_finales
        )

        if not es_redundante:
            oraciones_finales.append(candidata)
            fuentes_finales.append(fuente_por_oracion[idx])

            # --- 🚨 FRENO DE MANO PARA AHORRAR CPU 🚨 ---
            # Si ya llenamos nuestra cuota de fragmentos limpios, salimos del bucle
            if len(oraciones_finales) >= top_n:
                break

    contexto_final = " ".join(oraciones_finales)

    # Formatear fuentes (eliminar duplicados manteniendo el orden)
    fuentes_unicas = list(dict.fromkeys(fuentes_finales))
    fuentes_str = "\n".join([f"  - {f}" for f in fuentes_unicas])

    return contexto_final, fuentes_str
