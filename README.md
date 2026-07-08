# 🌟 Stella Arolit – Cognoscer pro Omnes

**Motor de Ejecución:** M.A.R.I.A. *(Memoria Artificial Rápida e Inteligente de Arolit)*

**Misión:** Democratizar el acceso a la erudición y al conocimiento humano mediante Inteligencia Artificial local. Diseñada meticulosamente para operar en hardware modesto sin dependencia de internet, inspirada en las filosofías de liberación de información (Kopimismo) y la compasión universal.

---

## 🧠 Arquitectura Cognitiva (v16.1)

Stella no es un simple chat. Es un sistema RAG (Retrieval-Augmented Generation) de doble capa optimizado para **no asfixiar la memoria RAM ni el disco duro mecánico**:

1. **El Enrutador (Routing):** Analiza matemáticamente tu pregunta y decide qué dominio del conocimiento usar, asignando un modelo de IA específico y traduciendo la búsqueda si es necesario.
2. **El Hipocampo (SQLite):** Busca primero en tus propios apuntes universitarios (FTS5).
3. **La Biblioteca (Kiwix):** Si no sabe la respuesta, consulta enciclopedias offline en formato ZIM (Wikipedia, Wikiversity, StackOverflow).
4. **El Filtro (BM25 + Jaccard):** Deduplica y extrae solo las 6 mejores oraciones del texto para no saturar el procesador de 2 núcleos.
5. **El Profesor (Ollama):** Lee el contexto filtrado y redacta una respuesta coherente en tiempo real.

---

## ⚙️ Requisitos del Sistema

Este sistema fue forjado en las trincheras de un **Intel Celeron J1800 con 8GB de RAM y disco duro HDD**. Si tu PC tiene eso o algo mejor, Stella volará.

* **SO:** GNU/Linux (Probado en Ubuntu 24.04 LTS).
* **Python:** 3.10 o superior.
* **Motor IA:** [Ollama](https://ollama.com/) (Instalado y en ejecución).
* **Motor Enciclopédico:** [Kiwix-tools](https://kiwix.org/) (`kiwix-serve` activo en el puerto 8080).
* **Modelos IA Recomendados:** `qwen2.5:lite`, `tinyllama:latest` o `gemma2:2b`.

---

## 🛠️ Instalación y Despliegue

### 1. Clonar el repositorio

```bash
git clone [https://github.com/TuxMatic99/stella-arolit.git](https://github.com/TuxMatic99/stella-arolit.git)
cd stella-arolit
