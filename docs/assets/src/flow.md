# Diagrama del flujo

La [fuente Archify](flow.workflow.json) describe cómo `src/stdio.ts` recibe
el pedido y cómo `src/browser.ts` y `src/notebook-flow.ts` abren Chrome
y operan en el cuaderno recién creado. El inicio de sesión es manual si el
perfil todavía no está autenticado. Se omiten los estados de error; están en
la [guía de uso](../../usage.md#estados-de-status).

Para regenerar el [SVG oscuro](../flow.svg) y el [claro](../flow-light.svg),
se usó Post-GitHub con Archify (`d6b0f71`) y el estilo de Creative-stack.
Desde la raíz del repositorio, indicá las rutas locales a Post-GitHub y
Archify en `post_github` y `archify`.

```sh
free -m
# Seguí si hay al menos 2500 MB disponibles.
scratch=$(mktemp -d -p /var/tmp)
export TMPDIR="$scratch"
python3 -B "$post_github/scripts/diagram.py" docs/assets/src/flow.workflow.json \
  "$scratch/flow-raw" --archify-dir "$archify"
python3 -B docs/assets/src/estilo-flujo.py "$scratch/flow-raw" "$scratch/flow" \
  --description 'Gentle Shell llama al MCP por stdio. El servidor abre Chrome visible con sandbox y perfil dedicado. El inicio de sesión es manual. Una vez en el panel de NotebookLM, el servidor crea un cuaderno, puede agregarle una fuente de texto autorizada y permite preguntar en ese mismo cuaderno.' \
  --footer 'Fuente de texto opcional al crear.'
cp "$scratch/flow-dark.svg" docs/assets/flow.svg
cp "$scratch/flow-light.svg" docs/assets/flow-light.svg
```
