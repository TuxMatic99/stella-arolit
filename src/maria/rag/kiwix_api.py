# -*- coding: utf-8 -*-
"""
Módulo de Recuperación Enciclopédica (RAG - Capa 2)
Interacciona con el servidor local de Kiwix (kiwix-serve) a través de solicitudes HTTP.
"""

import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from typing import List, Tuple

from maria.config import KIWIX_LIBRARY, TIMEOUT_KIWIX


def _obtener_mapeo_zims() -> dict:
    """Lee el library.xml de Kiwix para mapear nombres de libros a sus UUIDs."""
    mapeo = {}
    if not KIWIX_LIBRARY.exists():
        return mapeo

    try:
        tree = ET.parse(KIWIX_LIBRARY)
        for book in tree.getroot().findall(".//book"):
            nombre = book.get("name")
            uuid = book.get("id")
            if nombre and uuid:
                mapeo[nombre.lower()] = uuid
    except Exception as e:
        print(f"⚠️ [Kiwix] No se pudo leer el mapeo de ZIMs: {e}")
    return mapeo


def buscar_en_kiwix(
    palabras_clave: str, prioridad_zims: List[str]
) -> Tuple[List[str], List[str]]:
    """
    Realiza una búsqueda jerárquica en los ZIMs proporcionados.
    Se detiene en el momento en que encuentra información en algún ZIM.
    """
    mapeo = _obtener_mapeo_zims()
    if not mapeo:
        print("⚠️ [Kiwix] Mapeo vacío. Abortando búsqueda en Kiwix.")
        return [], []

    query = urllib.parse.quote(palabras_clave)
    textos = []
    fuentes = []

    # Búsqueda en cascada según la prioridad que mande el Enrutador
    for zim_target in prioridad_zims:
        for nombre_zim, uuid in [
            (n, u) for n, u in mapeo.items() if zim_target.lower() in n
        ]:
            url_busqueda = f"http://127.0.0.1:8080/search?books.id={uuid}&pattern={query}&format=xml"

            try:
                req = urllib.request.urlopen(url_busqueda, timeout=TIMEOUT_KIWIX)
                xml_data = req.read()
                items = ET.fromstring(xml_data).findall(".//item")

                # Si encuentra artículos, toma el primero y extrae el texto limpio
                if items:
                    href = items[0].find("link").text
                    url_articulo = f"http://127.0.0.1:8080{href}"

                    req_art = urllib.request.urlopen(
                        url_articulo, timeout=TIMEOUT_KIWIX
                    )
                    html_content = req_art.read()

                    # Extraer texto plano sin etiquetas HTML
                    texto_limpio = BeautifulSoup(html_content, "html.parser").get_text(
                        separator=" "
                    )

                    textos.append(texto_limpio)
                    fuentes.append(f"Kiwix ZIM → {nombre_zim}")
                    break  # Sale del bucle interno (ya encontró en este ZIM)

            except TimeoutError:
                print(f"⏳ [Kiwix] Tiempo de espera agotado buscando en {nombre_zim}")
            except Exception:
                # Fallos silenciosos para no inundar la terminal si un ZIM falla
                pass

        # Si ya encontró textos en el ZIM actual, no busca en los demás de menor prioridad
        if textos:
            break

    return textos, fuentes
