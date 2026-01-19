# Arquitectura cliente-servidor de MCP

---

## La arquitectura cliente-servidor

MCP se basa en una **arquitectura cliente-servidor**:

| Componente | Rol | Ejemplos |
|------------|-----|----------|
| **Cliente MCP** | Quien pide información o acciones | Claude, Cursor, ChatGPT, n8n, microservicio, api, etc. |
| **Servidor MCP** | Quien expone datos y funciones | Servidores de Gmail, Airtable, horóscopo, etc. |

- El **cliente** se conecta al **servidor** usando el protocolo MCP.
- El servidor **no** es el modelo de IA: es una aplicación que ofrece **recursos**, **herramientas** y **prompts**.
- El modelo de IA forma parte del lado cliente (o de la aplicación que usa el cliente MCP) y decide **qué** pedir al servidor y **cuándo**.

---

## ¿Cómo funciona?

En términos sencillos:

1. **Conexión**  
   El cliente se conecta al servidor mediante un **transporte** (stdio, HTTP, SSE, etc.).

2. **Descubrimiento**  
   El cliente pregunta al servidor qué ofrece (recursos, herramientas, prompts) y obtiene una lista.

3. **Peticiones**  
   Cuando el usuario (o el modelo) necesita algo, el cliente envía una petición al servidor, por ejemplo:
   - *“Dame el recurso X”*
   - *“Ejecuta la herramienta Y con estos parámetros”*

4. **Respuesta**  
   El servidor responde con datos o el resultado de la acción, y el cliente los usa (por ejemplo, para pasárselos al modelo o mostrarlos al usuario).

---

## ¿Qué ofrece un servidor MCP?

Un servidor MCP puede exponer:

- **Recursos**  
  Datos que el cliente puede leer (similar a endpoints GET). Se usan para cargar contexto en el modelo (archivos, estados, etc.).

- **Herramientas (Tools)**  
  Acciones que el servidor puede ejecutar (similar a endpoints POST): enviar un email, crear una tarea, actualizar una hoja de cálculo, etc.

- **Prompts**  
  Plantillas reutilizables para guiar las interacciones con el modelo (por ejemplo: “resumir”, “traducir”, “formatear”).

---

## Resumen del flujo

```
[Usuario / Modelo de IA]  →  [Cliente MCP]  →  [Servidor MCP]  →  [Recursos, herramientas, prompts]
                                    ↑                                     ↓
                                    └────────── Respuestas y resultados ──┘
```

El **cliente** actúa como intermediario: habla con el modelo y, cuando hace falta, con el **servidor MCP**, que es quien tiene acceso real a los datos y a las acciones.

---

## Enlaces útiles

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Lista de servidores MCP](https://github.com/modelcontextprotocol/servers)
- [Configurar un servidor MCP en tu cliente](./coneccion-mcp-server.md)
