# MCP

<div align="center">
  <a href="https://modelcontextprotocol.io/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./media/mcp-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="./media/mcp.png">
      <img alt="MCP Logo" width="256px">
    </picture>
  </a>
</div>


Model Context Protocol (MCP), el nuevo protocolo que permite que tus agentes de IA no solo conversen o generen texto, sino que tomen decisiones y actúen de forma automática en el mundo digital. Permite conectar aplicaciones como Claude, Cursor o ChatGPT con otras plataformas y servicios para ejecutar acciones concretas como enviar un correo, crear una tarea en un tablero kanban, publicar un mensaje en Slack o actualizar datos en un CRM. Todo simplemente escribiendo en lenguaje natural.

## Colección de Servidores MCP

En el siguiente enlace podrás encontrar una lista de servidores MCP: [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)

## Agentes de Voz

Para crear un agente de voz, podemos usar algunos de los siguientes servicios:

- [VAPI](https://vapi.ai/)
- [ElevenLabs](https://elevenlabs.io/)
- [Retell AI](https://www.retellai.com/)

Para mas información sobre como implementar un agente de IA con voz usando **VAPI** vea el documento: [vapi/README.md](./vapi/README.md).

## Tabla de Contenidos

1. Fundamentos

   1.1. [Arquitectura cliente-servidor de MCP](./docs/arquitectura-cliente-servidor-mcp.md)

2. n8n (automatización y workflows)

   2.1. [Introducción a n8n local](./docs/n8n/introduccion.md)
  
   2.2. [Configurar un servidor MCP en tu cliente](./docs/n8n/coneccion-mcp-server.md)
  
   2.3. [Recursos n8n](./n8n/README.md) — Workflows de ejemplo y datos de muestra

3. Agentes de voz (VAPI)

   3.1. [VAPI – Agentes de voz y Airtable](./vapi/README.md)

4. Ejemplos y código

   4.1. [Servidor MCP: Horóscopo](./src/servidores/horoscopo/README.md)

   4.2. [Clientes MCP externos](./src/clientes/externos/README.md) — Conectar con servidores MCP externos (Airbnb, Airtable, etc.)

   4.3. [Chat Horóscopo (MCP + Web)](./src/ejemplos/horoscopo_web/README.md) — Flask, MCP y Mistral

