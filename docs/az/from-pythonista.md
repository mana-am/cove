# Pythonista-dan keçid

Cove-da Pythonista-nın adları və funksiyaları ilə eyni olan modullar mövcuddur: `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` və `keychain`. Bir çox Pythonista skripti Cove-da dəyişiklik edilmədən işləyir.

Bu modullar Cove SDK (`import cove`) üzərində qurulub, ona görə də `import cove` işləyən hər yerdə işləyirlər. Pythonista-nın edə bildiyi bir şeyi Cove edə bilmədikdə, funksiya `NotImplementedError` xətası verir və əvəzində nə istifadə etməli olduğunuzu bildirir. Heç vaxt işləyirmiş kimi davranmır.

## Onları aktivləşdirin

Bunu Cove terminalında bir dəfə icra edin:

```sh
python3 -m cove.pythonista
```

Bundan sonra hər bir Python skripti `import console`, `import dialogs` və digərlərini idxal edə bilər. Pythonista skriptini Cove qovluğuna köçürün və işlədin.

Bu əmr Python-un paketlər qovluğuna kiçik bir `cove_pythonista.pth` faylı əlavə edir. Virtual mühitdəsinizsə, onu mühitin daxilində icra edin. Modulları yenidən söndürmək üçün `python3 -m cove.pythonista --remove` əmrini icra edin.

Tək bir skript üçün yuxarıdakı iki sətir eyni işi görür:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Əsas fərqlər

