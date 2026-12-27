<!-- markdownlint-configure-file {"MD013": false, "MD041": false, "MD033": {"allowed_elements": ["a", "b", "br", "div", "h1", "h2", "img", "p", "picture", "source", "sub"]}} -->
<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/arte/portada.webp">
    <img src="docs/assets/arte/portada.gif" width="100%" alt="Un mango punk con anteojos abre un cuaderno junto a un enchufe con destellos. A la izquierda, el título NotebookLM Gentle MCP y el logo circular de CalvoDev sobre papel rasgado.">
  </picture>
  <br>
  <sub>Collage generado con IA en Google Flow, rotulado y animado con el logo de CalvoDev. <a href="docs/assets/arte/portada.webp">Ver la portada fija</a>.</sub>
  <a name="notebooklm-gentle-mcp"></a>
  <h1 align="center">notebooklm-gentle-mcp</h1>
  <b>Creá un cuaderno de NotebookLM y preguntale desde Pi o Gentle Shell.</b>
  <br>
  Chrome visible con perfil dedicado. El inicio de sesión lo hacés vos.
  <br><br>
  <a href="CHANGELOG.md"><img alt="Versión 0.1.0" src="https://img.shields.io/badge/Versi%C3%B3n-0.1.0-2563eb?style=for-the-badge&amp;labelColor=050b1a"></a>
  <a href="#licencia"><img alt="Licencia MIT" src="https://img.shields.io/badge/Licencia-MIT-22d3ee?style=for-the-badge&amp;labelColor=050b1a"></a>
  <br>
  <a href="docs/install.md"><img alt="Node.js 20 o más reciente" src="https://img.shields.io/badge/Node.js-20%2B-3b82f6?style=for-the-badge&amp;labelColor=050b1a&amp;logo=nodedotjs&amp;logoColor=white"></a>
  <a href="#sobre-las-capturas"><img alt="Probado en Linux" src="https://img.shields.io/badge/Probado-Linux-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=linux&amp;logoColor=white"></a>
  <a href="SECURITY.md"><img alt="Chrome con sandbox" src="https://img.shields.io/badge/Chrome-Sandbox-22d3ee?style=for-the-badge&amp;labelColor=050b1a&amp;logo=googlechrome&amp;logoColor=white"></a>
  <br>
  <a href="https://github.com/CalvoDevs/notebooklm-gentle-mcp"><img alt="Estrellas en GitHub" src="https://img.shields.io/github/stars/CalvoDevs/notebooklm-gentle-mcp?style=for-the-badge&amp;labelColor=050b1a&amp;color=2563eb"></a>
  <a href="https://github.com/CalvoDevs/notebooklm-gentle-mcp/actions/workflows/ci.yml"><img alt="Estado de CI" src="https://img.shields.io/github/actions/workflow/status/CalvoDevs/notebooklm-gentle-mcp/ci.yml?branch=main&amp;style=for-the-badge&amp;labelColor=050b1a&amp;color=3b82f6"></a>
  <a href="https://github.com/CalvoDevs/notebooklm-gentle-mcp/commits/main"><img alt="Último commit" src="https://img.shields.io/github/last-commit/CalvoDevs/notebooklm-gentle-mcp?style=for-the-badge&amp;labelColor=050b1a&amp;color=22d3ee"></a>
  <br>
  <a href="https://discord.gg/gbRjqCsv7"><img alt="Discord de CalvoDev" src="https://img.shields.io/badge/Discord-CalvoDev-2563eb?style=for-the-badge&amp;labelColor=050b1a&amp;logo=discord&amp;logoColor=white"></a>
  <a href="https://www.youtube.com/@Calvo-Dev"><img alt="Canal de YouTube: @Calvo-Dev" src="https://img.shields.io/badge/YouTube-%40Calvo--Dev-3b82f6?style=for-the-badge&amp;labelColor=050b1a&amp;logo=youtube&amp;logoColor=white"></a>
  <a href="https://wiki.rdktech.us/"><img alt="Wiki pública de CalvoDev" src="https://img.shields.io/badge/Wiki-CalvoDev-22d3ee?style=for-the-badge&amp;labelColor=050b1a&amp;logo=readthedocs&amp;logoColor=white"></a>
  <br><br>
  <a href="docs/install.md"><b>Instalá</b></a> · <a href="docs/usage.md">Uso</a> ·
  <a href="docs/troubleshooting.md">Solución de problemas</a> ·
  <a href="SECURITY.md">Seguridad</a> · <a href="CONTRIBUTING.md">Contribuí</a>
