# Vindo do Pythonista

O Cove tem módulos com os mesmos nomes e funções do Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` e `keychain`. Muitos scripts do Pythonista rodam no Cove sem nenhuma alteração.

Esses módulos são baseados no Cove SDK (`import cove`), então funcionam em qualquer lugar onde `import cove` funcione. Quando o Pythonista faz algo que o Cove não faz, a função gera um `NotImplementedError` e informa o que usar no lugar. Ela nunca finge que funcionou.

## Como ativar

Execute isto uma vez no terminal do Cove:

```sh
python3 -m cove.pythonista
```

A partir daí, todo script Python pode fazer `import console`, `import dialogs` e assim por diante. Copie um script do Pythonista para a pasta do Cove e execute.

O comando adiciona um pequeno arquivo, `cove_pythonista.pth`, na pasta de pacotes do seu Python. Em um ambiente virtual, execute-o dentro do ambiente. Para desativar os módulos novamente, execute `python3 -m cove.pythonista --remove`.

Para um único script, duas linhas no topo fazem a mesma coisa:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Principais diferenças

- **Python de verdade.** O Python do Cove é CPython com pip e terminal. Seu script pode usar qualquer pacote junto com os módulos do Pythonista.
- **Sem `ui` e sem o `scene` do Pythonista.** O módulo `ui` do Pythonista e sua API `scene` não estão no Cove. Use `dialogs` e `console` para caixas de diálogo, ou exiba sua própria página web com [ui.showWebPage](reference/ui.md#ui.showWebPage). Importar `ui` ou `scene` gera um `ImportError` com uma breve dica.
- **Cancelar funciona como no Pythonista.** O botão Cancelar de um alerta (`console.alert`, `input_alert` ...) gera `KeyboardInterrupt`. Uma caixa de diálogo cancelada (`list_dialog`, `form_dialog`, `date_dialog` ...) retorna `None`.
- **As imagens são imagens PIL.** As funções que retornam uma imagem devolvem uma imagem PIL, como no Pythonista, sempre que o Pillow estiver disponível (o Cove Python já inclui o Pillow por padrão; em um ambiente sem Pillow, elas retornam os bytes do arquivo).
- **Um som por vez.** O Cove tem um único reprodutor. Um novo som substitui o que estiver tocando.
- **Seus próprios módulos têm prioridade.** O Python procura os nomes do Pythonista por último, depois de todo o resto. Se você instalar um pacote com pip que tenha o mesmo nome (por exemplo, `keyboard` ou `sound`), ou mantiver um arquivo como `sound.py` ao lado do seu script, o Python usa o seu.

## Todos os módulos

| Pythonista | Funciona no Cove | Não funciona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` com índice maior que 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` não fazem nada | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` e os alertas de `console` | `tint_color` e `icon` de campos de formulário (ignorados) |
| `notification` | `schedule` com atraso, gatilho por data, repetições (a cada hora, diária, semanal, mensal), link, botões e uma imagem; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | gatilhos de localização, botões com campo de texto, um link diferente por botão, sons personalizados (toca o som padrão) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | outros álbuns, editar, ocultar, favoritar ou apagar fotos, `get_ui_image`, metadados. `get_assets` e os álbuns guardam as 100 fotos mais recentes |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` e `stop_updates` são aceitos | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` e `stop_updates` são aceitos | cada leitura leva cerca de um décimo de segundo |
| `sound` | `play_effect` com um arquivo de som, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` com duração | sons integrados do Pythonista (`'arcade:Coin_1'`), `pitch` e `pan` (ignorados), parar uma gravação antes do fim, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nomes, organização, cargo, telefones, e-mails, endereços web e aniversários | notas, fotos, alterar endereços (podem ser lidos), nomes fonéticos, prefixos e sufixos, nomes relacionados, perfis sociais, criar ou alterar grupos |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` com `save()`, `delete_reminder`, um `Alarm` com data | criar, renomear ou apagar listas, alarmes de localização, mais de um alarme |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` abre o Safari | navegador integrado do Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importá-los informa o que usar no lugar |

## Alertas e caixas de diálogo

Este script do Pythonista roda no Cove sem alterações:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tocar em Cancelar em `input_alert` gera `KeyboardInterrupt` e interrompe o script. Fechar `list_dialog` retorna `None`.

O mesmo com o Cove SDK, onde Cancelar nunca interrompe o script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` e `edit_list_dialog` exibem uma pequena página web em uma folha. O botão Concluído retorna os valores, e fechar a folha retorna `None`.

## Fotos e câmera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` e `photos.pick_image()` usam o seletor de fotos do sistema, que não precisa de permissão. `get_assets()` e `get_screenshots_album()` pedem acesso à fototeca na primeira vez. Os itens retornados são cópias em `~/Cove SDK/Photos`, então você pode lê-los, mas não editá-los nem apagá-los na fototeca.

As fotos mais recentes da fototeca costumam ser HEIC, e o Pillow não consegue abrir HEIC. Nesse caso, `Asset.get_image()` avisa sobre isso. Imagens de `pick_image()`, `pick_asset()` e `capture_image()` são JPEG.

## Som e fala

```python
import sound
import speech
import time

speech.say("Recording for five seconds", "en-US")
while speech.is_speaking():
    time.sleep(0.1)
recorder = sound.Recorder("memo.m4a")
recorder.record(5)
recorder.wait()
print(speech.recognize("memo.m4a")[0][0])
sound.Player("memo.m4a").play()
```

`Recorder.record()` precisa de uma duração em segundos no Cove, e a gravação dura exatamente esse tempo: chamar `stop()` antes do fim gera `NotImplementedError`. `recorder.wait()` é uma adição do Cove: ele aguarda até o arquivo ser salvo.

`play_effect()` reproduz um arquivo de som, como um `.wav`, `.mp3` ou `.m4a` colocado ao lado do seu script. Os sons integrados do Pythonista não estão no Cove.

## Notificações

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Um link como `pythonista3://Scripts/log.py?action=run&args=morning` vira uma notificação que executa `Scripts/log.py` no Cove quando tocada. O caminho é relativo à pasta do Cove. Qualquer outro link abre normalmente.

## Chaves, contatos e lembretes

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

O módulo `keychain` guarda suas senhas ao lado das que seus scripts salvam com [data.keychain.set](reference/data.md#data.keychain.set). `contacts` e `reminders` pedem acesso na primeira vez, como no Pythonista. No Cove, os IDs de contato são texto, não números.

## Dados pessoais pelo terminal

Na primeira vez que um programa no terminal lê a área de transferência, as Chaves ou outros dados pessoais, o Cove pergunta uma vez se programas do terminal podem fazer isso (veja [Conceitos](concepts.md)).

## Avançando para o Cove SDK

Os módulos do Pythonista são uma forma rápida de trazer scripts antigos. Para scripts novos, o módulo `cove` pode fazer muito mais: calendários, widgets, Atividades ao Vivo, Atalhos, o modelo no dispositivo, clima, mapas, Saúde, NFC e muito mais. Comece por [Primeiros passos](getting-started.md) ou encontre qualquer método na [referência](reference/index.md).
