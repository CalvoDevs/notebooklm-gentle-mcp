# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Este proyecto usa [versionado semántico](https://semver.org/lang/es/).

## [Sin publicar]

## [0.1.0] - 2026-11-23

### Añadido

- Servidor MCP por stdio con tres herramientas: comprobar stdio, crear un cuaderno con una fuente de texto opcional y preguntar en ese mismo cuaderno.
- Chrome visible con sandbox y perfil dedicado. El inicio de sesión en Google es manual.
- Guías de instalación, uso y solución de problemas, con capturas de las pruebas en NotebookLM.
- Pruebas sin navegador real y CI en Linux con Node 22 y 24.

### Limitaciones conocidas

- Prueba con NotebookLM solo en Pop!_OS con COSMIC, Chrome Flatpak 156 y Node 24, con la interfaz en español (`es-DO`) y en inglés.
- Si Google cambia los controles de la página, el flujo puede detenerse sin confirmar la acción. Consultá [Solución de problemas](docs/troubleshooting.md).

[Sin publicar]: https://github.com/RamonsDka/notebooklm-gentle-mcp/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/RamonsDka/notebooklm-gentle-mcp/releases/tag/v0.1.0
