# Um widget com botão para contar copos de água

Um script define o layout do widget com `extension.widget.set`. O widget aparece na Tela de Início, e seu botão executa outro script que conta mais um copo e redesenha o widget sem abrir o Cove.

## O que você vai criar

Um widget pequeno com uma gota, o texto “5 de 8 copos”, uma barra de progresso e um botão “+1 copo”. Cada toque soma um copo. A contagem recomeça todo dia.

## O que você precisa

- Cove no iPhone ou iPad. Widgets dispensam permissões.
- Três arquivos curtos em uma subpasta `water` na pasta do Cove (No Meu iPhone › Cove › water).

## Como funcionam os widgets de script

- Seu script envia um layout com pilhas, texto, símbolos, uma barra de progresso e botões. O Cove guarda o layout, e o widget “Cove Script” o exibe.
- O widget exibe o último layout recebido até que um script chame `set` de novo.
- Cada botão indica um script. Ao tocar nele, o script roda em segundo plano e o widget é redesenhado.
- Scripts acionados por um botão rodam sem acesso à tela. Caixas de diálogo, seletores e outros métodos que exigem o Cove aberto falham com `needs-foreground`.

<a id="in-python"></a>

## Os scripts em Python

`water/water.py` mantém a contagem e desenha o widget:

```python
import json
from datetime import date
from pathlib import Path

import cove

GOAL = 8
STATE = Path(__file__).with_name("count.json")


def load():
    try:
        state = json.loads(STATE.read_text())
    except (FileNotFoundError, ValueError):
        state = {}
    if state.get("day") != date.today().isoformat():
        state = {"day": date.today().isoformat(), "glasses": 0}
    return state


def save(state):
    STATE.write_text(json.dumps(state))


def show(state):
    glasses = state["glasses"]
    cove.extension.widget.set(
        id="water",
        spec={
            "background": "#E8F4FF",
            "content": {"type": "vstack", "alignment": "leading", "spacing": 6, "children": [
                {"type": "symbol", "name": "drop.fill", "size": 24, "color": "blue"},
                {"type": "text", "text": f"{glasses} of {GOAL} glasses", "size": 18, "weight": "bold"},
                {"type": "progress", "value": min(glasses, GOAL), "total": GOAL, "color": "blue"},
                {"type": "button", "script": "water/add.py", "title": "+1 glass"},
            ]},
        },
        refresh={"script": "water/show.py", "minutes": 60},
    )
```

O botão executa `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` desenha o widget sem aumentar a contagem. Execute esse script uma vez para criar o widget. O `refresh` acima também o executa mais ou menos a cada hora, para que a contagem comece do zero a cada dia.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Os scripts em Node

`water/water.mjs`:

```js
import { readFileSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export function load() {
  let state = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? state : { day: today(), glasses: 0 };
}

export function save(state) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: { type: 'vstack', alignment: 'leading', spacing: 6, children: [
        { type: 'symbol', name: 'drop.fill', size: 24, color: 'blue' },
        { type: 'text', text: `${state.glasses} of ${GOAL} glasses`, size: 18, weight: 'bold' },
        { type: 'progress', value: Math.min(state.glasses, GOAL), total: GOAL, color: 'blue' },
        { type: 'button', script: 'water/add.mjs', title: '+1 glass' },
      ] },
    },
    refresh: { script: 'water/show.mjs', minutes: 60 },
  });
}
```

`water/add.mjs`:

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`:

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Os scripts em TypeScript, com JSX

Em um arquivo `.tsx`, você pode escrever o layout em JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` e os outros componentes vêm de `cove` e geram os mesmos nós dos exemplos acima. Por exemplo, `<Text size={18}>Hi</Text>` equivale a `{ type: 'text', text: 'Hi', size: 18 }`. O editor completa as propriedades dos componentes e sinaliza erros.

`water/water.tsx`:

```tsx
/** @jsxImportSource cove */
import { readFileSync, writeFileSync } from 'node:fs';
import { extension, VStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export type State = { day: string; glasses: number };

export function load(): State {
  let state: Partial<State> = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? (state as State) : { day: today(), glasses: 0 };
}

export function save(state: State) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state: State) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: (
        <VStack alignment="leading" spacing={6}>
          <Symbol name="drop.fill" size={24} color="blue" />
          <Text size={18} weight="bold">{state.glasses} of {GOAL} glasses</Text>
          <Progress value={Math.min(state.glasses, GOAL)} total={GOAL} color="blue" />
          <Button script="water/add.ts">+1 glass</Button>
        </VStack>
      ),
    },
    refresh: { script: 'water/show.ts', minutes: 60 },
  });
}
```

`water/add.ts`:

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`:

```ts
import { load, show } from './water.tsx';

