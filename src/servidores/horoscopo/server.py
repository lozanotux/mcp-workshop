from mcp.server.fastmcp import FastMCP
import random


mcp = FastMCP("Servidor MCP de Horóscopos")

@mcp.tool()
def obtener_horoscopo(signo: str) -> str:
    """
    Devuelve el horoscopo para un signo del zodiaco.

    Args:
        signo (str): signo del zodiaco (ej: piscis, leo, sagitario, etc.).
    
    Returns:
        str: prediccion diaria para el signo.
    """
    predictions = [
        "Hoy es un buen día para nuevas oportunidades.",
        "Manten la calma, se acerca una buena noticia.",
        "Confia en tus instintos y sigue adelante.",
        "Podrías recibir ayuda inesperada de alguien cercano.",
        "Estaras lleno de energía positiva durante todo el día."
    ]
    return (
        f"El horoscopo para {signo.capitalize()}"
        f" es: {random.choice(predictions)}"
    )


@mcp.tool()
def obtener_compatibilidad(signo: str) -> str:
    """
    Devuelve una breve descripcion de la compatibilidad de un signo del zodiaco con otro.

    Args:
        signo (str): signo del zodiaco (ej: piscis, leo, sagitario, etc.).
    
    Returns:
        str: texto describiendo los signos mas compatibles.
    """
    compatibilidades = {
        "aries": "alta compatibilidad con Leo y Sagitario.",
        "leo": "muy compatible con Aries y Géminis.",
        "cancer": "mejor afinidad con Tauro y Virgo.",
        "tauro": "fuerte compatibilidad con Cancer y Capricornio.",
        "virgo": "compatible con Tauro y Escorpio.",
        "geminis": "se lleva bien con Libra y Acuario.",
        "libra": "gran conexion con Géminis y Leo.",
        "escorpio": "compatibilidad alta con Virgo y Piscis.",
        "sagitario": "afinidad con Aries y Acuario.",
        "capricornio": "mejor relacion con Tauro y Virgo.",
        "acuario": "compatible con Géminis y Sagitario.",
        "piscis": "alta afinidad con Escorpio y Cancer."
    }
    return (
        f"El signo {signo.capitalize()} tiene {compatibilidades.get(signo.lower(), 'compatibilidad variada con otros signos')}"
    )


if __name__ == "__main__":
    mcp.run()
