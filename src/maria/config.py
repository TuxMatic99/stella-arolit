# -*- coding: utf-8 -*-
"""
Panel de Control Maestro (Stella Arolit v16.0)
Aquí se definen todas las constantes, rutas y modelos del sistema.
"""

from pathlib import Path

# ==============================================================================
# 📂 RUTAS DEL SISTEMA (Resueltas dinámicamente)
# ==============================================================================
# Path.home() apunta a /home/mario automáticamente.
BASE_DIR = Path.home() / "Proyectos" / "stella-arolit"
DATA_DIR = BASE_DIR / "data"
MEMORIA_DIR = DATA_DIR / "memoria"

# Aseguramos que las carpetas de datos existan al arrancar
MEMORIA_DIR.mkdir(parents=True, exist_ok=True)

# Rutas de Bases de Datos y Diccionarios
SQLITE_DB = Path.home() / "Biblioteca_Privada" / "indice_personal.db"
KIWIX_LIBRARY = Path("/home/mario/Biblioteca/Kiwix Data/library.xml")

# Archivos de Persistencia JSON (Fase Transitoria)
ARCHIVO_MEMORIA = MEMORIA_DIR / "maria_memoria_v16.json"
ARCHIVO_CACHE = MEMORIA_DIR / "maria_cache_v16.json"
ARCHIVO_VELOCIDAD = MEMORIA_DIR / "maria_speed_v16.json"

# ==============================================================================
# 🧠 CONFIGURACIÓN DE IA LOCAL (Ollama)
# ==============================================================================
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Modelos disponibles en el hardware
AGENTE_PREFRONTAL = "tinyllama:latest"  # Tareas lógicas y resúmenes (Rapidez)
AGENTE_ESCRITOR = "gemma2:2b"  # Ensayos y redacción (Profundidad)
AGENTE_LITE = "qwen2.5:lite"  # Respaldo multipropósito

# Parámetros de Inferencia de Hardware Modesto
MAX_TOKENS_BREVE = 300
MAX_TOKENS_NORMAL = 600
MAX_TOKENS_EXTENSO = 1000
MAX_TOKENS_MAXIMO = 1500

# ==============================================================================
# ⚙️ REGLAS DE RECUPERACIÓN (RAG)
# ==============================================================================
UMBRAL_JACCARD_MINIMO = 0.65  # Similitud para descartar oraciones repetidas
TIMEOUT_KIWIX = 25  # Segundos máximos esperando al servidor Kiwix
