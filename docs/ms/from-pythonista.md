# Beralih daripada Pythonista

Cove mempunyai modul dengan nama dan fungsi seperti Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` dan `keychain`. Banyak skrip Pythonista boleh dijalankan dalam Cove tanpa sebarang perubahan.

Modul-modul ini dibina di atas Cove SDK (`import cove`), jadi ia berfungsi di mana-mana sahaja `import cove` berfungsi. Apabila Pythonista boleh melakukan sesuatu yang tidak dapat dilakukan oleh Cove, fungsi tersebut akan mengeluarkan `NotImplementedError` dan memberitahu apa yang perlu digunakan sebagai ganti. Ia tidak akan berpura-pura berfungsi.

## Cara menghidupkannya

Jalankan arahan ini sekali dalam terminal Cove:

```sh
python3 -m cove.pythonista
```

Mulai saat itu, setiap skrip Python boleh menggunakan `import console`, `import dialogs` dan selebihnya. Salin skrip Pythonista ke dalam folder Cove dan jalankannya.

Arahan ini menambah satu fail kecil, `cove_pythonista.pth`, ke dalam folder pakej Python anda. Dalam persekitaran maya, jalankannya di dalam persekitaran tersebut. Untuk mematikannya semula, jalankan `python3 -m cove.pythonista --remove`.

Untuk satu skrip sahaja, dua baris di bahagian atas melakukan perkara yang sama:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Perbezaan utama

- **Python sebenar.** Python dalam Cove ialah CPython dengan pip dan terminal. Skrip anda boleh menggunakan sebarang pakej di samping modul Pythonista.
- **Tiada `ui` dan tiada `scene` Pythonista.** Modul `ui` Pythonista dan API `scene` tiada dalam Cove. Gunakan `dialogs` dan `console` untuk dialog, atau paparkan halaman web anda sendiri dengan [ui.showWebPage](reference/ui.md#ui.showWebPage). Mengimport `ui` atau `scene` akan mengeluarkan `ImportError` dengan petunjuk ringkas.
- **Batal berfungsi seperti dalam Pythonista.** Butang Batal pada amaran (`console.alert`, `input_alert` ...) mengeluarkan `KeyboardInterrupt`. Dialog yang dibatalkan (`list_dialog`, `form_dialog`, `date_dialog` ...) memulangkan `None`.
- **Imej ialah imej PIL.** Fungsi yang memulangkan gambar akan memberikan imej PIL, seperti dalam Pythonista, apabila Pillow tersedia (Cove Python menyertakan Pillow secara terbina dalam; dalam persekitaran tanpa Pillow ia memberikan bait fail).
- **Satu bunyi pada satu masa.** Cove mempunyai satu pemain. Bunyi baharu akan menggantikan bunyi yang sedang dimainkan.
- **Modul anda sendiri didahulukan.** Python mencari nama Pythonista paling akhir, selepas segala-galanya. Jika anda memasang pakej dengan pip yang mempunyai nama yang sama (contohnya `keyboard` atau `sound`), atau menyimpan fail seperti `sound.py` di sebelah skrip anda, Python akan menggunakan fail anda.

## Setiap modul

| Pythonista | Berfungsi dalam Cove | Tidak berfungsi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` dengan indeks melebihi 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` tidak melakukan apa-apa | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, dan amaran daripada `console` | `tint_color` dan `icon` bagi medan borang (diabaikan) |
| `notification` | `schedule` dengan kelewatan, pencetus tarikh, ulangan (setiap jam, harian, mingguan, bulanan), pautan, butang dan satu gambar; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | pencetus lokasi, butang dengan medan teks, pautan berbeza bagi setiap butang, bunyi tersuai (bunyi lalai dimainkan) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | album lain, mengedit, menyembunyikan, menggemari atau memadam foto, `get_ui_image`, metadata. `get_assets` dan album menyimpan 100 foto terbaharu |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` dan `stop_updates` diterima | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` dan `stop_updates` diterima | setiap bacaan mengambil masa kira-kira sepersepuluh saat |
| `sound` | `play_effect` dengan fail bunyi, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` dengan tempoh | bunyi terbina dalam Pythonista (`'arcade:Coin_1'`), `pitch` dan `pan` (diabaikan), menghentikan rakaman lebih awal, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nama, organisasi, pekerjaan, telefon, e-mel, alamat web dan hari lahir | nota, gambar, menukar alamat (ia boleh dibaca), nama fonetik, awalan dan akhiran, nama berkaitan, profil sosial, mencipta atau menukar kumpulan |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` dengan `save()`, `delete_reminder`, satu `Alarm` dengan tarikh | mencipta, menamakan semula atau memadam senarai, penggera lokasi, lebih daripada satu penggera |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` membuka Safari | pelayar terbina dalam Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | mengimportnya akan memberitahu apa yang perlu digunakan sebagai ganti |

