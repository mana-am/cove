# Seu dia em uma notificação pela manhã

Um script de cerca de 20 linhas lê os eventos do dia no app Calendário e envia todos em uma única notificação. Uma automação no app Atalhos executa o script toda manhã sem abrir o Cove.

## O que você vai criar

Às 7h, aparece uma notificação com “3 eventos hoje” e uma linha por evento, como “09:30 Reunião diária” e “13:00 Almoço com Sam”. Se não houver compromissos, a notificação também avisa.

## O que você precisa

- Cove no iPhone ou no iPad, com a pasta do Cove no app Arquivos (No Meu iPhone › Cove).
- Acesso aos calendários e permissão para mostrar notificações. As duas permissões são solicitadas na primeira vez, então execute o script uma vez no Cove antes de automatizá-lo.
- O app Atalhos para executar o script todos os dias.

<a id="in-python"></a>

## O script em Python

Salve-o como `Scripts/agenda.py` na pasta do Cove.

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

`get_events` retorna todos os eventos entre as duas datas, em ordem cronológica. Eventos recorrentes aparecem uma vez por dia em que ocorrem. As datas vêm como texto em ISO 8601. Use `astimezone()` para convertê-las para seu horário local.

O parâmetro `id` faz a nova notificação substituir a de ontem, mantendo apenas uma na Central de Notificações.

<a id="in-node"></a>

## O script em Node

Salve-o como `Scripts/agenda.mjs`.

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

## Execute uma vez no Cove

Abra o arquivo e toque em Executar ou digite este comando no terminal.

```sh
python3 Scripts/agenda.py
```

O Cove pede acesso aos seus calendários e, em seguida, permissão para mostrar notificações. Toque em Permitir nas duas solicitações. A notificação aparece na hora, mesmo com o Cove aberto.

Você também pode testar as chamadas separadamente no terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Na primeira vez que um programa do terminal lê seu calendário, o Cove pergunta se os programas do terminal podem acessá-lo.

## Execute toda manhã

1. Abra o app Atalhos e toque em Automação.
2. Toque no botão de adicionar, escolha Hora do Dia, configure 7h e Diariamente e selecione Executar Imediatamente.
3. Adicione a ação **Executar Script Python** do Cove. No campo Script, selecione `Scripts/agenda.py`.
4. Para a versão em Node, use **Executar Comando Shell** com o comando `node Scripts/agenda.mjs`.

A ação executa o script sem abrir o Cove e retorna o que ele imprimiu. As chamadas de calendário e notificações funcionam sem janela. Caixas de diálogo exigem que o Cove esteja na tela. Veja [Conceitos](../concepts.md).

## O que pode dar errado

- `permission-denied`. O acesso ao calendário ou às notificações foi desativado. Ative-o em Ajustes › Apps › Cove.
- `needs-foreground`. A solicitação de permissão ainda está sem resposta. Execute o script uma vez no Cove.
- Se a notificação não aparecer, confira os modos de Foco e Ajustes › Notificações › Cove.

Para tratar erros no próprio script, use este exemplo.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Próximos passos

- Experimente os scripts prontos na pasta `cove-sdk` dos exemplos do Cove. O `calendar_today.mjs` lista os eventos do dia e o `notifications.py` envia uma notificação com botões que executa um script.
- Adicione os lembretes de hoje com [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) e `due_before`.
- Adicione a previsão do tempo com [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Veja [Localização e previsão do tempo](location-weather.md).
- Para agendar a notificação diretamente no Cove, use `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` para repetir um texto fixo. A automação acima gera um texto novo a cada dia.
