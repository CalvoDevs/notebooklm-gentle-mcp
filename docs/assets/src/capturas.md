# Capturas de NotebookLM

El 23 de noviembre de 2026 se hicieron dos pruebas en Pop!_OS con COSMIC,
Chrome Flatpak 156 y Node 24, con la cuenta del autor y cuadernos nuevos con
datos de prueba. No se guardaron las versiones exactas del cliente ni los
comandos completos. Los archivos se incorporaron en la revisión `cd10526`.
Para repetir el flujo, seguí [Instalación](../../install.md) y [Uso](../../usage.md)
con otro cuaderno de prueba; no hay una sesión ni un perfil para reproducir.

| Original | Derivado para el README | Procedencia |
| --- | --- | --- |
| [notebook-azul.png](../notebook-azul.png), 2160 × 1350 | [notebook-azul-respuesta.png](../notebook-azul-respuesta.png), 930 × 274 | Ejecución directa del MCP. La pregunta sobre el color devolvió «El color de prueba es el azul». |
| [notebook-mango.png](../notebook-mango.png), 2160 × 1350 | [notebook-mango-respuesta.png](../notebook-mango-respuesta.png), 930 × 274 | Sesión normal de Gentle Shell. La pregunta sobre la fruta devolvió «La fruta de prueba es el mango». |
| [terminal-gentle-shell.svg](../terminal-gentle-shell.svg), 940 × 320 | Sin cambios | Salida de la sesión del mango, reproducida en SVG con los saltos de línea ajustados. |

Los PNG originales conservan el difuminado del avatar. Los recortes muestran
solo la pregunta y la respuesta; no son sesiones nuevas. No se modificaron
los píxeles del chat. La terminal se puede abrir a tamaño completo.

```sh
free -m
# Seguí si hay al menos 2500 MB disponibles.
scratch=$(mktemp -d -p /var/tmp)
export TMPDIR="$scratch"
for key in azul mango; do
  ffmpeg -nostdin -v error -y -threads 1 -filter_threads 1 \
    -i "docs/assets/notebook-$key.png" -map_metadata -1 -vf crop=930:274:600:120 \
    -frames:v 1 -update 1 "docs/assets/notebook-$key-respuesta.png"
done
```
