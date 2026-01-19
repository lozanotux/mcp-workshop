import asyncio
import json
import traceback

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

server_params = StdioServerParameters(
    command="npx",
    args=[
        "-y",
        "@openbnb/mcp-server-airbnb",
        "--ignore-robots-txt",
    ],
)


async def run():
    try:
        print("🟢 Conectando al servidor MCP de Airbnb...")
        async with stdio_client(server_params) as (read, write):
            print("🔁 Sesión iniciada. Creando cliente MCP...")
            async with ClientSession(read, write) as session:
                await session.initialize()

                print("🛠️ Herramientas disponibles:")
                tools = await session.list_tools()
                for tool in tools.tools:
                    print(f"  - {tool.name}: {tool.description}")

                print("\n📌 Puedes usar 'airbnb_search' por ejemplo.\n")

                while True:
                    location = input("📍 ¿Dónde quieres buscar alojamiento?: ")
                    if location.lower() in {"salir", "exit", "quit", "q"}:
                        print("👋 ¡Hasta luego!")
                        break

                    try:
                        arguments = {
                            "location": location,
                            "checkin": "2026-02-01",
                            "checkout": "2026-02-05",
                            "adults": 2,
                            "ignoreRobotsText": True,
                        }

                        result = await session.call_tool(
                            "airbnb_search", arguments=arguments
                        )

                        print("🏠 Resultado:")
                        if result.content:
                            listings = json.loads(result.content[0].text).get("searchResults", [])
                            if listings:
                                for idx, item in enumerate(
                                    listings[:5], 1
                                ):  # Mostrar solo 5 primeros
                                    print(f"{item.get('id', 'Sin ID')}. {item.get('url', 'Sin URL')}")
                            else:
                                print("❗️ No se encontraron alojamientos.")
                        else:
                            print(
                                result.content
                                or "❗ No se recibió respuesta estructurada.\n"
                            )
                    except Exception as e:
                        print("❌ Error al ejecutar búsqueda:")
                        traceback.print_exc()

    except Exception:
        print("❌ Error general:")
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(run())
