# Usar con asistentes de IA

Los asistentes de IA como ChatGPT, Claude, Codex, Cursor y GitHub Copilot pueden escribir scripts de Cove por ti en cuanto conozcan el SDK de Cove. Cove publica lo que necesitan: un skill, una breve nota para tu proyecto y toda la documentación en un solo archivo.

## La forma más rápida: un enlace

En un asistente de chat, empieza tu petición con el enlace a toda la documentación:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Si el asistente no puede abrir enlaces, descarga el archivo y adjúntalo al chat.

## En Cove: un comando

Abre tu proyecto en Cove y ejecuta **Cove SDK: Add Instructions for AI to This Project** desde el menú Ayuda o desde la paleta de comandos (la lista con buscador de todos los comandos de Cove; ⇧⌘P en un teclado). Añade una sección del SDK de Cove al archivo `AGENTS.md` del proyecto y el skill `cove-sdk` a `.agents/skills/` y `.claude/skills/` (como copias, no como enlaces).

Los archivos viajan con el proyecto a través de iCloud Drive o Git, así que la herramienta de IA en tu ordenador los encuentra y los scripts que escribe se ejecutan en Cove.

Cove AI, el chat propio de Cove con tu clave de API, ya conoce el SDK y puede consultar los parámetros exactos de cada método y ejemplos bajo demanda. No hay nada que configurar.

Cove también incluye en la barra lateral una versión del agente de código abierto **Cline** con tu propia clave de API. Ejecuta el comando anterior en tu proyecto para que Cline también lea `AGENTS.md` y el skill `cove-sdk`.

## A mano: el skill

Un skill es una carpeta de instrucciones que una herramienta de IA lee cuando una tarea lo necesita. El skill del SDK de Cove tiene una guía breve (`SKILL.md`), una lista de todos los métodos (`INDEX.md`) y la referencia completa (`references/`).

1. Descarga [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) y descomprímelo. Obtendrás una carpeta llamada `cove-sdk`.
2. Coloca esa carpeta donde tu herramienta busque los skills. Claude Code: `.claude/skills/cove-sdk` en tu proyecto, o `~/.claude/skills/cove-sdk` para todos los proyectos. Codex: `.agents/skills/cove-sdk` en tu proyecto, o `~/.agents/skills/cove-sdk`.
3. Pide lo que quieras, por ejemplo, "un script de Cove que lea el texto de una foto". La herramienta abre el skill por sí sola cuando la tarea trata sobre Cove.

Cursor, GitHub Copilot y otras herramientas que no leen skills usan la nota de abajo.

## Cualquier herramienta: la nota AGENTS.md

Muchas herramientas de IA leen un archivo llamado `AGENTS.md` en la raíz de tu proyecto. Copia en él [la nota del SDK de Cove](https://coveide.app/docs/skill/AGENTS.md). Es breve: incluye las reglas para Python, Node y el terminal, los errores, los permisos, los archivos y dónde encontrar cada método.

El mismo texto funciona en `CLAUDE.md` (Claude Code) y `.github/copilot-instructions.md` (GitHub Copilot).

## Consejos para obtener buenos resultados

- Indica dónde se ejecuta el script: "un script para Cove en iPhone", en Python, Node o el terminal.
- Pídele que gestione la cancelación (`None` en Python, `null` en Node) y los errores que puedes corregir, como `permission-denied`.
- Ejecuta el nuevo script una vez en Cove con la app abierta, para que iOS pueda pedir permisos.
- Si un nombre no existe, el script se detiene con un error. Pídele al asistente que compruebe el nombre en `INDEX.md`.

## Todos los archivos

| Archivo | Qué es |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Una lista de las páginas web y la documentación de Cove, para herramientas de IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Una lista solo con las páginas de documentación. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toda la documentación en un solo archivo Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | El skill, como carpeta para descomprimir. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | La guía del skill, con [INDEX.md](https://coveide.app/docs/skill/INDEX.md) y `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | La nota para el `AGENTS.md` de un proyecto. |

Cada página de esta documentación también está disponible en Markdown plano, en su dirección sustituyendo la última barra por `.md`, como [docs/getting-started.md](https://coveide.app/docs/getting-started.md). La página de inicio es [docs/index.md](https://coveide.app/docs/index.md).
