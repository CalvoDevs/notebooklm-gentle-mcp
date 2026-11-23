# Uso

Pedile a Pi / Gentle Shell que use `notebooklm-gentle`. Si vas a pasarle texto como fuente, autorizá expresamente su envío a Google NotebookLM. El servidor publica solo estas tres herramientas.

| Herramienta | Argumentos | Resultado si funciona |
| --- | --- | --- |
| `notebooklm_readiness` | `{}` o sin argumentos. | Texto: `Stdio is ready. No browser was started and NotebookLM account access was not checked.` |
| `notebooklm_create` | `{}`, sin argumentos o `{"sourceText":"La fruta de prueba es mango."}`. `sourceText` no puede estar en blanco y admite hasta 20.000 unidades UTF-16. | `status: "ok"`, `notebookId` y `source: "confirmed"` si se confirmó la fuente pegada como «Texto copiado» (`Copied text` en inglés), o `source: "not_requested"` si no pediste una fuente. |
| `notebooklm_ask` | `{"notebookId":"…","question":"Según la fuente, ¿cuál es la fruta de prueba?"}`. Usá el ID devuelto por `create` (UUID en minúsculas). La pregunta no puede estar en blanco y admite hasta 4.000 unidades UTF-16. | `status: "ok"`, `notebookId`, `submission: "confirmed"`, `answer` y `truncated`. |

No hay argumentos extra. Las llamadas MCP mal formadas se rechazan con `InvalidParams`. `create` y `ask` devuelven sus resultados como JSON dentro de un bloque de texto MCP. La respuesta se reduce a texto plano: quita botones, iconos y paneles de citas, normaliza espacios y no supera 12.000 unidades UTF-16. Si se recortó, `truncated` es `true`.

`ask` solo admite el último cuaderno confirmado por ese proceso y comprueba que el navegador esté en ese mismo cuaderno. El servidor no navega al ID que le pases. Si reiniciás el proceso con `/reload`, el ID anterior deja de servir.

## Estados de `status`

| Estado | Qué significa |
| --- | --- |
| `ok` | La creación o la respuesta quedó confirmada. |
| `timeout` | Se agotó el tiempo del flujo. Revisá el campo de la acción para saber qué se alcanzó a confirmar. |
| `ui_unavailable` | El control esperado falta, está bloqueado o no se pudo identificar sin ambigüedad. |
| `user_action_required` | El navegador está en el inicio de sesión de Google o en la portada pública de NotebookLM. |
| `untrusted_target` | La página no coincide con la URL esperada para ese paso. |
| `not_created_here` | El ID no corresponde al último cuaderno habilitado para preguntas en este proceso. |
| `pending_turn` | Quedó pendiente un envío anterior en ese cuaderno. El servidor no envía otra pregunta ahí. |
| `refused` | NotebookLM devolvió una negativa que el servidor reconoció. Incluye `notebookId` y `submission: "confirmed"`; no trae `answer`. |
| `busy` | Ya hay una operación de navegador en curso. |
| `browser_not_configured` | Falta una de las dos rutas del navegador o no es absoluta. |
| `profile_unavailable` | No se pudo preparar o volver a abrir el perfil dedicado. |
| `launch_failed` | No se pudo arrancar Chrome con sandbox o usar el contexto inicial. |
| `navigation_failed` | Falló la navegación o se está cerrando el servidor o el navegador. |
| `invalid_input` | La validación interna del flujo rechazó la entrada. Por stdio, los argumentos inválidos se rechazan antes, con `InvalidParams`. |

## Qué se alcanzó a hacer

Antes de confirmar el cuaderno, un fallo de `create` informa `creation`. Si ya hay un ID pero la operación no terminó, informa `notebookId` y `source`. Un fallo de `ask` informa `submission` y, según dónde se detuvo, puede incluir `notebookId`.

| Valor en `creation`, `source` o `submission` | Qué significa |
| --- | --- |
| `not_attempted` | No se intentó el clic que crea, inserta o envía. El campo de texto pudo haber quedado cargado si el botón de envío o inserción no se habilitó. |
| `unknown` | El clic pudo haber surtido efecto, pero no se confirmó. Revisá Chrome antes de pedir otra acción. |
| `confirmed` | Se confirmó la fuente insertada o que apareció la pregunta enviada en el chat. Un envío confirmado aún puede devolver `timeout` si falta una respuesta final atribuible. |
| `not_requested` | No pediste agregar una fuente. |

Si el cuaderno nuevo queda cinco segundos en su URL base sin fuentes ni diálogos, el servidor abre su variante exacta `?addSource=true` una sola vez. Todavía necesita ver el selector de fuentes vacío para habilitar preguntas: un `notebookId` en una respuesta parcial no alcanza.

Si `ask` devuelve `timeout` con `submission: "confirmed"`, otro `ask` en ese cuaderno devuelve `pending_turn` sin enviar nada. El servidor nunca reintenta una escritura automáticamente. Para interpretar fallos de navegador o tiempos de espera, consultá [Solución de problemas](troubleshooting.md).
