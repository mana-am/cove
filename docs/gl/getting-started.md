# Primeiros pasos

O teu primeiro script do SDK de Cove lévache uns minutos: envía unha notificación e saúda en voz alta. Só necesitas Cove e nada máis: o módulo `cove` (a parte de Cove coa que falan os teus scripts) xa vén integrado, así que non tes que instalar nada.

## Python

Crea un ficheiro chamado `hello.py` en calquera cartafol que teñas aberto en Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Preme ▶ (Executar) na parte superior dereita do editor ou escribe `python3 hello.py` no terminal de Cove. A primeira vez, iOS pregúntache se Cove pode enviar notificacións: toca Permitir. Despois aparece a notificación e o teu dispositivo di "Hello from Cove".

En Python cada chamada agarda ata rematar e devolve o resultado. Os nomes levan guións baixos e cada parámetro (un valor que lle pasas á chamada) ten nome: `title="..."`.

### Cove Python e Linux Python

Cove inclúe dous contornos de Python e o módulo `cove` funciona en ambos:

- **Cove Python (`python3`, `pip`, o botón ▶ Executar, cadernos e Atallos)**: Python 3.14 executándose de xeito nativo dentro da app. Arranca en milisegundos, funciona sen conexión con NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` e `apple_fm_sdk` xa integrados, e permíteche instalar paquetes de Python puro con `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ou `COVE_PYTHON_DISABLE=1`)**: o Python completo de Linux dentro do contorno de terminal de Cove. Úsao cando un paquete necesite compilación nativa en C/Rust ou bibliotecas do sistema Linux, ou cando traballes con ficheiros fóra dos cartafoles de Cove.

## JavaScript e TypeScript

Crea un ficheiro chamado `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Preme ▶ (Executar) ou escribe `node hello.mjs` no terminal. En Node cada chamada devolve unha Promise: o xeito que ten JavaScript de dicir «a resposta chega un pouco despois». Escribe `await` diante da chamada para agardar por ela. Os parámetros son un único obxecto, `{ title: '...' }`. A extensión `.mjs` permíteche usar `await` no nivel superior do ficheiro. Nun ficheiro `.js`, usa `const { notify } = require('cove')` dentro dunha función `async`. Prefires TypeScript? Chama ao ficheiro `hello.ts`: Cove execútao tal cal e o editor coñece os tipos de cada método.

## O terminal

Calquera programa no terminal de Cove pode usar o SDK con `cove call`, así que tamén funciona desde Bash, PHP, Ruby e programas de Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` recibe o nome completo do método e os seus parámetros en JSON (datos escritos como texto, como `{"text":"Hi"}`) e imprime o resultado en JSON. Cando non hai resultado (`null`, por exemplo despois de Cancelar), non imprime nada. `cove methods` lista cada método e indica se se pode usar agora mesmo.

## Fai unha pregunta

Os diálogos funcionan do mesmo xeito. Este script pregúntache o nome e saúdate:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Cando tocas Cancelar, a chamada devolve `None` en Python e `null` en Node. Iso non é un erro.

## Cando algo sae mal

Unha chamada que non funciona lanza un erro cun código que explica por que:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Os códigos máis comúns: `permission-denied` (rexeitaches un permiso; cámbiao en Axustes › Apps › Cove) e `needs-foreground` (o método mostra algo na pantalla, polo que Cove ten que estar aberto). Todos os códigos, explicados con claridade e co que debes facer: [Cando algo sae mal](troubleshooting.md).

## Exemplos listos para executar

Cove inclúe scripts de exemplo curtos para cada parte do SDK. Escolle **Ficheiro › Abrir exemplos** en Cove (ou mantén premida a icona de Cove e escolle **Exemplos e cursos**), abre o cartafol `cove-sdk`, abre un ficheiro e preme ▶. [Exemplos](examples.md) lístaos todos, co que fai cada un e o permiso que pode pedir.

- `hello_device.py`: os scripts anteriores nun só ficheiro: información do dispositivo, un toque que podes sentir, unha frase en voz alta.
- `dialogs.py`: campos de texto, listas, datas, alertas e banners.
- `notifications.py`: unha notificación con botóns que volve executar o script cando a tocas.
- `device_status.sh`: o mesmo desde bash, con `cove call` e `jq`.

Cada exemplo xestiona cunha mensaxe curta calquera función que o dispositivo non teña (un simulador non ten cámara), así que podes executalos todos.

## Seguintes pasos

- Crea un widget para a pantalla de inicio: [Widget da auga](guides/water-widget.md).
- Obtén os eventos de hoxe cada mañá: [Axenda da mañá](guides/morning-agenda.md).
- Executa un script desde Atallos ou Siri: [Atallos](guides/shortcuts.md).
- Fala co modelo integrado no dispositivo de Apple co propio paquete de Python de Apple, o mesmo código ca nun Mac: [Paquete de Python de Apple (apple_fm_sdk)](apple-foundation-models.md).
- Deixa que un asistente de IA escriba scripts por ti: executa **Cove SDK: Add Instructions for AI to This Project** desde a paleta de comandos ou consulta [Usar con asistentes de IA](ai-assistants.md).
- Abre esta documentación desde Cove: executa **Cove SDK: Open Documentation** desde a paleta de comandos ou o menú Axuda. Ábrea no sitio web no teu idioma ou a copia en inglés integrada en Cove cando esteas sen conexión.
- Consulta todos os métodos: [Referencia](reference/index.md).
