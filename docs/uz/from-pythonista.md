# Pythonista’dan o‘tish

Cove’da Pythonista’dagi nom va funksiyalarga ega modullar mavjud: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` va `keychain`. Ko‘plab Pythonista skriptlari Cove’da o‘zgartirishsiz ishlaydi.

Bu modullar Cove SDK (`import cove`) asosida qurilgan, shuning uchun ular `import cove` ishlaydigan har qanday joyda ishlaydi. Agar Pythonista qila oladigan biror ishni Cove bajara olmasa, funksiya `NotImplementedError` xatosini chiqaradi va uning o‘rniga nimadan foydalanish kerakligini aytadi. U hech qachon ishlayotgandek ko‘rinish bermaydi.

## Ularni yoqish

Cove terminalida bir marta quyidagini ishga tushiring:

```sh
python3 -m cove.pythonista
```

Shundan so‘ng har bir Python skripti `import console`, `import dialogs` va boshqalarni ishlata oladi. Pythonista skriptini Cove jildiga nusxalang va ishga tushiring.

Buyruq Python’ning paketlar jildiga `cove_pythonista.pth` nomli kichik faylni qo‘shadi. Virtual muhitda uni muhit ichida ishga tushiring. Modullarni yana o‘chirish uchun `python3 -m cove.pythonista --remove` buyrug‘ini bajaring.

Bitta skript uchun yuqoridagi ikki qator ham xuddi shunday ishlaydi:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Asosiy farqlar

- **Haqiqiy Python.** Cove’dagi Python — bu pip va terminalga ega CPython. Skriptingiz Pythonista modullari bilan birga istalgan paketdan foydalanishi mumkin.
- **`ui` va Pythonista `scene` mavjud emas.** Pythonista’ning `ui` moduli va uning `scene` API’si Cove’da yo‘q. Muloqot oynalari uchun `dialogs` va `console`’dan foydalaning yoki [ui.showWebPage](reference/ui.md#ui.showWebPage) yordamida o‘z veb-sahifangizni ko‘rsating. `ui` yoki `scene`’ni import qilish qisqa maslahat bilan `ImportError` xatosini chiqaradi.
- **Bekor qilish Pythonista’dagidek ishlaydi.** Ogohlantirishdagi Cancel tugmasi (`console.alert`, `input_alert` ...) `KeyboardInterrupt` xatosini chiqaradi. Bekor qilingan muloqot oynasi (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` qaytaradi.
- **Tasvirlar — PIL tasvirlari.** Rasm qaytaruvchi funksiyalar, Pythonista’da bo‘lgani kabi, Pillow mavjud bo‘lganda PIL tasvirini beradi (Cove Python’da Pillow standart tarzda kiritilgan; Pillow bo‘lmagan muhitda ular fayl baytlarini beradi).
- **Bir vaqtda bitta tovush.** Cove’da bitta pleyer bor. Yangi tovush ijro etilayotganini almashtiradi.
- **O‘z modullaringiz birinchi o‘rinda turadi.** Python boshqa hamma narsadan keyin eng oxirida Pythonista nomlarini qidiradi. Agar pip orqali xuddi shu nomdagi paketni (masalan, `keyboard` yoki `sound`) o‘rnatsangiz yoxud skriptingiz yonida `sound.py` kabi faylni saqlasangiz, Python siznikidan foydalanadi.

## Har bir modul

| Pythonista | Cove’da ishlaydi | Ishlamaydi |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | indeksi 0 dan katta bo‘lgan `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` hech narsa qilmaydi | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` va `console`’dagi ogohlantirishlar | forma maydonlarining `tint_color` va `icon` xususiyatlari (e’tiborsiz qoldiriladi) |
| `notification` | kechikish, sana triggeri, takrorlanishlar (soatlik, kunlik, haftalik, oylik), havola, tugmalar va bitta rasm bilan `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | joylashuv triggerlari, matn maydonli tugmalar, har bir tugma uchun alohida havola, maxsus tovushlar (standart tovush chalinadi) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | boshqa albomlar, tahrirlash, yashirish, sevimlilarga qo‘shish yoki suratlarni o‘chirish, `get_ui_image`, metama’lumotlar. `get_assets` va albomlar eng yangi 100 ta suratni saqlaydi |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` va `stop_updates` qabul qilinadi | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` va `stop_updates` qabul qilinadi | har bir o‘qish taxminan soniyaning o‘ndan bir qismini oladi |
| `sound` | tovush fayli bilan `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, uzunlikka ega `Recorder` | Pythonista’ning o‘rnatilgan tovushlari (`'arcade:Coin_1'`), `pitch` va `pan` (e’tiborsiz qoldiriladi), yozuvni vaqtidan oldin to‘xtatish, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; ismlar, tashkilot, lavozim, telefonlar, elektron pochtalar, veb-manzillar va tug‘ilgan kunlar | qaydlar, rasmlar, manzillarni o‘zgartirish (ularni o‘qish mumkin), fonetik ismlar, prefikslar va suffikslar, bog‘liq ismlar, ijtimoiy profillar, guruhlar yaratish yoki o‘zgartirish |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` bilan `Reminder`, `delete_reminder`, sanali bitta `Alarm` | ro‘yxatlarni yaratish, nomini o‘zgartirish yoki o‘chirish, joylashuv budilniklari, bittadan ortiq budilnik |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari’ni ochadi | Pythonista’ning o‘rnatilgan brauzeri |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ularni import qilish o‘rniga nimadan foydalanish kerakligini aytadi |

