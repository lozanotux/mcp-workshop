# VAPI – Agentes de voz

Configuraciones para **agentes de voz con VAPI** de un centro de bienestar: atención por teléfono, consulta de turnos y uso de Airtable.

---

## Archivos

| Archivo | Qué hace |
|---------|----------|
| **`1.airtable_tool.json`** | Herramienta **obtener_servicios**: llamada GET a Airtable para leer turnos/servicios. Tipo `apiRequest`. |
| **`2.assistant.json`** | Configuración del **asistente** en VAPI: voz (Elliot / 11labs), modelo (Mistral), transcripción (Deepgram, es-419), primer mensaje, reglas de sistema y enlace a la herramienta por `toolIds`. |
| **`3.prompt.txt`** | Prompt en texto plano: rol, uso de **obtener_servicios**, notas (español Argentina, evitar “dame un momento” en exceso). Sirve como base o complemento del system message del asistente. |

---

## Cómo usarlos

1. **En VAPI** (dashboard o API):  
   - Importar primero **`1.airtable_tool.json`** como herramienta.  
   - Ajustar `url` (reemplazar `$DATABASE_ID`, `$TABLE_ID`) y el `Authorization` con tu token de Airtable.

2. **Asistente**  
   - Importar **`2.assistant.json`** como assistant.  
   - Si la herramienta se crea de nuevo, actualizar `model.toolIds` en el assistant con el `id` real de la herramienta importada.

3. **Prompt**  
   - Usar **`3.prompt.txt`** como referencia o pegarlo/adaptarlo en el `content` del mensaje de sistema del assistant (en `2.assistant.json` o en el editor de VAPI).
