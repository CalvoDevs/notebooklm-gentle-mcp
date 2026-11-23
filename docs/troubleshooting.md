# Solución de problemas

## Chrome Flatpak no abre o no puede usar el perfil

Revisá que `GENTLE_NOTEBOOKLM_CHROMIUM` y `GENTLE_NOTEBOOKLM_PROFILE` sean rutas absolutas. En Chrome Flatpak, poné el perfil dedicado bajo `~/.var/app/com.google.Chrome/data/`, por ejemplo `gentle-notebooklm`. No lo pongas bajo `~/.local/share/`: Flatpak Chrome no puede escribirlo ahí. El directorio padre debe existir; el servidor crea el directorio final.

Tras cerrar el servidor puede quedar un `SingletonLock` en el subdirectorio `browser` del perfil dedicado. Antes de tocarlo, comprobá que no queda ninguna instancia de Chrome usando ese perfil. Si verificaste que el bloqueo está huérfano, retiralo solo de ese perfil. No reutilices el perfil de tu Chrome habitual ni desactives el sandbox para resolver un `launch_failed`.

## Aparece la portada pública o el inicio de sesión

`https://notebook.google.com/trynow` (con o sin barra final) y las páginas de `accounts.google.com` indican que hace falta tu intervención. El servidor devuelve `user_action_required` y se detiene. Si pasó antes del clic en «Nuevo cuaderno», `creation` queda en `not_attempted`; si llegaste ahí tras el clic y no se confirmó el cuaderno, queda en `unknown`.

Mantené abierta la sesión de Gentle Shell e iniciá sesión manualmente en el Chrome dedicado. Comprobá que se vea la lista de cuadernos y el control para crear uno: `/?pli=1` es una URL admitida, pero la dirección sola no confirma que estés en el panel. Si hubo `unknown`, revisá primero si ya se creó el cuaderno.

## Falta un botón o cambió el idioma

El flujo se probó con la interfaz de NotebookLM en español (`es-DO`) y en inglés. Si usás otro idioma, probá con uno de esos dos. Si sigue fallando, compará lo que ves con el paso que informa [el resultado de la herramienta](usage.md). Si Google cambió los controles de la página, el servidor puede devolver `ui_unavailable` o dejar una acción sin confirmar; no prueba selectores alternativos para forzarla.

## Se agotó el tiempo

En el [ejemplo de configuración](install.md#configurá-gentle-shell), el cliente espera hasta 150 segundos por llamada. `create` tiene hasta 90 segundos después de abrir el panel de NotebookLM; el arranque de Chrome y la navegación inicial pueden tardar hasta 15 segundos cada uno. `ask` tiene hasta 45 segundos para su flujo.

Leé `creation`, `source` o `submission` antes de hacer otro pedido. Un `timeout` del cliente no prueba que no se hizo el clic. Si la pregunta se confirmó pero no hay respuesta final, mirá el chat: repetirla en ese cuaderno no destraba `pending_turn`.
