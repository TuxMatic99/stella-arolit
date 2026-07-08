# -*- coding: utf-8 -*-
"""
Interfaz de Línea de Comandos (CLI) interactiva.
Mantiene el bucle infinito de chat e intercepta los comandos de estudio.
"""

import sys
import readline  # noqa: F401
from maria.core.notebook import guardar_nota_markdown, exportar_conversacion_txt
from maria.ollama.prefrontal import resumir_texto
from maria.core.orquestador import procesar_consulta_completa
from maria.config import ARCHIVO_CACHE
from maria.utils.helpers import cargar_json, guardar_json

# Códigos de color ANSI
C_HUMAN = "\033[96m"  # Cyan
C_MARIA = "\033[93m"  # Yellow
C_GREEN = "\033[92m"  # Verde
C_RESET = "\033[0m"
C_BOLD = "\033[1m"
C_DIM = "\033[90m"  # Gris para ejemplos


def _imprimir_ayuda(idioma: str) -> None:
    """Imprime el manual de usuario detallado."""
    if idioma == "en":
        print(f"\n{C_GREEN}{C_BOLD}📚 STELLA AROLIT - USER MANUAL{C_RESET}")
        print("-" * 50)
        print(f"{C_BOLD}1. Note Taking & Export:{C_RESET}")
        print(
            "  /nota [text]      Saves an idea to your hard drive in Markdown format."
        )
        print("  /n [text]         (Shortcut) Same as /nota.")
        print(
            f"                    {C_DIM}Example: /n I need to research quantum physics tomorrow.{C_RESET}"
        )
        print(
            "  /resumen          Uses TinyLlama to quickly summarize your last note/input."
        )
        print("  /r                (Shortcut) Same as /resumen.")
        print(
            "  /guardar          Exports your entire current conversation to a TXT file."
        )

        print(f"\n{C_BOLD}2. Brain Control (Models):{C_RESET}")
        print("  /modelo [name]    Forces Stella to use a specific AI model.")
        print("  /m [name]         (Shortcut) Same as /modelo.")
        print(f"                    {C_DIM}Example: /m smollm2:1.7b{C_RESET}")
        print("  /modelo auto      Returns decision-making power to the Auto Router.")
        print("  /limpiar          Clears the current conversation history from RAM.")

        print(f"\n{C_BOLD}3. Knowledge Source:{C_RESET}")
        print(
            "  /fuente auto      (Default) Searches PDFs first, then Kiwix if needed."
        )
        print("  /f [source]       (Shortcut) Same as /fuente.")
        print("  /fuente apuntes   Forces searching ONLY in your local PDFs.")
        print("  /fuente kiwix     Forces searching ONLY in the offline Wikipedia.")
        print(
            "  /fuente ia        Bypasses local files; uses the AI's internal parametric memory."
        )

        print(f"\n{C_BOLD}4. System Preferences:{C_RESET}")
        print("  /idioma en        Sets the system language to English.")
        print("  /idioma es        Sets the system language to Spanish.")
        print("  /salir            Safely shuts down the cognitive core.\n")
    else:
        print(f"\n{C_GREEN}{C_BOLD}📚 STELLA AROLIT - MANUAL DE USUARIO{C_RESET}")
        print("-" * 50)
        print(f"{C_BOLD}1. Toma de Notas y Exportación:{C_RESET}")
        print(
            "  /nota [texto]     Guarda tu idea en el disco duro en formato Markdown."
        )
        print("  /n [texto]        (Atajo) Igual que /nota.")
        print(
            f"                    {C_DIM}Ejemplo: /n Debo investigar sobre física cuántica mañana.{C_RESET}"
        )
        print(
            "  /resumen          Usa TinyLlama para crear un resumen rápido de tu última nota."
        )
        print("  /r                (Atajo) Igual que /resumen.")
        print("  /guardar          Exporta toda tu charla actual a un archivo TXT.")

        print(f"\n{C_BOLD}2. Control de Cerebros (Modelos & Memoria):{C_RESET}")
        print("  /modelo [nombre]  Fuerza a Stella a usar un modelo de IA específico.")
        print("  /m [nombre]       (Atajo) Igual que /modelo.")
        print(f"                    {C_DIM}Ejemplo: /m smollm2:1.7b{C_RESET}")
        print(
            "  /modelo auto      Le devuelve el control de decisión al Enrutador Automático."
        )
        print(
            "  /limpiar          Borra el historial de la conversación actual de la memoria RAM."
        )

        print(f"\n{C_BOLD}3. Fuente de Conocimiento:{C_RESET}")
        print(
            "  /fuente auto      (Por defecto) Busca primero en tus PDFs, luego en Kiwix."
        )
        print("  /f [fuente]       (Atajo) Igual que /fuente.")
        print(
            "  /fuente apuntes   Fuerza la búsqueda ÚNICAMENTE en tus apuntes locales."
        )
        print(
            "  /fuente kiwix     Fuerza la búsqueda ÚNICAMENTE en la enciclopedia offline."
        )
        print(
            "  /fuente ia        Ignora los archivos; usa el conocimiento interno (memoria) de la IA."
        )

        print(f"\n{C_BOLD}4. Preferencias del Sistema:{C_RESET}")
        print("  /idioma es        Cambia el idioma del sistema a Español.")
        print("  /idioma en        Cambia el idioma del sistema a Inglés.")
        print("  /salir            Apaga el núcleo cognitivo de forma segura.\n")


