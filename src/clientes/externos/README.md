# MCP Client Externo

Puedes explorar varios **clientes Python** que se conectan a un **servidor MCP externo** (en este caso, el de Airbnb, Airtable, etc.). Ideal para ver cómo un cliente MCP habla con un servidor que no es tuyo y usa sus herramientas.

## Requisitos

- **Python 3.11** (con `asyncio`).
- **Node.js y `npx`**: el servidor de Airbnb se lanza con `npx`, así que necesitas Node instalado.
- Dependencias de Python: en [requirements.txt](./requirements.txt).

## Cómo ejecutarlo

1. Crea y activa un entorno virtual:

```sh
python3 -m venv venv
```

```sh
source venv/bin/activate
```

2. Instala las dependencias:
```sh
pip install -r requirements.txt
```

3. Ejecuta la aplicación
```sh
python src/mcp_client_externo/<cliente_que_quieres_ejecutar>.py
```

Cuando arranque, verás el mensaje de conexión, la lista de herramientas y el prompt. Escribe `salir` (o `exit`) cuando quieras terminar.

Si algo falla (por ejemplo, `npx` no encontrado o error al conectar al servidor), el propio cliente imprimirá el error con `traceback` para que sea más fácil depurar.
