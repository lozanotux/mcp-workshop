import random

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Servidor MCP de Horóscopos")


@mcp.tool()
def obtener_horoscopo(signo: str) -> str:
    """
    Devuelve el horoscopo para un signo del zodiaco.
    """
    predictions = [
        "Hoy es un buen día para nuevas oportunidades.",
        "Manten la calma, se acerca una buena noticia.",
        "Confia en tus instintos y sigue adelante.",
        "Podrías recibir ayuda inesperada de alguien cercano.",
        "Estaras lleno de energía positiva durante todo el día.",
    ]
    return (
        f"El horoscopo para {signo.capitalize()}" f" es: {random.choice(predictions)}"
    )


if __name__ == "__main__":
    mcp.run()
