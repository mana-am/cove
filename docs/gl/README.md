# Cove SDK

Fai que o teu iPhone ou iPad faga cousas cunhas poucas liñas de código: un recordatorio cada mañá, un widget cun botón, o texto dunha foto. O Cove SDK está integrado en Cove. Non hai nada que instalar, funciona sen conexión e é igual en Python, Node e no terminal.

## O que podes facer

Cada un destes é unha receita curta co script completo, listo para copiar.

- **[Un widget cun botón](guides/water-widget.md)**: conta vasos de auga desde a túa pantalla de inicio, sen abrir Cove.
- **[O teu día nunha notificación](guides/morning-agenda.md)**: os eventos de hoxe do teu calendario, cada mañá.
- **[Texto dunha foto](guides/photo-ocr.md)**: escolle unha foto e copia o texto que contén.
- **[Resume o que copiaches](guides/summarize-clipboard.md)**: a IA integrada de Apple no dispositivo, gratuíta e privada.
- **[Garda unha páxina web](guides/save-web-page.md)**: conserva calquera artigo en Markdown limpo.
- **[Safari e a folla de compartir](guides/safari-and-share.md)**: executa scripts de usuario en Safari e envía páxinas, texto ou fotos a Cove.
- **[Execútao desde Atallos ou Siri](guides/shortcuts.md)**: pasa datos de entrada e obtén un resultado de volta.
- **[Onde estou e o tempo](guides/location-weather.md)**: o teu enderezo, a previsión e cafeterías preto.
- **[Exemplos listos para usar](examples.md)**: xa están no teu dispositivo. Abre un e preme Executar.

## O teu primeiro script

Isto leva menos dun minuto. Abre Cove, crea un novo ficheiro chamado `hello.py` (ou `hello.mjs` para Node) e pega isto:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Preme ▶ (Executar) na parte superior dereita do editor. A primeira vez, iOS pregúntache se Cove pode enviar notificacións: toca Permitir. Aparecerá unha notificación e o teu dispositivo saudarate.

Iso é todo o que é unha chamada ao SDK: un nome, como `notify`, e uns poucos valores, como o título. [Primeiros pasos](getting-started.md) vai un paso máis alá, cunha pregunta e unha resposta.

## O que pode facer

- Notificacións, widgets da pantalla de inicio, Actividades en directo e busca de Spotlight.
- Os teus calendarios, recordatorios e contactos, a túa localización, mapas, alarmas e temporizadores, o tempo e Saúde.
- Fotos e a cámara, lectura de texto e códigos QR, falar e escoitar, reproducir e gravar son.
- O portapapeis, o Chaveiro para contrasinais e chaves, o selector de ficheiros e iCloud Drive.
- Alertas, listas, selectores de data, vistas previas de ficheiros e páxinas web, na pantalla.
- Atallos e Siri, ligazóns que executan os teus scripts e a IA integrada e tradución de Apple.

Todo se executa no teu dispositivo. Cove non ten ningún servidor polo medio: o teu calendario, fotos e localización nunca saen do teu iPhone ou iPad a menos que o teu propio script os envíe a algún sitio.

## Palabras que verás

- **Método**: unha cousa que o SDK pode facer, como `pim.calendar.getEvents` (ler eventos do calendario). A parte anterior ao último punto é o seu grupo: `pim` para datos persoais, `media` para fotos e son, etc.
- **Parámetro**: un valor que lle dás a un método, como `title` dunha notificación.
- **Permiso**: iOS pregúntache unha vez antes de que Cove poida usar o teu calendario, fotos, localización e outras cousas privadas. Podes cambiar a túa resposta máis tarde en Axustes › Apps › Cove.
- **JSON**: unha forma sinxela de escribir datos como texto, como `{"title": "Hi"}`. O terminal úsao para parámetros e resultados.
- **Promise e await**: en Node, unha chamada devolve unha Promise, o que significa «a resposta chega un pouco máis tarde». Escribe `await` diante da chamada para agardar por ela.

## Onde ir despois

- [Primeiros pasos](getting-started.md): os teus primeiros scripts en Python, Node e no terminal, paso a paso.
- [Exemplos](examples.md): os scripts listos para usar, o que fai cada un e como abrilo.
- [Cando algo vai mal](troubleshooting.md): cada erro en palabras sinxelas e que facer.
- [Usar con asistentes de IA](ai-assistants.md): deixa que ChatGPT, Claude, Codex ou Cursor escriban scripts de Cove por ti.
- [Conceptos](concepts.md): como funcionan as chamadas, os permisos, o segundo plano e os ficheiros.
- [Se vés de Scriptable](from-scriptable.md): cada API de Scriptable e que usar en Cove no seu lugar.
- [Se vés de Pythonista](from-pythonista.md): os módulos de Pythonista en Cove, o que funciona e o que non.
- [O paquete de Python de Apple (apple_fm_sdk)](apple-foundation-models.md): o paquete oficial de Apple para o seu modelo integrado no dispositivo, incluído en Cove: conversas, transmisión en continuo e ferramentas, co mesmo código ca nun Mac.
- [Referencia](reference/index.md): cada método, co uso en Python, Node e terminal e un exemplo.

Para abrir esta documentación desde Cove, executa **Cove SDK: Open Documentation** desde o menú Axuda ou desde a Paleta de comandos (a lista con busca de todos os comandos de Cove; ⇧⌘P nun teclado). Ábrea neste sitio web no teu idioma. Hai unha copia en inglés integrada en Cove para cando esteas sen conexión.