## Amaran dan dialog

Skrip Pythonista ini berjalan dalam Cove tanpa perubahan:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Mengetik Batal dalam `input_alert` mengeluarkan `KeyboardInterrupt` dan menghentikan skrip. Menutup `list_dialog` memulangkan `None`.

Perkara yang sama dengan Cove SDK, di mana Batal tidak pernah menghentikan skrip:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` dan `edit_list_dialog` memaparkan halaman web kecil dalam helaian. Butang Selesai memulangkan nilainya, dan menutup helaian memulangkan `None`.

## Foto dan kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` dan `photos.pick_image()` menggunakan pemilih foto sistem, yang tidak memerlukan kebenaran. `get_assets()` dan `get_screenshots_album()` meminta akses kepada pustaka foto pada kali pertama. Asetnya ialah salinan dalam `~/Cove SDK/Photos`, jadi anda boleh membacanya, tetapi tidak boleh mengedit atau memadamkannya dalam pustaka.

Foto terbaharu dalam pustaka selalunya berformat HEIC, dan Pillow tidak boleh membuka HEIC. `Asset.get_image()` akan memaklumkannya. Gambar daripada `pick_image()`, `pick_asset()` dan `capture_image()` ialah JPEG.

## Bunyi dan pertuturan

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

`Recorder.record()` memerlukan tempoh dalam saat dalam Cove, dan rakaman berjalan selama tempoh tersebut: `stop()` sebelum tamat akan mengeluarkan `NotImplementedError`. `recorder.wait()` ialah tambahan Cove: ia menunggu sehingga fail disimpan.

`play_effect()` memainkan fail bunyi, seperti `.wav`, `.mp3` atau `.m4a` yang anda letakkan di sebelah skrip anda. Bunyi terbina dalam Pythonista tiada dalam Cove.

## Pemberitahuan

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Pautan seperti `pythonista3://Scripts/log.py?action=run&args=morning` menjadi pemberitahuan yang menjalankan `Scripts/log.py` dalam Cove apabila ia diketik. Laluan diambil daripada folder Cove. Sebarang pautan lain dibuka seperti sedia ada.

## Keychain, kenalan dan peringatan

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul keychain menyimpan kata laluannya di sebelah kata laluan yang disimpan oleh skrip anda dengan [data.keychain.set](reference/data.md#data.keychain.set). `contacts` dan `reminders` meminta akses pada kali pertama, seperti dalam Pythonista. Dalam Cove, ID kenalan ialah teks, bukan nombor.

## Data peribadi daripada terminal

Kali pertama program dalam terminal membaca papan klip, rantai kunci atau data peribadi lain, Cove akan bertanya sekali sama ada program terminal dibenarkan berbuat demikian (lihat [Konsep](concepts.md)).

## Beralih ke Cove SDK

Modul Pythonista ialah cara pantas untuk membawa masuk skrip lama. Untuk skrip baharu, modul `cove` boleh melakukan lebih banyak lagi: kalendar, widget, Aktiviti Langsung, Pintasan, model pada peranti, cuaca, peta, Kesihatan, NFC dan banyak lagi. Mulakan dengan [Bermula](getting-started.md), atau cari sebarang kaedah dalam [rujukan](reference/index.md).
