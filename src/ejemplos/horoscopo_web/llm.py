import json
import os

from mistralai import Mistral

from dotenv import load_dotenv

load_dotenv()

client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))


def build_prompt(user_message: str) -> str:
    return f"""
Eres un asistente útil y amable que contesta mensajes concretos y cortos de manera natural y cercana ya que interactuas en un chat de un sitio web con cliente.
Puedes:
1️⃣ Usar una herramienta para obtener horóscopos si el usuario lo pide.
2️⃣ Responder normalmente (texto libre) si la pregunta no es de horóscopo.

Herramienta disponible:
- obtener_horoscopo(signo: string) → Devuelve el horóscopo para un signo del zodiaco.

Ejemplos:

Usuario: "Dame el horóscopo de Aries"
Respuesta:
{{
  "tool": "obtener_horoscopo",
  "arguments": {{
    "signo": "Aries"
  }}
}}

Usuario: "Hola, ¿cómo estás?"
Respuesta:
{{
  "response": "¡Hola! Estoy aquí para ayudarte. ¿En qué puedo asistirte hoy?"
}}

Usuario: "¿Quién fue Albert Einstein?"
Respuesta:
{{
  "response": "Albert Einstein fue un físico alemán conocido por la teoría de la relatividad."
}}

Usuario: {user_message}
"""


async def interpret_with_mistral(user_message: str):
    prompt = build_prompt(user_message)

    response = client.chat.complete(
        model="mistral-large-latest",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    raw = response.choices[0].message.content

    # Quitamos bloques de código comunes
    clean = raw.strip()
    clean = clean.removeprefix("```json").removesuffix("```").strip()
    clean = clean.removeprefix("```").removesuffix("```").strip()

    try:
        return json.loads(clean)
    except Exception:
        return {"response": clean}
