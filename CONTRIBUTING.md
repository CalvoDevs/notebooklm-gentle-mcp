# Contribuir a notebooklm-gentle-mcp

## Antes de empezar

Abrí un issue antes de un cambio grande para acordar el enfoque. Mantené los [límites del servidor](SECURITY.md): inicio de sesión manual, sandbox activo, perfil dedicado y ningún reintento automático de escrituras. Si encontraste un problema de seguridad, reportalo por privado.

## Prepará el entorno

Usá Node 22 o 24 para las pruebas, las dos versiones de la matriz de CI.

```sh
git clone https://github.com/CalvoDevs/notebooklm-gentle-mcp.git
cd notebooklm-gentle-mcp
npm ci
```

| Qué querés comprobar | Comando |
| --- | --- |
| Tipos de TypeScript | `npm run check` |
| Compilación y pruebas | `npm test` |

Para `npm run check` necesitás Bun 1.5 o posterior. Para instalar y ejecutar el servidor, alcanza con Node.

Las pruebas no necesitan Chrome ni una cuenta de Google. Si corregís un comportamiento, agregá primero una prueba que reproduzca el fallo. Si cambiás argumentos o resultados, actualizá también la [guía de uso](docs/usage.md).

## Capturas y pruebas con NotebookLM

Usá un cuaderno nuevo y texto de prueba. Si adjuntás una captura, difuminá el avatar y quitá cualquier otro dato de cuenta, cuaderno privado o ruta personal que aparezca. Indicá qué sistema, versión de Chrome e idioma de la interfaz usaste.

## Commits y PR

Usá [Conventional Commits](https://www.conventionalcommits.org/) (`fix:`, `docs:`, etc.). Abrí un PR por tema y completá la plantilla con lo que probaste y lo que quedó sin probar.

## Licencia

Al contribuir, aceptás que tu aporte se publique bajo la [licencia MIT](LICENSE).
