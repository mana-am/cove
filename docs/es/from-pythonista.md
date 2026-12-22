# Si vienes de Pythonista

Cove incluye módulos con los mismos nombres y funciones que Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` y `keychain`. Muchos scripts de Pythonista funcionan en Cove sin cambios.

Estos módulos se basan en el SDK de Cove (`import cove`), por lo que funcionan allí donde `import cove` funciona. Cuando Pythonista puede hacer algo que Cove no, la función lanza `NotImplementedError` e indica qué usar en su lugar. Nunca finge que funciona.

## Actívalos

Ejecuta esto una sola vez en la terminal de Cove:

```sh
python3 -m cove.pythonista
```

A partir de entonces, cualquier script de Python podrá hacer `import console`, `import dialogs` y todo lo demás. Copia un script de Pythonista en la carpeta de Cove y ejecútalo.

El comando añade un pequeño archivo, `cove_pythonista.pth`, a la carpeta de paquetes de tu Python. En un entorno virtual, ejecútalo dentro del entorno. Para desactivar los módulos, ejecuta `python3 -m cove.pythonista --remove`.

Para un solo script, bastan dos líneas al principio:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Diferencias principales

- **Python real.** El Python de Cove es CPython con pip y una terminal. Tu script puede usar cualquier paquete junto con los módulos de Pythonista.
- **Sin `ui` ni `scene` de Pythonista.** El módulo `ui` de Pythonista y su API `scene` no están en Cove. Usa `dialogs` y `console` para los diálogos, o muestra tu propia página web con [ui.showWebPage](reference/ui.md#ui.showWebPage). Importar `ui` o `scene` lanza `ImportError` con una breve indicación.
- **Cancelar funciona igual que en Pythonista.** El botón Cancelar de una alerta (`console.alert`, `input_alert`...) lanza `KeyboardInterrupt`. Un diálogo cancelado (`list_dialog`, `form_dialog`, `date_dialog`...) devuelve `None`.
- **Las imágenes son imágenes PIL.** Las funciones que devuelven una imagen entregan una imagen PIL, como en Pythonista, siempre que Pillow esté disponible (Cove Python incluye Pillow de serie; en un entorno sin Pillow devuelven los bytes del archivo).
- **Un sonido a la vez.** Cove tiene un único reproductor. Un sonido nuevo sustituye al que esté sonando.
- **Tus propios módulos van primero.** Python busca los nombres de Pythonista en último lugar, después de todo lo demás. Si instalas con pip un paquete que se llame igual (por ejemplo, `keyboard` o `sound`), o tienes un archivo como `sound.py` junto a tu script, Python usará el tuyo.

## Todos los módulos

| Pythonista | Funciona en Cove | No funciona |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` con un índice mayor que 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` no hacen nada | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, y las alertas de `console` | `tint_color` e `icon` en los campos de formulario (se ignoran) |
| `notification` | `schedule` con retraso, fecha programada, repeticiones (cada hora, diaria, semanal, mensual), un enlace, botones y una imagen; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | activadores por ubicación, botones con campo de texto, un enlace distinto por botón, sonidos personalizados (suena el predeterminado) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | otros álbumes, editar, ocultar, marcar como favorita o eliminar fotos, `get_ui_image`, metadatos. `get_assets` y los álbumes contienen las 100 fotos más recientes |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; se aceptan `start_updates` y `stop_updates` | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; se aceptan `start_updates` y `stop_updates` | cada lectura tarda aproximadamente una décima de segundo |
| `sound` | `play_effect` con un archivo de sonido, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` con una duración | sonidos integrados de Pythonista (`'arcade:Coin_1'`), `pitch` y `pan` (se ignoran), detener una grabación antes de tiempo, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nombres, empresa, puesto, teléfonos, correos, direcciones web y cumpleaños | notas, fotos, modificar direcciones (se pueden leer), nombres fonéticos, prefijos y sufijos, nombres relacionados, perfiles sociales, crear o modificar grupos |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` con `save()`, `delete_reminder`, una `Alarm` con fecha | crear, renombrar o eliminar listas, alarmas por ubicación, más de una alarma |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` abre Safari | el navegador integrado de Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | al importarlos se indica qué usar en su lugar |

## Alertas y diálogos

Este script de Pythonista funciona en Cove sin cambios:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Pulsar Cancelar en `input_alert` lanza `KeyboardInterrupt` y detiene el script. Cerrar `list_dialog` devuelve `None`.

Lo mismo con el SDK de Cove, donde Cancelar nunca detiene el script:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` y `edit_list_dialog` muestran una pequeña página web en una hoja. Su botón Aceptar devuelve los valores y cerrar la hoja devuelve `None`.

## Fotos y cámara

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` y `photos.pick_image()` usan el selector de fotos del sistema, que no necesita permiso. `get_assets()` y `get_screenshots_album()` piden acceso a la fototeca la primera vez. Sus elementos son copias en `~/Cove SDK/Photos`, así que puedes leerlos, pero no editarlos ni eliminarlos en la fototeca.

Las fotos más recientes de la fototeca suelen ser HEIC, y Pillow no puede abrir HEIC. `Asset.get_image()` te avisará de ello. Las imágenes de `pick_image()`, `pick_asset()` y `capture_image()` son JPEG.

## Sonido y voz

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

En Cove, `Recorder.record()` necesita una duración en segundos, y la grabación dura ese tiempo: llamar a `stop()` antes de que termine lanza `NotImplementedError`. `recorder.wait()` es un añadido de Cove: espera hasta que se guarda el archivo.

`play_effect()` reproduce un archivo de sonido, como un `.wav`, `.mp3` o `.m4a` que pongas junto a tu script. Los sonidos integrados de Pythonista no están en Cove.

## Notificaciones

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Un enlace como `pythonista3://Scripts/log.py?action=run&args=morning` se convierte en una notificación que ejecuta `Scripts/log.py` en Cove al tocarla. La ruta se toma desde la carpeta de Cove. Cualquier otro enlace se abre tal cual.

## Llavero, contactos y recordatorios

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

El módulo keychain guarda sus contraseñas junto a las que tus scripts guardan con [data.keychain.set](reference/data.md#data.keychain.set). `contacts` y `reminders` piden acceso la primera vez, como en Pythonista. En Cove, los identificadores de contacto son texto, no números.

## Datos personales desde la terminal

La primera vez que un programa en la terminal lee el portapapeles, el llavero u otros datos personales, Cove te pregunta una vez si los programas de la terminal pueden hacerlo (consulta [Conceptos](concepts.md)).

## Pasar al SDK de Cove

Los módulos de Pythonista son una forma rápida de traer scripts antiguos. Para scripts nuevos, el módulo `cove` ofrece más posibilidades: calendarios, widgets, Actividades en directo, Atajos, el modelo en el dispositivo, el tiempo, mapas, Salud, NFC y mucho más. Empieza por [Primeros pasos](getting-started.md) o busca cualquier método en la [referencia](reference/index.md).
