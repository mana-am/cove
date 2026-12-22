# Vir desde Pythonista

Cove ten módulos cos mesmos nomes e funcións ca os de Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` e `keychain`. Moitos scripts de Pythonista funcionan en Cove sen ningún cambio.

Estes módulos están baseados no SDK de Cove (`import cove`), polo que funcionan alí onde funcione `import cove`. Cando Pythonista pode facer algo que Cove non pode, a función lanza `NotImplementedError` e indica que usar no seu lugar. Nunca finxe que funciona.

## Actívaos

Executa isto unha vez na terminal de Cove:

```sh
python3 -m cove.pythonista
```

A partir dese momento, calquera script de Python poderá facer `import console`, `import dialogs` e o resto. Copia un script de Pythonista no cartafol de Cove e execútao.

O comando engade un pequeno ficheiro, `cove_pythonista.pth`, ao cartafol de paquetes do teu Python. Nun contorno virtual, execútao dentro do contorno. Para volver desactivar os módulos, executa `python3 -m cove.pythonista --remove`.

Para un só script, dúas liñas ao principio fan o mesmo:

```python
import cove.pythonista
cove.pythonista.activate()
```

## As diferenzas principais

- **Python real.** O Python de Cove é CPython con pip e unha terminal. O teu script pode usar calquera paquete xunto cos módulos de Pythonista.
- **Sen `ui` e sen o `scene` de Pythonista.** O módulo `ui` de Pythonista e a súa API `scene` non están en Cove. Usa `dialogs` e `console` para os diálogos, ou mostra a túa propia páxina web con [ui.showWebPage](reference/ui.md#ui.showWebPage). Importar `ui` ou `scene` lanza `ImportError` cunha breve indicación.
- **Cancelar funciona igual ca en Pythonista.** O botón Cancelar dunha alerta (`console.alert`, `input_alert` ...) lanza `KeyboardInterrupt`. Un diálogo cancelado (`list_dialog`, `form_dialog`, `date_dialog` ...) devolve `None`.
- **As imaxes son imaxes PIL.** As funcións que devolven unha imaxe dan unha imaxe PIL, coma en Pythonista, sempre que Pillow estea dispoñible (Cove Python inclúe Pillow de serie; nun contorno sen Pillow devolven os bytes do ficheiro).
- **Un son á vez.** Cove ten un único reprodutor. Un son novo substitúe o que se está reproducindo.
- **Os teus propios módulos van primeiro.** Python busca os nomes de Pythonista ao final, despois de todo o demais. Se instalas un paquete con pip que teña o mesmo nome (por exemplo `keyboard` ou `sound`), ou gardas un ficheiro como `sound.py` xunto ao teu script, Python usa o teu.

## Cada módulo

| Pythonista | Funciona en Cove | Non funciona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` cun índice superior a 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` non fan nada | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` e as alertas de `console` | `tint_color` e `icon` dos campos de formulario (ignóranse) |
| `notification` | `schedule` cun atraso, un disparador de data, repeticións (cada hora, diaria, semanal, mensual), unha ligazón, botóns e unha imaxe; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | disparadores de localización, botóns cun campo de texto, unha ligazón distinta por botón, sons personalizados (reprodúcese o son predeterminado) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | outros álbums, editar, ocultar, marcar como favorita ou eliminar fotos, `get_ui_image`, metadatos. `get_assets` e os álbums conteñen as 100 fotos máis recentes |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; acéptanse `start_updates` e `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; acéptanse `start_updates` e `stop_updates` | cada lectura tarda aproximadamente unha décima de segundo |
| `sound` | `play_effect` cun ficheiro de son, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` cunha duración | os sons integrados de Pythonista (`'arcade:Coin_1'`), `pitch` e `pan` (ignóranse), deter unha gravación antes de tempo, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nomes, organización, posto, teléfonos, correos electrónicos, enderezos web e aniversarios | notas, imaxes, cambiar enderezos (pódense ler), nomes fonéticos, prefixos e sufixos, nomes relacionados, perfís sociais, crear ou cambiar grupos |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` con `save()`, `delete_reminder`, un `Alarm` cunha data | crear, renomear ou eliminar listas, alarmas de localización, máis dunha alarma |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` abre Safari | o navegador integrado de Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | importalos indica que usar no seu lugar |

## Alertas e diálogos

Este script de Pythonista funciona en Cove sen cambios:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Tocar Cancelar en `input_alert` lanza `KeyboardInterrupt` e detén o script. Pechar `list_dialog` devolve `None`.

O mesmo co SDK de Cove, onde Cancelar nunca detén o script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` e `edit_list_dialog` mostran unha pequena páxina web nunha folla. O botón Feito devolve os valores e pechar a folla devolve `None`.

## Fotos e cámara

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` e `photos.pick_image()` usan o selector de fotos do sistema, que non precisa permiso. `get_assets()` e `get_screenshots_album()` piden acceso á fototeca a primeira vez. Os seus recursos son copias en `~/Cove SDK/Photos`, polo que podes lelos, pero non editalos nin eliminalos na fototeca.

As fotos máis recentes da fototeca adoitan estar en formato HEIC, e Pillow non pode abrir HEIC. Nese caso, `Asset.get_image()` indícao. As imaxes de `pick_image()`, `pick_asset()` e `capture_image()` son JPEG.

## Son e voz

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

`Recorder.record()` precisa unha duración en segundos en Cove, e a gravación dura ese tempo: chamar a `stop()` antes de rematar lanza `NotImplementedError`. `recorder.wait()` é un engadido de Cove: agarda ata que se garde o ficheiro.

`play_effect()` reproduce un ficheiro de son, como un `.wav`, `.mp3` ou `.m4a` que poñas xunto ao teu script. Os sons integrados de Pythonista non están en Cove.

## Notificacións

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Unha ligazón como `pythonista3://Scripts/log.py?action=run&args=morning` convértese nunha notificación que executa `Scripts/log.py` en Cove cando se toca. A ruta tómase desde o cartafol de Cove. Calquera outra ligazón ábrese tal cal.

## Chaveiro, contactos e recordatorios

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

O módulo `keychain` garda os seus contrasinais xunto aos que os teus scripts gardan con [data.keychain.set](reference/data.md#data.keychain.set). `contacts` e `reminders` piden acceso a primeira vez, coma en Pythonista. En Cove, os identificadores de contacto son texto, non números.

## Datos persoais desde a terminal

A primeira vez que un programa na terminal le o portapapeis, o chaveiro ou outros datos persoais, Cove pregúntache unha vez se os programas da terminal poden facelo (consulta [Conceptos](concepts.md)).

## Pasar ao SDK de Cove

Os módulos de Pythonista son un xeito rápido de traer scripts antigos. Para scripts novos, o módulo `cove` pode facer máis: calendarios, widgets, Actividades en directo, Atallos, o modelo no dispositivo, tempo, mapas, Saúde, NFC e moito máis. Comeza por [Primeiros pasos](getting-started.md) ou atopa calquera método na [referencia](reference/index.md).
