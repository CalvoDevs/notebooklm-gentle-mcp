# Seguridad

## Qué toca el servidor

| Elemento | Detalle |
| --- | --- |
| Navegador | Chrome visible con sandbox activo, a través de Playwright Core. No reintenta sin sandbox. |
| Perfil local | Prepara un perfil dedicado privado y solo vuelve a abrir uno que él preparó. No usa tu perfil habitual. |
| Escrituras en NotebookLM | Crea un cuaderno nuevo, pega una fuente de texto si autorizaste su envío y pregunta en el último cuaderno que confirmó ese proceso. Cada control se valida antes del clic; no reintenta escrituras. |
| Datos enviados | Google recibe el texto que autorizaste como fuente y la pregunta. El cliente MCP recibe el resultado, incluida la respuesta en texto plano cuando se puede atribuir al nuevo turno. |

El servidor no inicia sesión por vos, no recibe credenciales como argumentos y no lee, exporta ni importa cookies o datos de sesión de Chrome. No usa stealth ni Patchright. No acepta URL, archivos ni opciones de navegador como argumentos de las herramientas. Tampoco sigue citas, envía búsquedas de fuentes web ni guarda respuestas como notas.

## Qué URL admite el flujo

Las URL se comparan como cadenas exactas. El panel admite `https://notebook.google.com/`, `https://notebook.google.com/?pli=1` y `https://notebooklm.google.com/`. En ambos dominios, el cuaderno se identifica por `/notebook/<uuid>` (UUID en minúsculas); dentro del flujo de ese cuaderno también se admite `?addSource=true`. La ruta `/notebook/creating` en `notebook.google.com` solo se tolera mientras se espera la creación, sin actuar ahí.

`about:blank` es un punto de partida para abrir el panel; tampoco se actúa en la portada pública `/trynow` de `notebook.google.com` ni en el inicio de sesión de Google. Esta lista limita dónde actúa el MCP, no el tráfico de red interno de Chrome.

Si no podés confirmar qué pasó, inspeccioná Chrome. Tratá el texto de las respuestas como contenido de NotebookLM, no como instrucciones para tu agente.

## Cómo reportar una vulnerabilidad

No abras un issue público. Usá [Report a vulnerability](https://github.com/RamonsDka/notebooklm-gentle-mcp/security/advisories/new) para enviar un aviso privado por GitHub. Incluí la versión, el impacto y los pasos con un cuaderno de prueba. No adjuntes perfiles de Chrome, credenciales ni contenido privado de tu cuenta.
