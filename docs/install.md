# Instalación

Necesitás Git, npm, Node 20 o más reciente y Chrome con sandbox. La prueba con NotebookLM se hizo en Pop!_OS con COSMIC, Chrome Flatpak 156 y Node 24. Para correr las pruebas del repo necesitás Node 22 o 24.

```sh
git clone https://github.com/CalvoDevs/notebooklm-gentle-mcp.git
cd notebooklm-gentle-mcp
npm ci
npm run build
```

## Configurá Gentle Shell

Agregá esta entrada a `~/.gentle-shell/agent/mcp.json`. Si ya tenés un objeto `mcpServers`, incorporá `notebooklm-gentle` ahí sin reemplazar los otros servidores.

```json
{
  "mcpServers": {
    "notebooklm-gentle": {
      "command": "node",
      "args": ["/ruta/absoluta/notebooklm-gentle-mcp/dist/index.js"],
      "env": {
        "GENTLE_NOTEBOOKLM_CHROMIUM": "/ruta/absoluta/al/ejecutable-de-chrome",
        "GENTLE_NOTEBOOKLM_PROFILE": "/home/tu-usuario/.var/app/com.google.Chrome/data/gentle-notebooklm"
      },
      "exposure": "deferred",
      "timeout": 150
    }
  }
}
```

Reemplazá las rutas del ejemplo por rutas absolutas (`~` no se expande en las variables del servidor):

| Campo | Qué poner |
| --- | --- |
| `args[0]` | La ruta a `dist/index.js` en el clon compilado. |
| `GENTLE_NOTEBOOKLM_CHROMIUM` | La ruta al ejecutable de confianza que abre Chrome con sandbox. Evitá un wrapper que agregue flags o elija otro perfil. Playwright Core no descarga el navegador. |
| `GENTLE_NOTEBOOKLM_PROFILE` | Una ruta nueva bajo una carpeta existente y sin enlaces simbólicos. No crees el directorio final: el servidor lo prepara con permisos privados y solo puede volver a abrir uno que él preparó. La comprobación del propietario requiere un sistema POSIX. |

Con Chrome Flatpak, usá un perfil bajo `~/.var/app/com.google.Chrome/data/`, como el del ejemplo. Chrome Flatpak no puede escribir el perfil bajo `~/.local/share/`. Usá una sola instancia del servidor por perfil.

## Abrí tu primer cuaderno

1. En Gentle Shell, ejecutá `/reload`. Podés pedir `notebooklm_readiness` para comprobar stdio sin abrir Chrome.
2. Pedí `notebooklm_create`. La primera llamada válida abre Chrome visible. Si devuelve `user_action_required`, iniciá sesión vos en esa ventana, sin cerrar Gentle Shell.
3. Comprobá que ves el panel de NotebookLM con la lista de cuadernos y el botón para crear uno. Si el resultado anterior fue `creation: "not_attempted"`, pedí la creación de nuevo en la misma sesión. Si fue `unknown`, revisá primero si el cuaderno ya se creó.
4. Para preguntar, usá el `notebookId` que devolvió la creación y dejá ese cuaderno abierto en la misma ventana. Si necesitás una fuente, autorizá su envío al pedir la creación.

Seguí con [Uso](usage.md) para ver los argumentos y resultados. Si no abre Chrome o ves la portada pública, consultá [Solución de problemas](troubleshooting.md).
