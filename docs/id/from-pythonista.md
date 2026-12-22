# Beralih dari Pythonista

Cove memiliki modul dengan nama dan fungsi seperti di Pythonista: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders`, dan `keychain`. Banyak skrip Pythonista dapat berjalan di Cove tanpa diubah.

Modul-modul ini dibangun di atas Cove SDK (`import cove`), sehingga berfungsi di mana pun `import cove` dapat berjalan. Jika Pythonista bisa melakukan sesuatu yang tidak bisa dilakukan Cove, fungsinya akan memunculkan `NotImplementedError` dan memberi tahu apa yang harus digunakan sebagai gantinya. Modul ini tidak pernah berpura-pura berfungsi.

## Mengaktifkannya

Jalankan perintah ini sekali di terminal Cove:

```sh
python3 -m cove.pythonista
```

Setelah itu, setiap skrip Python dapat menjalankan `import console`, `import dialogs`, dan lainnya. Salin skrip Pythonista ke folder Cove lalu jalankan.

Perintah ini menambahkan file kecil, `cove_pythonista.pth`, ke folder paket Python Anda. Di lingkungan virtual, jalankan perintah tersebut di dalam lingkungan tersebut. Untuk menonaktifkan modul lagi, jalankan `python3 -m cove.pythonista --remove`.

Untuk satu skrip saja, dua baris di bagian atas melakukan hal yang sama:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Perbedaan utama

- **Python asli.** Python di Cove adalah CPython dengan pip dan terminal. Skrip Anda dapat menggunakan paket apa pun bersama modul Pythonista.
- **Tidak ada `ui` dan tidak ada `scene` Pythonista.** Modul `ui` Pythonista dan API `scene`-nya tidak ada di Cove. Gunakan `dialogs` dan `console` untuk dialog, atau tampilkan halaman web Anda sendiri dengan [ui.showWebPage](reference/ui.md#ui.showWebPage). Mengimpor `ui` atau `scene` akan memunculkan `ImportError` dengan petunjuk singkat.
- **Batal berfungsi seperti di Pythonista.** Tombol Batal pada peringatan (`console.alert`, `input_alert` ...) memunculkan `KeyboardInterrupt`. Dialog yang dibatalkan (`list_dialog`, `form_dialog`, `date_dialog` ...) mengembalikan `None`.
- **Gambar adalah gambar PIL.** Fungsi yang mengembalikan gambar akan memberikan gambar PIL, seperti di Pythonista, kapan pun Pillow tersedia (Cove Python sudah menyertakan Pillow secara bawaan; di lingkungan tanpa Pillow, fungsi ini memberikan byte file).
- **Satu suara dalam satu waktu.** Cove memiliki satu pemutar. Suara baru menggantikan suara yang sedang diputar.
- **Modul Anda sendiri didahulukan.** Python mencari nama-nama Pythonista paling akhir, setelah yang lainnya. Jika Anda menginstal paket dengan pip yang memiliki nama sama (misalnya `keyboard` atau `sound`), atau menyimpan file seperti `sound.py` di sebelah skrip Anda, Python akan menggunakan milik Anda.

## Setiap modul

| Pythonista | Berfungsi di Cove | Tidak berfungsi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | `get_image(idx)` dengan indeks di atas 0 |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` tidak melakukan apa pun | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document`, serta peringatan dari `console` | `tint_color` dan `icon` pada bidang formulir (diabaikan) |
| `notification` | `schedule` dengan jeda, pemicu tanggal, pengulangan (per jam, harian, mingguan, bulanan), tautan, tombol, dan satu gambar; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | pemicu lokasi, tombol dengan kolom teks, tautan berbeda per tombol, suara kustom (suara bawaan yang diputar) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | album lain, mengedit, menyembunyikan, memfavoritkan, atau menghapus foto, `get_ui_image`, metadata. `get_assets` dan album menyimpan 100 foto terbaru |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` dan `stop_updates` diterima | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` dan `stop_updates` diterima | setiap pembacaan memakan waktu sekitar sepersepuluh detik |
| `sound` | `play_effect` dengan file suara, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, `Recorder` dengan durasi | suara bawaan Pythonista (`'arcade:Coin_1'`), `pitch` dan `pan` (diabaikan), menghentikan rekaman lebih awal, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; nama, organisasi, pekerjaan, telepon, email, alamat web, dan ulang tahun | catatan, gambar, mengubah alamat (bisa dibaca), nama fonetik, awalan dan akhiran, nama terkait, profil sosial, membuat atau mengubah grup |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `Reminder` dengan `save()`, `delete_reminder`, satu `Alarm` dengan tanggal | membuat, mengganti nama, atau menghapus daftar, alarm lokasi, lebih dari satu alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` membuka Safari | browser bawaan Pythonista |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | mengimpornya akan memberi tahu apa yang harus digunakan sebagai gantinya |

