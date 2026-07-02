# Registro de Cambios (Changelog) - Stella Arolit

Todas las modificaciones notables de este proyecto se documentarán en este archivo.

## [v16.0.0] - 2026-07-02 (La Refactorización Modular)

### Añadido

- **Arquitectura:** Nuevo diseño modular basado en `src/maria/` (Separación de RAG, Routing, Ollama y UI).
- **Interfaz (TUI):** Nuevo menú de bienvenida interactivo y bucle de comandos (`cli.py`).
- **Sistema de Estudio:** Añadidos comandos `/nota`, `/resumen` y `/guardar` para exportar conocimiento a Markdown y TXT.
- **Telemetría:** Implementación de cálculo de velocidad (`tokens/s`) con suavizado exponencial para proteger el hardware.
- **Documentación:** Creados mapas de arquitectura usando Mermaid y Draw.io nativo.

### Cambiado

- El antiguo script monolítico `M.A.R.I.A. v15.0` fue deprecado.
- Reemplazo de dependencias `os.path` por `pathlib` para gestión moderna de rutas.