def iniciar_bucle_chat(configuracion: dict) -> None:
    """Inicia la sesión interactiva con soporte dinámico de idiomas y fuentes."""
    idioma_actual = configuracion.get("idioma_global", "es")

    saludos = {
        "es": "Sesión iniciada. Escribe '/ayuda' para ver el manual de comandos.",
        "en": "Session started. Type '/ayuda' to read the command manual.",
    }
    print(f"{C_BOLD}{saludos.get(idioma_actual, saludos['es'])}{C_RESET}\n")

    historial_sesion = []
    ultimo_texto = ""
    modelo_forzado = None
    fuente_forzada = "auto"

    while True:
        try:
            prompt_texto = "Pregunta" if idioma_actual == "es" else "Question"
            entrada = input(
                f"{C_HUMAN}┌─[Tuxmatic@Laboratorio]─({prompt_texto})\n└─> {C_RESET}"
            ).strip()

            if not entrada:
                continue

            # --- ⚡ INYECCIÓN DE ALIAS DINÁMICOS ---
            alias_map = {
                "/n ": "/nota ",
                "/r": "/resumen",
                "/m ": "/modelo ",
                "/f ": "/fuente ",
            }

            # Revisa si la entrada empieza con algún alias y lo sustituye por el comando real
            for alias, original in alias_map.items():
                if entrada.lower().startswith(alias):
                    entrada = entrada.replace(alias, original, 1)
                    break

            if entrada.lower() in ["/salir", "/exit", "salir"]:
                despedida = (
                    "Apagando núcleo cognitivo... Hasta pronto."
                    if idioma_actual == "es"
                    else "Shutting down cognitive core... See you soon."
                )
                print(f"\n{C_MARIA}{despedida}{C_RESET}")
                sys.exit(0)

            elif entrada.lower() in ["/ayuda", "/help"]:
                _imprimir_ayuda(idioma_actual)
                continue

            # --- 🧹 CONTROL DE MEMORIA: COMANDO /LIMPIAR ---
            elif entrada.lower() == "/limpiar":
                historial_sesion.clear()
                msg = (
                    "🧹 [Control de Memoria] El contexto ha sido purgado de la RAM. La IA ha olvidado la charla actual."
                    if idioma_actual == "es"
                    else "🧹 [Memory Control] Context purged from RAM. The AI has forgotten the current chat."
                )
                print(f"\n{C_GREEN}{msg}{C_RESET}\n")
                continue

            elif entrada.lower().startswith("/idioma"):
                nuevo_idioma = entrada[8:].strip().lower()
                if nuevo_idioma in ["es", "en"]:
                    idioma_actual = nuevo_idioma
                    cache_data = cargar_json(ARCHIVO_CACHE)
                    cache_data["preferencias"]["idioma_global"] = nuevo_idioma
                    guardar_json(ARCHIVO_CACHE, cache_data)
                    msg = (
                        "✅ Idioma cambiado a Español."
                        if nuevo_idioma == "es"
                        else "✅ Language switched to English."
                    )
                    print(f"\n{C_GREEN}{msg}{C_RESET}\n")
                else:
                    print(f"\n{C_MARIA}⚠️ Uso: /idioma es | /idioma en{C_RESET}\n")
                continue

            elif entrada.lower().startswith("/modelo"):
                nuevo_modelo = entrada[7:].strip()
                if nuevo_modelo.lower() == "auto" or not nuevo_modelo:
                    modelo_forzado = None
                    msg = (
                        "🔄 Control devuelto al Enrutador Automático."
                        if idioma_actual == "es"
                        else "🔄 Control returned to Auto Router."
                    )
                    print(f"\n{C_GREEN}{msg}{C_RESET}\n")
                else:
                    modelo_forzado = nuevo_modelo
                    msg = (
                        f"🔒 Modelo forzado a: {modelo_forzado}"
                        if idioma_actual == "es"
                        else f"🔒 Model forced to: {modelo_forzado}"
                    )
                    print(f"\n{C_GREEN}{msg}{C_RESET}\n")
                continue

            elif entrada.lower().startswith("/fuente"):
                nueva_fuente = entrada[8:].strip().lower()
                if nueva_fuente in ["auto", "apuntes", "kiwix", "ia", "internet"]:
                    fuente_forzada = nueva_fuente
                    msg = (
                        f"🔍 Fuente forzada a: {fuente_forzada.upper()}"
                        if idioma_actual == "es"
                        else f"🔍 Source forced to: {fuente_forzada.upper()}"
                    )
                    print(f"\n{C_GREEN}{msg}{C_RESET}\n")
                else:
                    print(
                        f"\n{C_MARIA}⚠️ Uso: /fuente [auto | apuntes | kiwix | ia | internet]{C_RESET}\n"
                    )
                continue

            elif entrada.lower().startswith("/nota"):
                contenido = entrada[5:].strip()
                if contenido:
                    ruta = guardar_nota_markdown(contenido)
                    print(f"\n{C_GREEN}✅ Nota guardada en: {ruta}{C_RESET}\n")
                    ultimo_texto = contenido
                    historial_sesion.append(("Usuario (Nota)", contenido))
                else:
                    print(f"\n{C_MARIA}⚠️ Vacío / Empty{C_RESET}\n")
                continue

            elif entrada.lower() == "/guardar":
                if not historial_sesion:
                    print(
                        f"\n{C_MARIA}⚠️ El historial está vacío. No hay nada que guardar.{C_RESET}\n"
                    )
                else:
                    ruta = exportar_conversacion_txt(historial_sesion)
                    print(f"\n{C_GREEN}💾 Charla exportada en: {ruta}{C_RESET}\n")
                continue

            elif entrada.lower() == "/historial":
                from maria.config import NOTES_DIR

                archivos = list(NOTES_DIR.glob("*.txt"))
                if archivos:
                    print(f"\n{C_GREEN}📜 Historial de Charlas Exportadas:{C_RESET}")
                    for i, arch in enumerate(archivos, 1):
                        print(f"  {i}. {arch.name}")
                    print(
                        f"{C_DIM}(Tus ensayos están guardados en {NOTES_DIR}){C_RESET}\n"
                    )
                else:
                    print(
                        f"\n{C_MARIA}⚠️ No hay charlas exportadas aún. Usa /guardar primero.{C_RESET}\n"
                    )
                continue

            elif entrada.lower() == "/resumen":
                if ultimo_texto:
                    print(f"\n{C_MARIA}[TinyLlama] Procesando...{C_RESET}")
                    print(
                        f"{C_GREEN}✏️ Resumen: {resumir_texto(ultimo_texto)}{C_RESET}\n"
                    )
                else:
                    print(f"\n{C_MARIA}⚠️ Nada que resumir.{C_RESET}\n")
                continue

            # =======================================================
            # FLUJO NORMAL DE CONVERSACIÓN Y RAG
            # =======================================================
            historial_sesion.append(("Usuario", entrada))
            ultimo_texto = entrada

            # ATENCIÓN: Llamamos al orquestador con todas las variables de contexto
            respuesta_ia, fuentes = procesar_consulta_completa(
                entrada, modelo_forzado, idioma_actual, fuente_forzada
            )

            historial_sesion.append(("Stella", respuesta_ia))

        except KeyboardInterrupt:
            # Ya no cerramos el programa, solo abortamos la acción actual
            print(
                f"\n\n{C_MARIA}[!] Operación cancelada. Regresando al inicio...{C_RESET}"
            )
            continue

        except EOFError:
            # Ctrl+D sí apagará el sistema
            print(f"\n{C_MARIA}Apagando núcleo cognitivo...{C_RESET}")
            sys.exit(0)