</div>

---

> [!IMPORTANT]
> **Qué se probó**
>
> - Solo en Linux Pop!_OS con COSMIC, Google Chrome Flatpak 156 y Node 24. La interfaz de NotebookLM se probó en español (`es-DO`) y en inglés.
> - El 23 de noviembre de 2026, con la cuenta del autor: una ejecución directa del MCP devolvió «El color de prueba es el azul.» y una sesión nueva de Gentle Shell devolvió «La fruta de prueba es el mango.».
> - No se probó en Windows, macOS, otros navegadores, otros idiomas ni con cuentas de Google Workspace. Si Google cambia la interfaz, pueden dejar de funcionar los selectores.

<p align="center">
  <a href="#camino-rápido">Camino rápido</a> · <a href="#qué-es-y-cómo-funciona">Qué es y cómo funciona</a> ·
  <a href="#las-tres-herramientas">Las tres herramientas</a> · <a href="#seguridad-y-límites">Seguridad y límites</a> ·
  <a href="#guías">Guías</a> · <a href="#estructura-del-repositorio">Estructura del repositorio</a> ·
  <a href="#sobre-las-capturas">Sobre las capturas</a> · <a href="#créditos">Créditos</a> ·
  <a href="#licencia">Licencia</a> · <a href="#comunidad">Comunidad</a>
</p>

<a name="camino-rápido"></a>
<h2 align="center">Camino rápido</h2>

<p align="center">
  <img src="docs/assets/arte/camino-rapido.webp" width="540" alt="Una chinchilla en un saltarín cruza tres piedras de colores hacia un cuaderno abierto.">
  <br><sub>Ilustración generada con IA en Google Flow para el camino rápido.</sub>
</p>

Necesitás Git, npm, Node 20 o más reciente, Chrome con sandbox y Pi o Gentle Shell. Para crear el cuaderno también necesitás una cuenta de Google con acceso a NotebookLM.

### Instalación manual

```sh
git clone https://github.com/CalvoDevs/notebooklm-gentle-mcp.git
cd notebooklm-gentle-mcp
npm ci
npm run build
```

