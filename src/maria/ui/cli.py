# -*- coding: utf-8 -*-
"""
Interfaz de Línea de Comandos (CLI) interactiva.
Mantiene el bucle infinito de chat (Usuario <-> M.A.R.I.A.)
"""

import sys

# Códigos de color ANSI para distinguir al humano de la IA
C_HUMAN = "\033[96m"  # Cyan
C_MARIA = "\033[93m"  # Yellow
C_RESET = "\033[0m"
C_BOLD = "\033[1m"


def iniciar_bucle_chat(configuracion: dict) -> None:
    """
    Inicia la sesión de terminal interactiva.
    Atrapa los comandos especiales (/ayuda, /salir) o envía la pregunta al Orquestador.
    """
    idioma = configuracion.get("idioma_global", "es")

    saludos = {
        "es": "Sesión iniciada. Escribe '/ayuda' para ver comandos o '/salir' para terminar.",
        "en": "Session started. Type '/ayuda' for commands or '/salir' to exit.",
        "fr": "Session commencée. Tapez '/ayuda' pour les commandes ou '/salir' pour quitter.",
    }
    mensaje_saludo = saludos.get(idioma, saludos["es"])

    print(f"{C_BOLD}{mensaje_saludo}{C_RESET}\n")

    while True:
        try:
            # El input que ve el usuario en la terminal
            entrada = input(
                f"{C_HUMAN}┌─[Tuxmatic@Laboratorio]─(Pregunta)\n└─> {C_RESET}"
            ).strip()

            # 1. Filtro de comandos vacíos
            if not entrada:
                continue

            # 2. Interceptador de Comandos del Sistema Operativo
            if entrada.lower() in ["/salir", "/exit", "salir", "exit"]:
                print(
                    f"\n{C_MARIA}Apagando núcleo cognitivo... Hasta pronto, Director.{C_RESET}"
                )
                sys.exit(0)

            elif entrada.lower() == "/ayuda":
                print("\n📚 COMANDOS DEL SISTEMA:")
                print(
                    "  /nota [texto]  -> Guarda una nota en formato Markdown en tu disco."
                )
                print("  /salir         -> Apaga el sistema de forma segura.")
                print(
                    "  (Cualquier otro texto se procesará como una consulta a la IA)\n"
                )
                continue

            # 3. Flujo normal: Enviar pregunta al Core (Orquestador)
            # NOTA: Comentado temporalmente hasta que creemos el Orquestador en la Fase 4
            # print(f"\n{C_MARIA}[Orquestador] Procesando consulta en dominio...{C_RESET}\n")
            # orquestador.procesar_pregunta(entrada)

            # Simulación temporal para la Fase 3
            print(
                f"\n{C_MARIA}Stella Arolit:{C_RESET} Has dicho: '{entrada}'. (El motor RAG se conectará en la Fase 4)\n"
            )

        except KeyboardInterrupt:
            # Atrapa el Ctrl+C para que no salga un error feo de Python rojo en la pantalla
            print(
                f"\n\n{C_MARIA}[!] Interrupción manual (Ctrl+C) detectada. Apagando sistema...{C_RESET}"
            )
            sys.exit(0)
