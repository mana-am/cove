# Um widget com botão para contar copos de água

Um script define o layout com `extension.widget.set`. O widget mostra-o no ecrã principal e o botão executa outro script que conta mais um copo e atualiza o widget sem abrir Cove.

## O que vai criar

Um widget pequeno com uma gota, a indicação «5 de 8 copos», uma barra de progresso e um botão «+1 copo». Cada toque acrescenta um copo. A contagem recomeça todos os dias.

## O que precisa

- Cove no iPhone ou iPad. Os widgets funcionam sem permissões.
- Três ficheiros curtos numa pasta `water` dentro da pasta de Cove (No meu iPhone › Cove › water).

## Como funcionam os widgets de script

- O script envia um layout com pilhas, texto, símbolos, uma barra de progresso e botões. Cove guarda-o e o widget «Cove Script» apresenta-o.
- O widget apresenta o último layout guardado até que um script volte a chamar `set`. A apresentação do layout é independente da execução do script.
- Cada botão indica o script a executar. Ao tocar no botão, o script corre em segundo plano e o widget é atualizado.
- Os scripts executados a partir de um botão não conseguem mostrar conteúdo no ecrã. Os diálogos, os seletores e outros métodos que exigem que Cove esteja aberta devolvem `needs-foreground`.

<a id="in-python"></a>

## Os scripts em Python

`water/water.py` guarda a contagem e desenha o widget.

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

O botão executa `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` desenha o widget sem alterar a contagem. Execute-o uma vez para criar o widget. A opção `refresh` acima volta a executá-lo aproximadamente de hora a hora, para que cada dia comece a zero.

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

## Os scripts em TypeScript com JSX

Num ficheiro `.tsx`, pode escrever o layout em JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` e os restantes vêm de `cove` e criam os mesmos nós que antes. Por exemplo, `<Text size={18}>Hi</Text>` equivale a `{ type: 'text', text: 'Hi', size: 18 }`. O editor completa as propriedades e assinala os erros.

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

Como funciona o JSX neste exemplo

- A primeira linha, `/** @jsxImportSource cove */`, indica a TypeScript e ao editor que o JSX do ficheiro define layouts de widgets. Sem essa linha, Cove continua a executar um ficheiro `.tsx` que importe `cove` e não faça referência a React, mas o editor apresenta erros. Para aplicar a configuração a uma pasta inteira, inclua `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` no respetivo `tsconfig.json`.
- O texto dentro de `<Text>` é o conteúdo do nó. Em `<Button>` ou `<Link>`, é o título. Os outros elementos filhos definem o aspeto.
- O texto numa pilha torna-se um nó de texto. Os valores `null`, `false` e `undefined` são ignorados, por isso `{done && <Text>Done</Text>}` funciona. As listas devolvidas por `map` são convertidas numa lista plana.
- Os seus componentes são funções que devolvem um nó, como `function Drop() { return <Symbol name="drop.fill" />; }`.
- Pode combinar JSX com objetos. Um elemento filho pode ser `{ type: 'divider' }`. Num ficheiro `.mjs` sem JSX, chame os componentes como funções, por exemplo `Text({ children: 'Hi' })`.
- O nó `date` chama-se `DateText`, pelo que `Date` de JavaScript continua disponível. Nesse ficheiro, `Symbol` oculta o `Symbol` de JavaScript. Se precisar dos dois, use outro nome na importação, como em `import { Symbol as Icon } from 'cove'`.

## Adicionar ao ecrã principal

1. Execute `water/show.py` (ou `water/show.mjs`, `water/show.ts`) uma vez em Cove. Toque em Executar ou escreva `python3 water/show.py` no terminal, a partir da pasta de Cove.
2. Toque e mantenha o dedo no ecrã principal, toque em Editar e depois em Adicionar widget. Procure Cove, escolha **Cove Script**, selecione o tamanho pequeno e adicione o widget.
3. Toque e mantenha o dedo no novo widget e toque em Editar widget. Escolha **water**.
4. Toque em «+1 glass». O número aumenta ao fim de instantes.

Os caminhos dos scripts no layout (`script` de um botão ou `refresh`) são relativos à pasta de Cove ou absolutos.

## Noções básicas de layout

Um nó tem o formato `{"type": ..., ...}`. As pilhas têm `children`. Os tipos disponíveis são `vstack`, `hstack`, `zstack`, `text`, `symbol` (nome de um SF Symbol), `image` (caminho de um ficheiro que Cove copia e redimensiona), `spacer`, `divider`, `date` (contagem decrescente em direto ou tempo relativo), `gauge`, `progress`, `button` e `link`. Todos aceitam `padding`, `frame`, `background`, `cornerRadius`, `opacity` e `foreground`. As cores usam `#RRGGBB` ou nomes como `blue`, `secondary` ou `accent`. Uma lista de cores cria um degradê.

Em JSX, os tipos são componentes com as mesmas propriedades. São eles `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (para `date`), `Gauge`, `Progress`, `Button` e `Link`.

Para definir vários tamanhos, use `families` com `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Os tamanhos sem nó próprio usam `content`. Consulte a lista completa em [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limites

- Cada widget pode ter até 500 nós, 24 níveis de profundidade, 256 KB de layout e 10 imagens. Se exceder algum limite, recebe `invalid-input`.
- O script de atualização é executado aproximadamente a cada `minutes` minutos (no mínimo 15). O iOS decide quando o executar, muitas vezes mais tarde.
- O widget só muda quando um script chama `set`. Para relógios e contagens decrescentes, use um nó `date`, que se atualiza sozinho.
- Os scripts de botão e de atualização correm sem janela. As notificações, os ficheiros, o calendário e outros métodos em segundo plano funcionam. `ui.*`, os seletores e a resposta háptica exigem que Cove esteja aberta.

## Resolver problemas

- O widget diz que não tem nada para mostrar. Execute `show.py` uma vez, edite o widget e volte a escolher `water`.
- Não acontece nada ao tocar. O caminho `script` do botão tem de apontar para um ficheiro existente, relativamente à pasta de Cove. Experimente executar `python3 water/add.py` no terminal para ver os erros.
- `invalid-input` indica que o ID contém caracteres além de letras, algarismos, `.`, `_` e `-` ou que o layout excede um dos limites acima. A mensagem indica qual é o problema.

## Próximos passos

- Para versões de um só ficheiro, veja a pasta `cove-sdk` nos Exemplos de Cove. Em `widget_counter.py`, o botão +1 do contador executa o próprio script. `water_widget.tsx` contém este widget num só ficheiro TSX. `countdown.mjs` mostra uma atividade em tempo real.
- Para listar e remover widgets, use [extension.widget.list](../reference/extension.md#extension.widget.list) e [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Para se lembrar de beber água com uma notificação diária, consulte [O seu dia numa notificação matinal](morning-agenda.md).
- Para saber mais sobre a execução sem janela, consulte [Conceitos](../concepts.md).
