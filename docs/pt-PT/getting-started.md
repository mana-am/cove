# Primeiros passos

O seu primeiro script do SDK do Cove demora apenas alguns minutos: envia uma notificação e diz olá em voz alta. Só precisa do Cove e de mais nada: o módulo `cove` (a parte do Cove com a qual os seus scripts comunicam) já vem integrado, pelo que não há nada para instalar.

## Python

Crie um ficheiro chamado `hello.py` em qualquer pasta que tenha aberta no Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Prima ▶ (Executar) no canto superior direito do editor ou escreva `python3 hello.py` no terminal do Cove. Na primeira vez, o iOS pergunta se o Cove pode enviar notificações: toque em Permitir. Em seguida, a notificação aparece e o dispositivo diz «Hello from Cove».

Em Python, cada chamada aguarda até estar concluída e devolve o resultado. Os nomes usam sublinhados e cada parâmetro (um valor que passa à chamada) é nomeado: `title="..."`.

### Cove Python e Linux Python

O Cove inclui dois ambientes Python e o módulo `cove` funciona em ambos:

- **Cove Python (`python3`, `pip`, o botão ▶ Executar, notebooks e Atalhos)**: Python 3.14 a correr nativamente dentro da app. Inicia em milissegundos, funciona offline com NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` e `apple_fm_sdk` já integrados, e permite-lhe instalar pacotes Python puros com `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ou `COVE_PYTHON_DISABLE=1`)**: o Python completo de Linux dentro do ambiente de terminal do Cove. Use-o quando um pacote precisar de compilação nativa em C/Rust ou de bibliotecas de sistema Linux, ou quando trabalhar com ficheiros fora das pastas do Cove.

## JavaScript e TypeScript

Crie um ficheiro chamado `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Prima ▶ (Executar) ou escreva `node hello.mjs` no terminal. Em Node, cada chamada devolve uma Promise: a forma de o JavaScript dizer «a resposta chega daqui a pouco». Escreva `await` antes da chamada para aguardar por ela. Os parâmetros são um único objeto, `{ title: '...' }`. A extensão `.mjs` permite-lhe usar `await` no topo do ficheiro. Num ficheiro `.js`, use `const { notify } = require('cove')` dentro de uma função `async`. Prefere TypeScript? Dê ao ficheiro o nome `hello.ts`: o Cove executa-o tal como está e o editor conhece os tipos de cada método.

## O terminal

Qualquer programa no terminal do Cove pode usar o SDK com `cove call`, pelo que também funciona a partir de Bash, PHP, Ruby e programas Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` recebe o nome completo do método e os respetivos parâmetros em JSON (dados escritos como texto, como `{"text":"Hi"}`) e imprime o resultado em JSON. Quando não há resultado (`null`, por exemplo após Cancelar), não imprime nada. `cove methods` lista todos os métodos e indica se podem ser usados neste momento.

## Fazer uma pergunta

As caixas de diálogo funcionam da mesma forma. Este script pergunta o seu nome e cumprimenta-o:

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

Quando toca em Cancelar, a chamada devolve `None` em Python e `null` em Node. Isso não é um erro.

## Quando algo corre mal

Uma chamada que não funciona gera um erro com um código que explica o motivo:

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

Os códigos mais comuns: `permission-denied` (recusou uma permissão; altere-a em Definições › Apps › Cove) e `needs-foreground` (o método mostra algo no ecrã, pelo que o Cove tem de estar aberto). Todos os códigos, em linguagem simples e com o que fazer: [Quando algo corre mal](troubleshooting.md).

## Exemplos prontos a executar

O Cove inclui pequenos scripts de exemplo para cada parte do SDK. Escolha **Ficheiro › Abrir Exemplos** no Cove (ou toque sem soltar no ícone do Cove e escolha **Exemplos e Cursos**), abra a pasta `cove-sdk`, abra um ficheiro e prima ▶. [Exemplos](examples.md) lista-os todos, com o que cada um faz e a permissão que pode pedir.

- `hello_device.py`: os scripts acima num só ficheiro: informações do dispositivo, um toque háptico, uma frase em voz alta.
- `dialogs.py`: campos de texto, listas, datas, alertas e faixas.
- `notifications.py`: uma notificação com botões que volta a executar o script quando toca nela.
- `device_status.sh`: o mesmo a partir de bash, com `cove call` e `jq`.

Cada exemplo lida com uma funcionalidade que o dispositivo não tenha (um simulador não tem câmara) com uma mensagem curta, para que os possa executar a todos.

## Próximos passos

- Criar um widget para o ecrã principal: [Widget de água](guides/water-widget.md).
- Obter os eventos de hoje todas as manhãs: [Agenda da manhã](guides/morning-agenda.md).
- Executar um script a partir de Atalhos ou Siri: [Atalhos](guides/shortcuts.md).
- Falar com o modelo no dispositivo da Apple com o pacote Python da própria Apple, o mesmo código que num Mac: [Pacote Python da Apple (apple_fm_sdk)](apple-foundation-models.md).
- Deixar um assistente de IA escrever scripts por si: execute **Cove SDK: Add Instructions for AI to This Project** a partir da Paleta de Comandos ou consulte [Usar com assistentes de IA](ai-assistants.md).
- Abrir esta documentação a partir do Cove: execute **Cove SDK: Open Documentation** a partir da Paleta de Comandos ou do menu Ajuda. Abre-a no site no seu idioma ou na cópia em inglês integrada no Cove quando estiver offline.
- Ver todos os métodos: [Referência](reference/index.md).