await show(load());
```

Como o JSX funciona aqui:

- A primeira linha, `/** @jsxImportSource cove */`, avisa ao TypeScript e ao editor que o JSX desse arquivo descreve layouts de widgets. Sem ela, o Cove ainda executa um arquivo `.tsx` que importa `cove` e não menciona React, mas o editor mostra erros. Para configurar uma pasta inteira, coloque `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` no `tsconfig.json` dela.
- O texto dentro de `<Text>` é o texto exibido. Dentro de `<Button>` ou `<Link>`, o texto é o título, e os outros filhos definem a aparência.
- O texto em uma pilha vira um nó de texto. Os valores `null`, `false` e `undefined` são ignorados, então `{done && <Text>Done</Text>}` funciona. As listas que vêm de `map` são incorporadas sem aninhamento.
- Você pode criar componentes com funções que retornam um nó, como `function Drop() { return <Symbol name="drop.fill" />; }`.
- Você pode misturar JSX e objetos. Um filho pode ser `{ type: 'divider' }`. Em um arquivo `.mjs` sem JSX, chame os componentes diretamente, como em `Text({ children: 'Hi' })`.
- O nó `date` se chama `DateText` para manter disponível o `Date` do JavaScript. `Symbol` oculta o `Symbol` do JavaScript nesse arquivo. Se precisar dos dois, importe o componente com outro nome, como em `import { Symbol as Icon } from 'cove'`.

## Como colocar o widget na Tela de Início

1. Execute `water/show.py` (ou `water/show.mjs`, `water/show.ts`) uma vez no Cove. Toque em Executar ou digite `python3 water/show.py` no terminal a partir da pasta do Cove.
2. Mantenha pressionada a Tela de Início, toque em Editar e depois em Adicionar Widget. Procure Cove e escolha **Cove Script**. Selecione o tamanho pequeno e adicione o widget.
3. Mantenha pressionado o novo widget e toque em Editar Widget. Escolha **water**.
4. Toque em “+1 glass”. O número aumenta após um instante.

Os caminhos dos scripts no layout (`script` de um botão, `refresh`) podem ser relativos à pasta do Cove ou absolutos.

## Noções básicas de layout

Um nó é `{"type": ..., ...}`, com `children` no caso das pilhas. Os tipos são `vstack`, `hstack`, `zstack`, `text`, `symbol` (nome de um SF Symbol), `image` (caminho de um arquivo que o Cove copia e reduz), `spacer`, `divider`, `date` (contagem regressiva ou tempo relativo com atualização automática), `gauge`, `progress`, `button` e `link`. Todo nó aceita `padding`, `frame`, `background`, `cornerRadius`, `opacity` e `foreground`. Use `#RRGGBB` ou nomes como `blue`, `secondary` ou `accent`. Uma lista de cores cria um degradê.

Em JSX, os tipos são componentes com as mesmas propriedades: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (para `date`), `Gauge`, `Progress`, `Button` e `Link`.

Para definir layouts por tamanho, passe `families` como em `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Um tamanho sem nó próprio usa `content`. Veja a lista completa em [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limites

- Cada widget aceita até 500 nós, 24 níveis de profundidade, 256 KB de layout e 10 imagens. Layouts que ultrapassam esses limites falham com `invalid-input`.
- Um script de atualização roda aproximadamente a cada `minutes` minutos, com intervalo mínimo de 15 minutos. O iOS decide o momento exato, muitas vezes depois do previsto.
- O widget muda só quando um script chama `set`. Para relógios e contagens regressivas, use um nó `date`, que se atualiza sozinho.
- Scripts de botão e de atualização rodam sem janela. Notificações, arquivos, calendário e outros métodos que dispensam interface funcionam. `ui.*`, seletores e retorno tátil ficam indisponíveis.

## O que pode dar errado

- Se o widget disser que não tem nada para mostrar, execute `show.py` uma vez, edite o widget e escolha `water` novamente.
- Se nada acontecer ao tocar, confira se o caminho `script` do botão aponta para um arquivo existente e é relativo à pasta do Cove. Execute `python3 water/add.py` no terminal para ver os erros.
- `invalid-input` indica que o identificador contém caracteres além de letras, dígitos, `.`, `_` e `-` ou que o layout passou de algum limite acima. A mensagem indica o motivo.

## Próximos passos

- Para ver versões em um só arquivo, abra a pasta `cove-sdk` nos Exemplos do Cove. `widget_counter.py` é um contador em que o botão +1 executa o próprio script. `water_widget.tsx` contém este widget em um arquivo TSX. `countdown.mjs` mostra uma Atividade ao Vivo.
- Liste e remova widgets com [extension.widget.list](../reference/extension.md#extension.widget.list) e [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Para lembrar de beber água com uma notificação diária, veja [Seu dia em uma notificação pela manhã](morning-agenda.md).
- Para saber mais sobre a execução sem janela, veja [Conceitos](../concepts.md).
