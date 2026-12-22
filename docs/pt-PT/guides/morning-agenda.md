# O seu dia numa notificação matinal

Um script com cerca de 20 linhas lê os eventos do dia na app Calendário e reúne-os numa só notificação. Uma automatização de Atalhos executa-o todas as manhãs sem abrir o Cove.

## O que vai criar

Às 7:00, aparece uma notificação com o título «3 eventos hoje» e uma linha por evento («09:30 Reunião diária», «13:00 Almoço com Sam»). Se não tiver nada marcado, a notificação também o indica.

## O que precisa

- O Cove no iPhone ou iPad, com a pasta do Cove na app Ficheiros (No meu iPhone › Cove).
- Acesso aos seus calendários e permissão para mostrar notificações. O Cove pede ambas na primeira vez. Execute o script uma vez no Cove antes de o automatizar.
- A app Atalhos para executar o script todos os dias.

<a id="in-python"></a>

## O script em Python

Guarde-o como `Scripts/agenda.py` na pasta do Cove.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` devolve todos os eventos entre as duas datas, por ordem cronológica. Os eventos recorrentes aparecem uma vez por cada dia em que ocorrem. As datas são devolvidas como texto em ISO 8601. `astimezone()` converte-as para a hora local.

O `id` faz com que a nova notificação substitua a de ontem. Assim, a central de notificações mantém apenas uma.

<a id="in-node"></a>

## O script em Node

Guarde-o como `Scripts/agenda.mjs`.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## Executar uma vez no Cove

Abra o ficheiro e toque em Executar ou escreva o seguinte comando no terminal.

```sh
python3 Scripts/agenda.py
```

O Cove pede primeiro acesso aos calendários e depois autorização para mostrar notificações. Toque em Permitir nas duas vezes. A notificação aparece logo, mesmo com o Cove aberto.

Também pode experimentar cada parte no terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Na primeira vez que um programa do terminal lê o calendário, o Cove pergunta se autoriza o acesso pelos programas do terminal.

## Executar todas as manhãs

1. Abra a app Atalhos e toque em Automatização.
2. Toque no botão mais, escolha Hora do dia, defina as 7:00 e Diariamente e escolha Executar imediatamente.
3. Adicione a ação **Run Python Script** do Cove. No campo Script, indique `Scripts/agenda.py`.
4. Para a versão em Node, adicione **Run Shell Command** com o comando `node Scripts/agenda.mjs`.

A ação executa o script sem abrir o Cove e devolve o texto que o script escreveu. As chamadas ao calendário e às notificações funcionam sem janela. Para abrir uma caixa de diálogo, o Cove teria de estar no ecrã. Consulte [Conceitos](../concepts.md).

## O que pode correr mal

- `permission-denied`. O acesso ao calendário ou as notificações estão desativados. Ative-os em Definições › Aplicações › Cove.
- `needs-foreground`. O pedido de autorização ainda não recebeu resposta. Execute o script uma vez no Cove.
- Se a notificação não aparecer, verifique os modos de concentração e Definições › Notificações › Cove.

Pode tratar os erros no próprio script.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Próximos passos

- Na pasta `cove-sdk` dos exemplos do Cove, experimente `calendar_today.mjs` (eventos do dia) e `notifications.py` (uma notificação com botões que executa um script).
- Acrescente os lembretes do dia com [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) e `due_before`.
- Acrescente a meteorologia com [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Consulte [Localização e meteorologia](location-weather.md).
- Para agendar a notificação no Cove, use `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Esta chamada repete um texto fixo. A automatização acima cria um texto novo todos os dias.
