## Configurar un servidor MCP en tu cliente

Si quieres conectar un servidor MCP a clientes como ChatGPT o Claude Desktop, necesitarás configurar la conexión correctamente. Te explico el proceso paso a paso.

### Prerrequisitos

Primero, asegúrate de tener **Node.js** instalado en tu sistema. Si aún no lo tienes, puedes descargarlo desde [nodejs.org](https://nodejs.org/) o instalarlo usando tu gestor de paquetes preferido. Luego valida que la instalación quedo correcta verificando la version de `npm` y el propio `node`:

```sh
node --version
npm --version
```

### Instalación de supergateway

Una vez que tengas Node.js instalado, necesitarás instalar **supergateway**, que es la herramienta que actúa como puente entre tu cliente de IA y el servidor MCP. Instálalo globalmente usando npm:

```sh
npm install -g @modelcontextprotocol/server-supergateway
```

Este paquete te permitirá gestionar y validar las conexiones con tus servidores MCP de manera centralizada.

### Validar conectividad con el servidor MCP

Después de configurar tu servidor MCP en el cliente (ya sea ChatGPT, Claude Desktop u otro), es importante verificar que la conexión funciona correctamente. Para esto, ejecuta el siguiente comando de supergateway:

```sh
supergateway --sse $URL_MCP_SERVER
```