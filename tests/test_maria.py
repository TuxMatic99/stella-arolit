# -*- coding: utf-8 -*-
"""
Pruebas Automatizadas de Stella Arolit (pytest)
Verifica que el núcleo lógico no se rompa en futuras actualizaciones.
"""

from src.maria.routing.enrutador import analizar_intencion
from src.maria.utils.helpers import purificar_keywords


def test_enrutador_filosofico():
    dominio, idioma, _, _, _ = analizar_intencion("Explícame la filosofía de Platón")
    assert dominio == "FILOSOFIA"
    assert idioma == "es"


def test_enrutador_redes():
    dominio, idioma, _, _, _ = analizar_intencion(
        "¿Cómo configuro el protocolo TCP IP?"
    )
    assert dominio == "REDES"
    assert idioma == "en"


def test_purificador_texto():
    resultado = purificar_keywords("¿Cómo funciona la asombrosa fotosíntesis?")
    assert "fotosíntesis" in resultado
    assert "cómo" not in resultado
    assert "funciona" not in resultado
