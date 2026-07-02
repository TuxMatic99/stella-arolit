# -*- coding: utf-8 -*-
"""
Interfaz de Línea de Comandos (CLI) interactiva.
Mantiene el bucle infinito de chat e intercepta los comandos de estudio.
"""

import sys
from maria.core.notebook import guardar_nota_markdown, exportar_conversacion_txt
from maria.ollama.prefrontal import resumir_texto
from maria.core.orquestador import procesar_consulta_completa

# Códigos de color ANSI
# ... resto de tu código ...
C_HUMAN = "\033[96m"  # Cyan
C_MARIA = "\033[93m"  # Yellow
C_GREEN = "\033[92m"  # Verde (Éxito)
C_RESET = "\033[0m"
C_BOLD = "\033[1m"


def iniciar_bucle_chat(configuracion: dict) -> None:
    """Inicia la sesión interactiva con soporte para comandos de estudio."""
    idioma = configuracion.get("idioma_global", "es")

    saludos = {
        "es": "Sesión iniciada. Escribe '/ayuda' para ver comandos.",
        "en": "Session started. Type '/ayuda' for commands.",
        "fr": "Session commencée. Tapez '/ayuda' pour les commandes.",
    }
    print(f"{C_BOLD}{saludos.get(idioma, saludos['es'])}{C_RESET}\n")

    historial_sesion = []
    ultimo_texto = ""  # Se usará como objetivo para el comando /resumen

    while True:
        try:
            entrada = input(
                f"{C_HUMAN}┌─[Tuxmatic@Laboratorio]─(Pregunta)\n└─> {C_RESET}"
            ).strip()

            if not entrada:
                continue

            # =======================================================
            # INTERCEPTADOR DE COMANDOS ESPECIALES
            # =======================================================
            if entrada.lower() in ["/salir", "/exit", "salir"]:
                print(
                    f"\n{C_MARIA}Apagando núcleo cognitivo... Hasta pronto, Director.{C_RESET}"
                )
                sys.exit(0)

            elif entrada.lower() == "/ayuda":
                print(f"\n{C_GREEN}📚 COMANDOS DEL SISTEMA DE ESTUDIO:{C_RESET}")
                print("  /nota [texto]  -> Guarda una idea como apunte Markdown.")
                print(
                    "  /guardar       -> Exporta toda la charla actual a un archivo TXT."
                )
                print(
                    "  /resumen       -> Sintetiza tu última entrada usando TinyLlama."
                )
                print("  /salir         -> Apaga el sistema.\n")
                continue

            elif entrada.lower().startswith("/nota"):
                contenido_nota = entrada[5:].strip()
                if contenido_nota:
                    ruta = guardar_nota_markdown(contenido_nota)
                    print(f"\n{C_GREEN}✅ Nota guardada en: {ruta}{C_RESET}\n")
                    ultimo_texto = contenido_nota
                else:
                    print(
                        f"\n{C_MARIA}⚠️ Uso correcto: /nota [escribe aquí tu idea]{C_RESET}\n"
                    )
                continue

            elif entrada.lower() == "/guardar":
                if not historial_sesion:
                    print(
                        f"\n{C_MARIA}⚠️ El historial está vacío. No hay nada que guardar.{C_RESET}\n"
                    )
                else:
                    ruta = exportar_conversacion_txt(historial_sesion)
                    print(
                        f"\n{C_GREEN}💾 Charla exportada con éxito en: {ruta}{C_RESET}\n"
                    )
                continue

            elif entrada.lower() == "/resumen":
                if not ultimo_texto:
                    print(
                        f"\n{C_MARIA}⚠️ No hay un texto previo válido para resumir.{C_RESET}\n"
                    )
                else:
                    print(
                        f"\n{C_MARIA}[TinyLlama] Sintetizando última entrada...{C_RESET}"
                    )
                    sintesis = resumir_texto(ultimo_texto)
                    print(f"{C_GREEN}✏️ Resumen: {sintesis}{C_RESET}\n")
                continue

            # =======================================================
            # FLUJO NORMAL DE CONVERSACIÓN (Llamada al Orquestador)
            # =======================================================
            historial_sesion.append(("Usuario", entrada))
            ultimo_texto = entrada

            # Llamada real al cerebro LLM
            respuesta_ia, fuentes = procesar_consulta_completa(entrada)

            # Guardamos la respuesta real en el historial
            historial_sesion.append(("Stella", respuesta_ia))

        except KeyboardInterrupt:
            print(
                f"\n\n{C_MARIA}[!] Interrupción manual (Ctrl+C). Apagando sistema...{C_RESET}"
            )
            sys.exit(0)
