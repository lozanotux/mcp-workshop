# MCP Server Local - Generador de Horóscopos

## ¿Qué hace este MCP?

Este servidor MCP proporciona una herramienta para obtener horóscopos personalizados según el signo del zodiaco. El servidor está implementado usando **FastMCP**, un framework que simplifica la creación de servidores MCP en Python.

Este servidor MCP expone una herramienta llamada `obtener_horoscopo` que:

- Recibe un signo del zodiaco como parámetro
- Devuelve una predicción aleatoria personalizada para ese signo
- Puede ser utilizado por agentes de IA (como Claude, Cursor, ChatGPT) para proporcionar horóscopos a los usuarios

## Requisitos

- Python 3.11.13 (o compatible)
- Dependencias listadas en [requirements.txt](./requirements.txt)

## Instalación

1. Asegúrate de tener Python 3.11.13 instalado 

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### **Configurar en Cursor/Claude Desktop**

Para usar este servidor MCP con Cursor o Claude Desktop, necesitas agregarlo a tu configuración:

Agrega la siguiente configuración en tu archivo de configuración de MCP:

```json
{
  "mcpServers": {
    "horoscopo-local": {
      "command": "/ruta/completa/a/virtual-env/bin/python",
      "args": [
        "/ruta/completa/a/server.py"
      ]
    }
  }
}
```

### Usar la herramienta

Una vez configurado, puedes pedirle a tu agente de IA:

- "Podrías darme el horóscopo de hoy para Piscis?"
- "Dame el horóscopo para Escorpio"
- "¿Qué dice el horóscopo de Aries?"

El agente utilizará automáticamente la herramienta `obtener_horoscopo` para proporcionarte una predicción aleatoria.