## Peringatan dan dialog

Skrip Pythonista ini berjalan di Cove tanpa diubah:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

Mengetuk Batal di `input_alert` memunculkan `KeyboardInterrupt` dan menghentikan skrip. Menutup `list_dialog` mengembalikan `None`.

Hal yang sama dengan Cove SDK, di mana Batal tidak pernah menghentikan skrip:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog`, dan `edit_list_dialog` menampilkan halaman web kecil dalam sebuah lembar. Tombol Selesai-nya mengembalikan nilai, dan menutup lembar tersebut mengembalikan `None`.

## Foto dan kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` dan `photos.pick_image()` menggunakan pemilih foto sistem, yang tidak memerlukan izin. `get_assets()` dan `get_screenshots_album()` meminta akses ke perpustakaan foto pada kali pertama. Asetnya adalah salinan di `~/Cove SDK/Photos`, sehingga Anda dapat membacanya, tetapi tidak dapat mengedit atau menghapusnya di perpustakaan.

Foto terbaru di perpustakaan sering kali berformat HEIC, dan Pillow tidak dapat membuka HEIC. `Asset.get_image()` kemudian akan memberi tahu hal tersebut. Gambar dari `pick_image()`, `pick_asset()`, dan `capture_image()` berformat JPEG.

## Suara dan ucapan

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

`Recorder.record()` memerlukan durasi dalam detik di Cove, dan rekaman berlangsung selama itu: `stop()` sebelum selesai akan memunculkan `NotImplementedError`. `recorder.wait()` adalah tambahan Cove: ia menunggu hingga file disimpan.

`play_effect()` memutar file suara, seperti `.wav`, `.mp3`, atau `.m4a` yang Anda letakkan di sebelah skrip Anda. Suara bawaan Pythonista tidak ada di Cove.

## Notifikasi

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

Tautan seperti `pythonista3://Scripts/log.py?action=run&args=morning` menjadi notifikasi yang menjalankan `Scripts/log.py` di Cove saat diketuk. Jalurnya diambil dari folder Cove. Tautan lain dibuka apa adanya.

## Rantai Kunci, kontak, dan pengingat

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Modul keychain menyimpan kata sandinya di sebelah kata sandi yang disimpan skrip Anda dengan [data.keychain.set](reference/data.md#data.keychain.set). `contacts` dan `reminders` meminta akses pada kali pertama, seperti di Pythonista. Di Cove, id kontak berupa teks, bukan angka.

## Data pribadi dari terminal

Pertama kali program di terminal membaca papan klip, rantai kunci, atau data pribadi lainnya, Cove menanyakan sekali apakah program terminal boleh melakukannya (lihat [Konsep](concepts.md)).

## Beralih ke Cove SDK

Modul Pythonista adalah cara cepat untuk memindahkan skrip lama. Untuk skrip baru, modul `cove` dapat melakukan lebih banyak hal: kalender, widget, Aktivitas Langsung, Pintasan, model di perangkat, cuaca, peta, Kesehatan, NFC, dan lainnya. Mulailah dengan [Memulai](getting-started.md), atau temukan metode apa pun di [referensi](reference/index.md).
