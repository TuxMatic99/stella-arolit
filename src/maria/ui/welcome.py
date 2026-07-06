# -*- coding: utf-8 -*-
"""
Módulo de Bienvenida (TUI - Capa Visual)
Imprime el banner principal en arte ASCII con códigos de color ANSI.
"""


def print_banner() -> None:
    """Imprime el logotipo de Stella Arolit en la terminal."""

    # Códigos de escape ANSI para colores en la terminal de Linux
    C_BLUE = "\033[94m"
    C_CYAN = "\033[96m"
    C_YELLOW = "\033[93m"
    C_RESET = "\033[0m"
    C_BOLD = "\033[1m"

    banner = f"""
{C_BLUE}======================================================================{C_RESET}
{C_CYAN}{C_BOLD}
   _____   _______  ______  _       _          __      
  / ____| |__   __||  ____|| |     | |        /  \\     
 | (___      | |   | |__   | |     | |       / /\\ \\    
  \\___ \\     | |   |  __|  | |     | |      / /__\\ \\   
  ____) |    | |   | |____ | |____ | |____ /  ____  \\  
 |_____/     |_|   |______||______||______/_/      \\_\\ {C_RESET}
{C_YELLOW}
                      A R O L I T
{C_RESET}
{C_BLUE}======================================================================{C_RESET}
{C_BOLD}  Sistema M.A.R.I.A. v16.0 (Memoria Artificial Rápida e Inteligente){C_RESET}
  Filosofía: Cognoscere Pro Omnes (Conocimiento para Todos)
  Kernel: Offline-First | Arquitectura: Modular Local
{C_BLUE}======================================================================{C_RESET}
"""
    print(banner)


def print_system_status() -> None:
    """Imprime la simulación de carga de módulos del sistema."""
    C_GREEN = "\033[92m"
    C_RESET = "\033[0m"

    print(f"[{C_GREEN}✓{C_RESET}] Módulo de Memoria (SQLite FTS5) ........... OK")
    print(f"[{C_GREEN}✓{C_RESET}] Módulo de Enciclopedia (Kiwix ZIMs) ....... OK")
    print(f"[{C_GREEN}✓{C_RESET}] Enrutador Cognitivo ....................... OK")
    print(f"[{C_GREEN}✓{C_RESET}] Motor de Inferencias (Ollama) ............. READY\n")
