# Registro de arte

Los siete originales fueron generados con IA en Google Flow. Los nombres de
archivo de la cola son los JPEG de origen; no se publica una segunda copia
sin comprimir. El logo y el cartel de bienvenida fueron provistos por CalvoDev,
no generados por Flow. No se les asignó una licencia separada.

## Exportación

Para las ilustraciones de sección, usá FFmpeg con el JPEG de la entrada y su
salida indicada más abajo, desde la raíz del repositorio. Para la base de la
portada, usá el mismo comando con `scale=1200:675:flags=lanczos` para conservar
el 16:9 exacto. Los WebP no llevan metadatos.

```sh
ffmpeg -nostdin -v error -y -threads 1 -filter_threads 1 -i "$jpeg" \
  -map_metadata -1 -vf scale=1200:-2:flags=lanczos -frames:v 1 \
  -c:v libwebp -quality 88 "$webp"
```

Para recomponer la portada desde la base incluida, usá Python 3 con Pycairo,
FFmpeg y Liberation Sans. Se rotuló el área crema, se compuso un recorte de
papel entintado en ciruela con trama rosa para el logo y se animaron los
rayos al lado del enchufe, lejos del logo y del título. El primer fotograma
es la base de la versión fija. El bucle no tiene audio.

```sh
free -m
# Seguí si hay al menos 2500 MB disponibles.
scratch=$(mktemp -d -p /var/tmp)
TMPDIR="$scratch" python3 -B docs/assets/src/arte/render.py
```

## Entradas de la cola

### Portada

- Trabajo de Google Flow: `10cd9b2d-7f04-46c6-8854-4279a3ae4582`.
- Original: `flow-10cd9b2d-7f04-46c6-8854-4279a3ae4582.jpg`.
- Salida: [base WebP](portada-base.webp), [portada GIF](../../arte/portada.gif) y [portada fija](../../arte/portada.webp).

> Pop art collage illustration, ultra wide 16:9. A giant punk mango with sunglasses and a studded collar opens its mouth like a notebook with blank pages, and a plug-in cable tail lights up on the right. Leave the left 45 percent of the frame as calm flat color for a title, with an empty quiet area in the lower left corner; all action stays on the right. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### camino-rapido

- Trabajo de Google Flow: `4e9f6870-94a4-4f1d-9e65-ff936fca54e1`.
- Original: `flow-4e9f6870-94a4-4f1d-9e65-ff936fca54e1.jpg`.
- Salida: [camino-rapido.webp](../../arte/camino-rapido.webp).

> Sticker comic illustration, wide 16:9. A chinchilla on a pogo stick bounces over three stepping stones toward a big open blank notebook. Bright flat background, motion arcs, thick white borders. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### que-es

- Trabajo de Google Flow: `8a84d7ba-a3fc-4282-b372-65c77a7dcfd5`.
- Original: `flow-8a84d7ba-a3fc-4282-b372-65c77a7dcfd5.jpg`.
- Salida: [que-es.webp](../../arte/que-es.webp).

> Paper cut-out illustration, wide 16:9. A diplomat pigeon walks along a telephone cable between a small terminal with a blank screen and a glowing notebook on a pedestal. Layered paper hills, side view. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### tres-herramientas

- Trabajo de Google Flow: `06d44f19-39c7-45b3-aaef-2e9d51aaf1c5`.
- Original: `flow-06d44f19-39c7-45b3-aaef-2e9d51aaf1c5.jpg`.
- Salida: [tres-herramientas.webp](../../arte/tres-herramientas.webp).

> Screenprint illustration, wide 16:9. A juggling lemur keeps exactly three objects in the air: a blank notebook, a paper clip with a sheet and a big question-shaped fishing hook. Circus spotlight, halftone rings. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### seguridad

- Trabajo de Google Flow: `c52aa380-f781-48e8-affc-5e6f56231b7d`.
- Original: `flow-c52aa380-f781-48e8-affc-5e6f56231b7d.jpg`.
- Salida: [seguridad.webp](../../arte/seguridad.webp).

> Woodcut illustration, wide 16:9. A porcupine doorman with a velvet rope guards a door while a person-shaped paper silhouette opens it with their own key. Dramatic light through the door gap. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### guias

- Trabajo de Google Flow: `a33754aa-e388-453b-ac85-728beeb07f69`.
- Original: `flow-a33754aa-e388-453b-ac85-728beeb07f69.jpg`.
- Salida: [guias.webp](../../arte/guias.webp).

> Risograph illustration, wide 16:9. A sea turtle with a lantern on its shell guides a line of tiny paper boats along a dotted route on a blank nautical chart. Top view, grain. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.

### creditos

- Trabajo de Google Flow: `4c5c7748-1a5e-4d3d-aa83-021174eb15dd`.
- Original: `flow-4c5c7748-1a5e-4d3d-aa83-021174eb15dd.jpg`.
- Salida: [creditos.webp](../../arte/creditos.webp).

> Psychedelic gig poster illustration, wide 16:9. Four fruit musicians, a mango, a pear, a dragon fruit and a lemon, play on a tiny stage made from an open blank notebook. Swirling stripes. Color palette of mango orange, bubblegum pink, dark aubergine, turquoise and cream. Not realistic. No text, no letters, no numbers, no logos, no watermark.