- **Əsl Python.** Cove-un Python-u pip və terminala malik CPython-dur. Skriptiniz Pythonista modulları ilə yanaşı istənilən paketi istifadə edə bilər.
- **`ui` və Pythonista `scene` yoxdur.** Pythonista-nın `ui` modulu və `scene` API-si Cove-da yoxdur. Dialoqlar üçün `dialogs` və `console` istifadə edin, yaxud [ui.showWebPage](reference/ui.md#ui.showWebPage) ilə öz veb səhifənizi göstərin. `ui` və ya `scene` idxal etmək qısa bir ipucu ilə `ImportError` xətası verir.
- **Ləğv etmə Pythonista-dakı kimi işləyir.** Xəbərdarlıqdakı Ləğv et düyməsi (`console.alert`, `input_alert` ...) `KeyboardInterrupt` xətası verir. Ləğv edilmiş dialoq (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` qaytarır.
- **Şəkillər PIL şəkilləridir.** Şəkil qaytaran funksiyalar, Pillow mövcud olduqda Pythonista-dakı kimi PIL şəkli verir (Cove Python-da Pillow hazır şəkildə daxildir; Pillow olmayan mühitdə isə faylın baytlarını verir).
- **Eyni anda bir səs.** Cove-da bir pleyer var. Yeni səs hazırda səslənən səsi əvəz edir.
- **Öz modullarınız birinci gəlir.** Python, Pythonista-nın adlarını hər şeydən sonra, ən axırda axtarır. Əgər pip ilə eyni adlı paket (məsələn, `keyboard` və ya `sound`) quraşdırsanız, yaxud skriptinizin yanında `sound.py` kimi bir fayl saxlasanız, Python sizinkini istifadə edir.

## Hər bir modul

| Pythonista | Cove-da işləyir | İşləmir |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0-dan böyük indekslə `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` heç nə etmir | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` və `console`-dakı xəbərdarlıqlar | forma sahələrinin `tint_color` və `icon` xüsusiyyətləri (nəzərə alınmır) |
| `notification` | gecikmə, tarix tetikleyicisi, təkrarlar (saatlıq, günlük, həftəlik, aylıq), keçid, düymələr və bir şəkil ilə `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | məkan tetikleyiciləri, mətn sahəsi olan düymələr, hər düymə üçün fərqli keçid, fərdi səslər (standart səs səslənir) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | digər albomlar, şəkilləri redaktə etmək, gizlətmək, sevimlilərə əlavə etmək və ya silmək, `get_ui_image`, metadata. `get_assets` və albomlar ən yeni 100 şəkli saxlayır |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` və `stop_updates` qəbul edilir | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` və `stop_updates` qəbul edilir | hər oxuma təxminən saniyənin onda biri qədər vaxt aparır |
| `sound` | səs faylı ilə `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, uzunluq ilə `Recorder` | Pythonista-nın daxili səsləri (`'arcade:Coin_1'`), `pitch` və `pan` (nəzərə alınmır), qeydi vaxtından əvvəl dayandırmaq, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; adlar, təşkilat, vəzifə, telefonlar, e-poçtlar, veb ünvanlar və doğum günləri | qeydlər, şəkillər, ünvanları dəyişdirmək (oxuna bilər), fonetik adlar, prefikslər və sufikslər, əlaqəli adlar, sosial profillər, qruplar yaratmaq və ya dəyişdirmək |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ilə `Reminder`, `delete_reminder`, tarixi olan bir `Alarm` | siyahılar yaratmaq, adını dəyişmək və ya silmək, məkan xəbərdarlıqları, birdən çox xəbərdarlıq |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari-ni açır | Pythonista-nın daxili brauzeri |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | onları idxal etmək əvəzində nə istifadə etməli olduğunuzu bildirir |

## Xəbərdarlıqlar və dialoqlar

Bu Pythonista skripti Cove-da dəyişiklik edilmədən işləyir:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`-da Ləğv et düyməsinə toxunmaq `KeyboardInterrupt` xətası verir və skripti dayandırır. `list_dialog`-u bağlamaq `None` qaytarır.

Ləğv etmənin skripti heç vaxt dayandırmadığı Cove SDK ilə eyni nümunə:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` və `edit_list_dialog` vərəqdə kiçik bir veb səhifə göstərir. Onun Hazır düyməsi dəyərləri qaytarır, vərəqi bağlamaq isə `None` qaytarır.

## Şəkillər və kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` və `photos.pick_image()` icazə tələb etməyən sistem şəkil seçicisindən istifadə edir. `get_assets()` və `get_screenshots_album()` ilk dəfə şəkil kitabxanasına giriş icazəsi istəyir. Onların resursları `~/Cove SDK/Photos` qovluğundakı nüsxələrdir, buna görə də onları oxuya bilərsiniz, lakin kitabxanada redaktə edə və ya silə bilməzsiniz.

Kitabxanadakı ən yeni şəkillər çox vaxt HEIC formatındadır və Pillow HEIC aça bilmir. `Asset.get_image()` bu halda bunu bildirir. `pick_image()`, `pick_asset()` və `capture_image()`-dən gələn şəkillər JPEG formatındadır.

## Səs və nitq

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

Cove-da `Recorder.record()` saniyələrlə uzunluq tələb edir və qeyd həmin müddət ərzində davam edir: bitməzdən əvvəl `stop()` çağırmaq `NotImplementedError` xətası verir. `recorder.wait()` Cove əlavəsidir: fayl yadda saxlanılana qədər gözləyir.

`play_effect()` skriptinizin yanına qoyduğunuz `.wav`, `.mp3` və ya `.m4a` kimi səs faylını səsləndirir. Pythonista-nın daxili səsləri Cove-da yoxdur.

## Bildirişlər

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` kimi bir keçid, toxunulduqda Cove-da `Scripts/log.py` skriptini işlədən bildirişə çevrilir. Yol Cove qovluğundan götürülür. İstənilən digər keçid olduğu kimi açılır.

## Açar zənciri, kontaktlar və xatırlatmalar

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain modulu şifrələrini skriptlərinizin [data.keychain.set](reference/data.md#data.keychain.set) ilə yadda saxladığı şifrələrin yanında saxlayır. `contacts` və `reminders` Pythonista-dakı kimi ilk dəfə giriş icazəsi istəyir. Cove-da kontakt ID-ləri rəqəm deyil, mətndir.

## Terminaldan şəxsi məlumatlar

Terminaldakı bir proqram ilk dəfə mübadilə buferini, açar zəncirini və ya digər şəxsi məlumatları oxuduqda, Cove sizdən bir dəfə terminal proqramlarının bunu edib-edə bilməyəcəyini soruşur (bax: [Anlayışlar](concepts.md)).

## Cove SDK-ya keçid

Pythonista modulları köhnə skriptləri köçürməyin sürətli yoludur. Yeni skriptlər üçün `cove` modulu daha çoxunu edə bilər: təqvimlər, vidcetlər, Canlı Fəaliyyətlər, Qısa Yollar, cihazdaxili model, hava, xəritələr, Sağlamlıq, NFC və daha çoxu. [Başlanğıc](getting-started.md) bölməsi ilə başlayın və ya istənilən metodu [arayış](reference/index.md) bölməsində tapın.
