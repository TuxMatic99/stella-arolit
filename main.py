#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
==============================================================================
PROYECTO: Stella Arolit – Cognoscere Pro Omnes
SISTEMA:  M.A.R.I.A. v16.0 (Memoria Artificial Rápida e Inteligente de Arolit)
MISIÓN:   Sistema Operativo de Conocimiento Local para Hardware Modesto.
==============================================================================
"""

import sys
from pathlib import Path

# Ajuste crítico de rutas ANTES de importar nuestros propios módulos
ruta_src = Path(__file__).resolve().parent / "src"
if str(ruta_src) not in sys.path:
    sys.path.insert(0, str(ruta_src))

from maria.ui.welcome import print_banner, print_system_status  # noqa: E402
from maria.ui.setup import verificar_configuracion  # noqa: E402
from maria.ui.cli import iniciar_bucle_chat  # noqa: E402


def arrancar_sistema():
    """Secuencia de inicio (Boot) de M.A.R.I.A."""
    try:
        print_banner()
        print_system_status()

        # 1. Cargar preferencias o pedir idioma por primera vez
        configuracion = verificar_configuracion()

        # 2. Entregar el control al bucle interactivo de la TUI
        iniciar_bucle_chat(configuracion)

    except Exception as e:
        print(f"\n[!] Error crítico en el núcleo de arranque: {e}")
        sys.exit(1)


if __name__ == "__main__":
    arrancar_sistema()