Agregá `notebooklm-gentle` a `~/.gentle-shell/agent/mcp.json` con el [ejemplo de configuración](docs/install.md#configurá-gentle-shell) y ejecutá `/reload`.

Si usás Chrome Flatpak, ubicá el perfil dedicado bajo `~/.var/app/com.google.Chrome/data/`, por ejemplo `gentle-notebooklm`. Chrome Flatpak no puede escribirlo bajo `~/.local/share/`.

### Probá la conexión

Pedí `notebooklm_readiness`. Si stdio está listo, devuelve `Stdio is ready. No browser was started and NotebookLM account access was not checked.` No abre Chrome.

La primera llamada válida a `notebooklm_create` abre Chrome. Si pide que inicies sesión antes de intentar crear el cuaderno, hacelo en esa ventana. Cuando veas el panel de cuadernos y el resultado anterior indique `creation: "not_attempted"`, volvé a pedir la creación en la misma sesión. Si devuelve `unknown`, revisá Chrome antes de actuar. Con el `notebookId` de una creación confirmada, probá [una pregunta en ese mismo cuaderno](docs/usage.md).

### Instalación asistida

```text
Usá docs/install.md del repositorio https://github.com/CalvoDevs/notebooklm-gentle-mcp.
Para la versión 0.1.0, usá la revisión cd10526 del repo.
Preguntame dónde hacer el clon y qué rutas usar para Chrome y el perfil dedicado.
Con mi permiso, cloná el repo, ejecutá npm ci y npm run build en el clon, y
agregá solo notebooklm-gentle a ~/.gentle-shell/agent/mcp.json, sin reemplazar
los otros servidores. Pedime que ejecute /reload y comprobá notebooklm_readiness.
La prueba debe confirmar stdio sin abrir Chrome. No inicies sesión, no crees
cuadernos ni envíes datos a Google para comprobar la instalación.
```

<a name="qué-es-y-cómo-funciona"></a>
<h2 align="center">Qué es y cómo funciona</h2>

<p align="center">
  <img src="docs/assets/arte/que-es.webp" width="540" alt="Una paloma con sombrero y maletín camina por un cable entre una terminal y un cuaderno iluminado.">
  <br><sub>Collage de papel generado con IA en Google Flow para ilustrar la conexión.</sub>
</p>

Es un servidor MCP por stdio. Abre Chrome visible con Playwright Core 1.65.1, sandbox activo y un perfil separado del que usás todos los días. El proyecto es independiente: no es oficial ni está afiliado a Google.

Gentle Shell llama al servidor por stdio. Si NotebookLM pide iniciar sesión, lo hacés vos en Chrome. El servidor crea un cuaderno desde el panel, puede agregarle una fuente de texto si autorizaste el envío y te permite preguntar en ese mismo cuaderno mientras siga abierto en ese proceso.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/flow.svg">
    <img src="docs/assets/flow-light.svg" width="412" alt="Gentle Shell llama al MCP por stdio; Chrome usa un perfil dedicado y una sesión manual. El MCP crea el cuaderno y pregunta ahí. La fuente de texto al crear es opcional.">
  </picture>
  <br><sub>Flujo de creación y pregunta. <a href="docs/assets/src/flow.md">Fuente y exportación con Archify</a>.</sub>
</p>

<a name="las-tres-herramientas"></a>
<h2 align="center">Las tres herramientas</h2>

<p align="center">
  <img src="docs/assets/arte/tres-herramientas.webp" width="540" alt="Un lémur hace malabares con un cuaderno, una hoja con clip y un anzuelo con forma de signo de pregunta.">
  <br><sub>Serigrafía generada con IA en Google Flow para presentar las tres herramientas.</sub>
</p>

- `notebooklm_readiness` acepta `{}` o ningún argumento. Confirma que el MCP responde por stdio. No abre Chrome ni comprueba la cuenta de Google.
- `notebooklm_create` acepta `{}` o `{"sourceText":"…"}`. Crea un cuaderno nuevo. Si autorizaste el envío de texto a Google, lo agrega como «Texto copiado» (hasta 20.000 unidades UTF-16).
- `notebooklm_ask` recibe `notebookId` y `question` (hasta 4.000 unidades UTF-16). Pregunta en el último cuaderno creado por ese mismo proceso, mientras siga abierto ahí. Devuelve la respuesta en texto plano.

<a name="seguridad-y-límites"></a>
<h2 align="center">Seguridad y límites</h2>

<p align="center">
  <img src="docs/assets/arte/seguridad.webp" width="540" alt="Un puercoespín vigila la entrada mientras una persona de papel abre la puerta con su propia llave.">
  <br><sub>Grabado generado con IA en Google Flow para ilustrar el inicio de sesión manual.</sub>
</p>

El servidor comprueba la URL exacta antes de actuar. Cada paso hace como máximo un clic y, si necesita cargar texto, lo escribe una sola vez. Si un clic pudo haber surtido efecto pero no se confirmó, el campo de esa acción queda en `unknown`. No hay reintentos automáticos: revisá la ventana antes de pedir otro cambio.

El inicio de sesión es manual. El servidor no usa stealth ni Patchright, no copia perfiles y no sigue citas. La [política de seguridad](SECURITY.md) detalla las URL admitidas y qué datos se envían a Google.

<a name="guías"></a>
<h2 align="center">Guías</h2>

<p align="center">
  <img src="docs/assets/arte/guias.webp" width="540" alt="Una tortuga con un farol en el caparazón guía barquitos de papel por una línea punteada en una carta náutica.">
  <br><sub>Ilustración de estilo risográfico generada con IA en Google Flow para las guías.</sub>
</p>

| Quiero… | Leé |
| --- | --- |
| Instalar y configurar el servidor | [Instalación](docs/install.md) |
| Ver los argumentos, resultados y estados | [Uso](docs/usage.md) |
| Resolver un problema de Chrome, login o tiempo de espera | [Solución de problemas](docs/troubleshooting.md) |
| Reportar una vulnerabilidad en privado | [Seguridad](SECURITY.md) |
| Preparar un cambio y correr las pruebas | [Contribuir](CONTRIBUTING.md) |

<a name="estructura-del-repositorio"></a>
<h2 align="center">Estructura del repositorio</h2>

```text
notebooklm-gentle-mcp/
├── src/                 servidor stdio, perfil de Chrome y flujo de NotebookLM
├── test/                pruebas de stdio, navegador y flujo
├── docs/
│   ├── assets/          portada, ilustraciones, diagrama y capturas
│   └── brand/           logo e imagen de bienvenida de CalvoDev
├── .github/             CI y plantillas de issues y PR
├── package.json         scripts y dependencias
└── LICENSE              licencia MIT y avisos de copyright
```

<a name="sobre-las-capturas"></a>
<h2 align="center">Sobre las capturas</h2>

Las dos capturas se tomaron en la cuenta del autor con cuadernos de prueba. Los recortes muestran el chat; abrilos para ver la interfaz completa con el avatar difuminado.

<p align="center">
  <a href="docs/assets/notebook-mango.png"><img src="docs/assets/notebook-mango-respuesta.png" width="680" alt="NotebookLM responde: La fruta de prueba es el mango."></a>
  <br><sub>Cuaderno creado desde una sesión normal de Gentle Shell.</sub>
</p>

<p align="center">
  <a href="docs/assets/notebook-azul.png"><img src="docs/assets/notebook-azul-respuesta.png" width="680" alt="NotebookLM responde: El color de prueba es el azul."></a>
  <br><sub>Cuaderno creado en una ejecución directa del MCP.</sub>
</p>

<p align="center">
  <a href="docs/assets/terminal-gentle-shell.svg"><img src="docs/assets/terminal-gentle-shell.svg" width="680" alt="En la terminal de Gentle Shell, la creación, la fuente y el envío quedaron confirmados; NotebookLM respondió que la fruta era el mango."></a>
  <br><sub>Salida de la sesión del mango, con los saltos de línea ajustados. <a href="docs/assets/src/capturas.md">Registro de las capturas</a>.</sub>
</p>

<a name="créditos"></a>
<h2 align="center">Créditos</h2>

<p align="center">
  <img src="docs/assets/arte/creditos.webp" width="540" alt="Un mango, una pera, una pitaya y un limón tocan en una banda sobre un cuaderno abierto, rodeados de franjas onduladas.">
  <br><sub>Afiche generado con IA en Google Flow para los créditos.</sub>
</p>

### Código

- [notebooklm-mcp](https://github.com/PleasePrompto/notebooklm-mcp/tree/50b3e7f67f8535d9899c5e2b1b68f37d17b72aef), de Please Prompto! (MIT, versión 2.0.0, archivado): base del proyecto. Este repo reescribe la entrada Gentle y deja afuera el modo stealth, el manejo de credenciales y la copia del estado del navegador del original.

### Arte y documentación

- [Google Flow](https://labs.google/fx/tools/flow), de Google ([términos de Labs](https://labs.google/fx/faq)): generó el collage de portada y las ilustraciones de sección. El [registro de arte](docs/assets/src/arte/README.md) guarda los prompts y las salidas.
- [CalvoDev](https://github.com/CalvoDevs), marca y arte provistos por su titular, sin licencia separada indicada: aportó el logo y la ilustración de bienvenida.
- [Archify](https://github.com/tt-a1i/archify), de tt-a1i (Apache-2.0): trazó el flujo a partir del JSON del repositorio.
- [Creative-stack](https://github.com/CalvoDevs/Creative-stack/blob/e57abcf579cd5d9930ecf71eee421d848ecb2431/assets/estilo-flujo.py), de CalvoDev (MIT): aportó el estilo compacto de las dos variantes del flujo.
- [Shields.io](https://github.com/badges/shields), de su comunidad de colaboradores (Apache-2.0): sirve las insignias del encabezado. Las marcas conservan sus propios términos.

<a name="licencia"></a>
<h2 align="center">Licencia</h2>

[MIT](LICENSE). Copyright (c) 2026 RamonsDka y Copyright (c) 2025 Please Prompto!.

<a name="comunidad"></a>
<h2 align="center">Comunidad</h2>

Sumate a [Discord](https://discord.gg/gbRjqCsv7), mirá [YouTube](https://www.youtube.com/@Calvo-Dev), leé la [Wiki](https://wiki.rdktech.us/) o encontrá a [CalvoDev en GitHub](https://github.com/CalvoDevs).

<p align="center">
  <a href="https://discord.gg/gbRjqCsv7"><img src="docs/brand/calvodev-community.jpg" width="600" alt="Cartel de bienvenida del Discord de CalvoDev con un retrato celeste sobre un circuito."></a>
  <br>
  <sub>Ilustración de bienvenida provista por CalvoDev.</sub>
</p>
