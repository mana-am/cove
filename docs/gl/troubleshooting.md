# Cando algo vai mal

Busca abaixo a mensaxe que viches. Cada apartado explica que significa con palabras sinxelas e que facer ao respecto.

## Erros dunha ollada

Cando unha chamada non funciona, o teu script detense cun erro que ten un código curto. Python e Node amosan un `CoveError`, e o terminal imprime `cove: <code>: <message>`.

| Código | Que significa | Que facer |
| --- | --- | --- |
| `permission-denied` | Ti (ou a persoa que usa o script) dixeches que non a un permiso. | Actívao en Axustes › Apps › Cove. [Máis](#permission-denied) |
| `needs-foreground` | O método amosa algo na pantalla, pero Cove non está aberto. | Abre Cove e execútao alí. [Máis](#needs-foreground) |
| `capability-unavailable` | Este dispositivo ou versión de iOS non pode facelo. | Compróbao con `cove methods`. [Máis](#capability-unavailable) |
| `timeout` | Tardou demasiado, así que Cove detívoo. | Ténteo de novo ou dálle máis tempo. [Máis](#timeout) |
| `invalid-input` | Falta un valor que proporcionaches, está mal escrito ou é do tipo incorrecto. | Compárao coa páxina do método na referencia. [Máis](#invalid-input) |
| `busy` | Outra cousa está a usalo agora mesmo. | Agarda un momento e téntao de novo. |
| `cancelled` | O programa detivo a chamada: Ctrl+C, ou rematou antes. | En Node, usa `await` en cada chamada. |
| `unknown-method` | Este Cove non ten ese método. | Comproba a ortografía ou actualiza Cove. |
| `native-error` | iOS informou dun problema. | Le a mensaxe: di o que dixo iOS. |
| `needs-app` | O script execútase fóra de Cove. | Execútao en Cove. [Máis](#needs-app) |

Tocar Cancelar nun cadro de diálogo ou nun selector non é un erro. A chamada devolve `None` en Python e `null` en Node, así que compróbao.

<a id="permission-denied"></a>

## `permission-denied`: dixeches que non

iOS pregunta unha vez antes de que Cove poida usar cousas privadas: os teus calendarios, recordatorios, contactos, fotos, localización, cámara, micrófono, etc. Se tocaches Non permitir, todas as chamadas posteriores fallan con `permission-denied`, e iOS non volve preguntar.

Para solucionalo, abre a app Axustes, vai a **Apps › Cove** e activa o permiso. Despois volve executar o script.

> Só se pide un permiso mentres Cove está aberto na pantalla. Executa un script novo unha vez en Cove e responde ás preguntas antes de inicialo desde un widget ou un atallo.

<a id="terminal-approval"></a>

## O terminal pregunta «Permitir que os programas do terminal usen …?»

Calquera programa de Linux pode executarse no terminal de Cove, incluídos os programas que instalaches. Así que a primeira vez que un programa do terminal le un tipo de datos privados con `cove call`, como o teu calendario, Cove pregúntacho unha vez. A túa resposta gárdase para ese tipo de datos.

- Os scripts de Python e Node en Cove (`python3`, `node`, o botón Executar) non preguntan. Só o fan outros programas do terminal.
- Consulta as túas respostas: `cove call app.terminalAccess.list`.
- Cambia de opinión: `cove call app.terminalAccess.reset` esquece todas as respostas, polo que che volverá preguntar a próxima vez. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` esquece só unha.

Se dixeches que non, a chamada falla con `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove non está na pantalla

Algúns métodos amosan algo: alertas, listas, selectores, a cámara, a folla para compartir. Outros necesitan que Cove estea na pantalla por outros motivos, como a túa localización actual ou ler o portapapeis. Só funcionan mentres Cove está aberto.

Os scripts iniciados desde o botón dun widget, un script de actualización dun widget ou unha acción de Atallos que non abre Cove execútanse sen xanela. Aí estes métodos fallan con `needs-foreground`.

- Executa o script en Cove no seu lugar, con ▶ ou no terminal.
- En Atallos, usa **Executar comando en Cove**: abre Cove primeiro.
- Ou comproba primeiro e fai algo máis discreto, como unha notificación. `app.capabilities.get` indícache que funciona agora mesmo. Consulta [Primeiro plano e segundo plano](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: este dispositivo non pode facelo

O método existe, pero este dispositivo ou esta versión de iOS non pode facelo. Motivos habituais:

- O dispositivo carece do hardware: un iPad non pode ler etiquetas NFC nin reproducir patróns hápticos, e o simulador non ten cámara.
- iOS é demasiado antigo: a IA no dispositivo (`ai.local`), a tradución (`ai.translate`) e as alarmas (`pim.alarm`) necesitan iOS 26 ou posterior.
- Un axuste está desactivado: a IA no dispositivo necesita ter activado Apple Intelligence en Axustes.
- Non hai internet: o tempo e os mapas necesítano.

Escribe `cove methods` no terminal para ver todos os métodos e se funcionan neste dispositivo agora mesmo. Nun script, `app.capabilities.get` devolve a mesma lista, co motivo. Os [exemplos](examples.md) omiten unha función que falta cunha mensaxe curta, así que podes copiar como o fan.

<a id="timeout"></a>

## `timeout`: tardou demasiado

Cada método ten un límite de tempo, para que un script nunca agarde para sempre. As alertas e os selectores agardan por ti ata dez minutos; a maioría das outras chamadas, 30 segundos. A páxina de cada método na referencia indica o seu límite.

- Ténteo de novo: unha rede lenta ou un dispositivo ocupado adoitan ser o motivo.
- As páxinas web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` e as descargas de iCloud aceptan un parámetro `timeout`: dálles máis segundos.

<a id="invalid-input"></a>

## `invalid-input`: un valor é incorrecto

Falta un parámetro, está mal escrito ou é do tipo incorrecto (texto onde corresponde un número). Comproba isto primeiro:

- Nomes: Python usa guións baixos (`start_date`), Node usa camelCase nun obxecto (`{ startDate }`) e o terminal usa os mesmos nomes ca Node, en JSON.
- As datas son texto como `2026-12-15` ou `2026-12-15T09:30`.
- No terminal, pon o JSON entre comiñas simples: `cove call ui.toast '{"text":"Hi"}'`.

A mensaxe de erro indica o nome do parámetro. A páxina de cada método na [referencia](reference/index.md) enumera os seus parámetros.

## As notificacións non se amosan

- É posible que as notificacións estean desactivadas para Cove. Comproba Axustes › Apps › Cove › Notificacións, ou executa `cove call extension.notification.getStatus`.
- Un modo de Concentración, como Non molestar ou Sono, pode ocultalas.
- Unha notificación cun `delay` ou unha `date` chega máis tarde. `extension.notification.getPending` enumera as que aínda están á espera.
- Enviar de novo co mesmo `id` substitúe a anterior en lugar de engadir outra.

<a id="files"></a>

## Onde están os meus arquivos?

Os arquivos que o SDK crea para ti, como as fotos que escolliches, os escaneos, as gravacións e as capturas de pantalla de páxinas web, van a un cartafol chamado `Cove SDK` no cartafol persoal do terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, etc. Os métodos devolven a ruta completa de cada arquivo, e esa ruta funciona en Python, Node e o terminal.

A app Arquivos non amosa este cartafol. Para conservar un arquivo, móveo ao cartafol de Cove ou a un proxecto, ou deixa que a persoa o garde con `data.fileExport.save`. Elimina os arquivos que xa non necesites.

Cando lle das a un método unha ruta de arquivo, unha ruta completa é o máis seguro. As rutas relativas explícanse en [Arquivos e rutas](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, ou "No module named cove"

O módulo `cove` só funciona dentro de Cove en iPhone e iPad.

- Nun ordenador, non pode funcionar: non hai ningún dispositivo co que falar. Escribe o script no ordenador e despois execútao en Cove.
- Non fagas `pip install cove` nin `npm install cove`. Esoutros son paquetes doutras persoas co mesmo nome. O módulo propio de Cove xa está aí.
- No terminal de Cove, o `node-linux` de Linux non o ten (`python3-linux` si). Usa o `python3` ou `node` de Cove, ou `cove call` desde calquera outro programa de Linux.

## Segues atascado?

- Executa `cove methods` e `cove call app.capabilities.get` e mira o que din sobre o método.
- Proba o [exemplo](examples.md) correspondente. Se funciona, compárao co teu script.
- Pregúntanos: [Asistencia](https://coveide.app/support/).
