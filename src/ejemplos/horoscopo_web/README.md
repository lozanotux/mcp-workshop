# 🔮 Chat Horóscopo (MCP + Web)

Este proyecto es un **chat web de horóscopos** que combina:

- **Flask** para la interfaz web
- **MCP (Model Context Protocol)** con un servidor que expone la herramienta `obtener_horoscopo`
- **Mistral** como LLM para entender si quieres un horóscopo o una respuesta de texto libre

Puedes preguntar cosas como *"Dame el horóscopo de Libra"* o *"¿Quién fue Albert Einstein?"* y el bot decide cuándo usar la herramienta de horóscopo y cuándo responder directamente. Todo desde una web bonita y oscura con estilo de chat.

---

## 📸 Cómo se ve el proyecto

![screenshot](../../../media/screenshot.png)

---

## 🚀 Cómo ejecutarlo

### 1. Entorno virtual (recomendado)

Desde la carpeta del proyecto (`mcp_horoscopo_web`):

```bash
python3 -m venv venv
```

Actívalo:

- **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```

### 2. Instalar dependencias

Con el entorno activado:

```bash
pip install -r requirements.txt
```

### 3. Arrancar la app web

```bash
python app.py
```

Por defecto Flask ejecuta la aplicación en `http://127.0.0.1:5000`. Abre esa URL en el navegador web y ya puedes chatear. 🎉

---

## 📁 Qué hace cada cosa

| Archivo        | Rol                                                                 |
|----------------|---------------------------------------------------------------------|
| `app.py`       | App Flask: página principal y ruta `/send` para enviar mensajes.    |
| `cliente.py`   | Cliente MCP: se conecta al servidor, llama a la herramienta o devuelve la respuesta del LLM. |
| `llm.py`       | Usa Mistral para decidir si usar `obtener_horoscopo` o responder en texto libre. |
| `servidor.py`  | Servidor MCP (FastMCP) con la herramienta `obtener_horoscopo`.      |
| `templates/index.html` | Interfaz del chat (estilo oscuro, gradientes, etc.).      |

---

## ⚠️ Notas

- **Mistral API Key:** Para poder ejecutar el chat, necesitarás configurar la API Key de tu cuenta de Mistral AI en el archivo [.env-example](.env-example) y renombrarlo a `.env`.

- **Modo terminal:** Si ejecutas `python cliente.py` directamente, tendrás una versión en consola del mismo flujo (útil para depurar).

Si algo no te cuadra o falla al levantar el proyecto, revisa que `python` sea 3.11+ y que el `venv` esté activado.
