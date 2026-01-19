## n8n local

![banner](../../media/n8n.png)

**n8n** es una herramienta de automatización de flujos de trabajo (workflow automation) de código abierto que permite conectar diferentes servicios y APIs mediante una interfaz visual. En el contexto de **MCP (Model Context Protocol)**, n8n actúa como un servidor MCP que puede exponer sus capacidades de automatización a modelos de lenguaje, permitiendo que estos interactúen con diversos servicios y sistemas a través de workflows configurados.

Al ejecutar n8n en nuestra máquina local nos permite desarrollar, probar y ejecutar flujos de trabajo sin depender de servicios en la nube. Para lograr esto:

1. Debemos crear un volumen para guardar los datos de la instancia de **n8n**:

```sh
podman volume create n8n_data
```

2. Ejecutar una instancia de n8n en un contenedor:

```sh
podman run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

La interfaz queda disponible en `http://localhost:5678`.