## Ogohlantirishlar va muloqot oynalari

Ushbu Pythonista skripti Cove’da o‘zgartirishsiz ishlaydi:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`’da Cancel tugmasini bosish `KeyboardInterrupt` xatosini chiqaradi va skriptni to‘xtatadi. `list_dialog`’ni yopish `None` qaytaradi.

Cove SDK bilan ham xuddi shunday, bunda Cancel skriptni hech qachon to‘xtatmaydi:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` va `edit_list_dialog` varaqda kichik veb-sahifani ko‘rsatadi. Uning Done tugmasi qiymatlarni qaytaradi, varaqni yopish esa `None` qaytaradi.

## Suratlar va kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` va `photos.pick_image()` tizim surat tanlagichidan foydalanadi, buning uchun ruxsat talab qilinmaydi. `get_assets()` va `get_screenshots_album()` birinchi marta suratlar kutubxonasiga kirish huquqini so‘raydi. Ularning obyektlari `~/Cove SDK/Photos` jildidagi nusxalardir, shuning uchun ularni o‘qishingiz mumkin, lekin kutubxonada tahrirlay olmaysiz yoki o‘chira olmaysiz.

Kutubxonadagi eng yangi suratlar ko‘pincha HEIC formatida bo‘ladi va Pillow HEIC fayllarini ocha olmaydi. Bunday holda `Asset.get_image()` bu haqda xabar beradi. `pick_image()`, `pick_asset()` va `capture_image()` funksiyalaridan olingan rasmlar JPEG formatida bo‘ladi.

## Tovush va nutq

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

Cove’da `Recorder.record()` soniyalarda uzunlikni talab qiladi va yozish shuncha vaqt davom etadi: tugashidan oldin `stop()` chaqirish `NotImplementedError` xatosini chiqaradi. `recorder.wait()` — bu Cove qo‘shimchasi: u fayl saqlangunicha kutadi.

`play_effect()` skriptingiz yoniga qo‘yilgan `.wav`, `.mp3` yoki `.m4a` kabi tovush faylini ijro etadi. Pythonista’ning o‘rnatilgan tovushlari Cove’da mavjud emas.

## Bildirishnomalar

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` kabi havola bosilganda Cove’da `Scripts/log.py` faylini ishga tushiradigan bildirishnomaga aylanadi. Yo‘l Cove jildidan olinadi. Boshqa har qanday havola o‘z holicha ochiladi.

## Keychain, kontaktlar va eslatmalar

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

Keychain moduli o‘z parollarini skriptlaringiz [data.keychain.set](reference/data.md#data.keychain.set) yordamida saqlaydigan parollar yonida saqlaydi. `contacts` va `reminders` Pythonista’dagidek birinchi marta kirish huquqini so‘raydi. Cove’da kontakt identifikatorlari raqam emas, balki matndir.

## Terminaldan shaxsiy ma’lumotlar

Terminaldagi dastur birinchi marta almashuv buferini, keychain’ni yoki boshqa shaxsiy ma’lumotlarni o‘qiganda, Cove sizdan terminal dasturlari buni qilishi mumkinmi yoki yo‘qligini bir marta so‘raydi ([Tushunchalar](concepts.md) bo‘limiga qarang).

## Cove SDK’ga o‘tish

Pythonista modullari eski skriptlarni ko‘chirishning tezkor usulidir. Yangi skriptlar uchun `cove` moduli ko‘proq imkoniyatlarga ega: taqvimlar, vidjetlar, Live Activities, Shortcuts, qurilmadagi model, ob-havo, xaritalar, Health, NFC va boshqalar. [Ishni boshlash](getting-started.md) bo‘limidan boshlang yoki [ma’lumotnomadan](reference/index.md) istalgan metodni toping.
