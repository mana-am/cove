# Migrar do Pythonista

O Cove inclui módulos com os mesmos nomes e funções do Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` e `keychain`. Muitos scripts do Pythonista funcionam no Cove sem alterações.

Estes módulos assentam no Cove SDK (`import cove`), pelo que funcionam sempre que `import cove` funcionar. Quando o Pythonista faz algo que o Cove não suporta, a função gera `NotImplementedError` e indica o que deve usar em alternativa. Nunca finge que funciona.

## Ativar os módulos

Execute este comando uma vez no terminal do Cove:

```sh
python3 -m cove.pythonista
```

A partir daí, qualquer script Python pode usar `import console`, `import dialogs` e os restantes. Copie um script do Pythonista para a pasta do Cove e execute-o.

O comando adiciona um pequeno ficheiro, `cove_pythonista.pth`, à pasta de pacotes do seu Python. Num ambiente virtual, execute-o dentro desse ambiente. Para voltar a desativar os módulos, execute `python3 -m cove.pythonista --remove`.

Para um único script, duas linhas no topo fazem o mesmo:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Principais diferenças

- **Python real.** O Python do Cove é CPython com pip e um terminal. O seu script pode usar qualquer pacote em conjunto com os módulos do Pythonista.
- **Sem `ui` nem o `scene` do Pythonista.** O módulo `ui` e a API `scene` do Pythonista não existem no Cove. Use `dialogs` e `console` para caixas de diálogo, ou mostre a sua própria página web com [ui.showWebPage](reference/ui.md#ui.showWebPage). Importar `ui` ou `scene` gera `ImportError` com uma breve dica.
- **Cancelar funciona como no Pythonista.** O botão Cancelar de um alerta (`console.alert`, `input_alert` ...) gera `KeyboardInterrupt`. Uma caixa de diálogo cancelada (`list_dialog`, `form_dialog`, `date_dialog` ...) devolve `None`.
- **As imagens são imagens PIL.** As funções que devolvem uma imagem retornam uma imagem PIL, tal como no Pythonista, sempre que o Pillow estiver disponível (o Cove Python inclui o Pillow de origem; num ambiente sem Pillow, devolvem os bytes do ficheiro).
- **Um som de cada vez.** O Cove tem um único leitor. Um novo som substitui o que estiver a tocar.
- **Os seus próprios módulos têm prioridade.** O Python procura os nomes do Pythonista em último lugar, depois de tudo o resto. Se instalar um pacote com pip que tenha o mesmo nome (por exemplo, `keyboard` ou `sound`), ou mantiver um ficheiro como `sound.py` junto ao seu script, o Python usa o seu.

## Todos os módulos

| Pythonista | Funciona no Cove | Não funciona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` com um índice superior a 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` não fazem nada | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` e os alertas de `console` | `tint_color` e `icon` dos campos de formulário (ignorados) |
| `notification` | `schedule` com atraso, acionador por data, repetições (horária, diária, semanal, mensal), ligação, botões e uma imagem; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | acionadores por localização, botões com campo de texto, uma ligação diferente por botão, sons personalizados (toca o som predefinido) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | outros álbuns, editar, ocultar, marcar como favorita ou apagar fotografias, `get_ui_image`, metadados. `get_assets` e os álbuns contêm as 100 fotografias mais recentes |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` e `stop_updates` são aceites | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` e `stop_updates` são aceites | cada leitura demora cerca de um décimo de segundo |
| `sound` | `play_effect` com um ficheiro de som, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` com duração | sons integrados do Pythonista (`'arcade:Coin_1'`), `pitch` e `pan` (ignorados), parar uma gravação antecipadamente, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nomes, organização, cargo, telefones, e-mails, endereços web e aniversários | notas, fotografias, alterar moradas (podem ser lidas), nomes fonéticos, prefixos e sufixos, nomes relacionados, perfis sociais, criar ou alterar grupos |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` com `save()`, `delete_reminder`, um `Alarm` com data | criar, mudar o nome ou apagar listas, alarmes de localização, mais de um alarme |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` abre o Safari | o navegador integrado do Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ao importar, indica o que usar em alternativa |

## Alertas e caixas de diálogo

Este script do Pythonista funciona no Cove sem alterações:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tocar em Cancelar em `input_alert` gera `KeyboardInterrupt` e para o script. Fechar `list_dialog` devolve `None`.

O mesmo com o Cove SDK, onde Cancelar nunca para o script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` e `edit_list_dialog` mostram uma pequena página web numa folha modal. O botão Concluído devolve os valores e fechar a folha devolve `None`.

## Fotografias e câmara

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` e `photos.pick_image()` usam o seletor de fotografias do sistema, que não precisa de permissão. `get_assets()` e `get_screenshots_album()` pedem acesso à fototeca na primeira vez. Os respetivos elementos são cópias em `~/Cove SDK/Photos`, pelo que pode lê-los, mas não editá-los nem apagá-los na fototeca.

As fotografias mais recentes da fototeca estão muitas vezes em HEIC, e o Pillow não consegue abrir HEIC. Nesse caso, `Asset.get_image()` indica-o. As imagens de `pick_image()`, `pick_asset()` e `capture_image()` são JPEG.

## Som e voz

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

No Cove, `Recorder.record()` precisa de uma duração em segundos e a gravação decorre durante esse tempo: chamar `stop()` antes do fim gera `NotImplementedError`. `recorder.wait()` é uma adição do Cove: aguarda até o ficheiro ser guardado.

`play_effect()` reproduz um ficheiro de som, como um `.wav`, `.mp3` ou `.m4a` que coloque junto ao seu script. Os sons integrados do Pythonista não existem no Cove.

## Notificações

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Uma ligação como `pythonista3://Scripts/log.py?action=run&args=morning` transforma-se numa notificação que executa `Scripts/log.py` no Cove quando lhe toca. O caminho é relativo à pasta do Cove. Qualquer outra ligação abre tal como está.

## Porta-chaves, contactos e lembretes

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

O módulo `keychain` guarda as palavras-passe junto às que os seus scripts guardam com [data.keychain.set](reference/data.md#data.keychain.set). `contacts` e `reminders` pedem acesso na primeira vez, tal como no Pythonista. No Cove, os IDs de contacto são texto, não números.

## Dados pessoais a partir do terminal

Na primeira vez que um programa no terminal lê a área de transferência, o Porta-chaves ou outros dados pessoais, o Cove pergunta-lhe uma vez se os programas de terminal podem fazê-lo (consulte [Conceitos](concepts.md)).

## Passar para o Cove SDK

Os módulos do Pythonista são uma forma rápida de trazer scripts antigos. Para novos scripts, o módulo `cove` faz mais: calendários, widgets, Atividades em direto, Atalhos, o modelo no dispositivo, meteorologia, mapas, Saúde, NFC e muito mais. Comece por [Primeiros passos](getting-started.md) ou encontre qualquer método na [referência](reference/index.md).
