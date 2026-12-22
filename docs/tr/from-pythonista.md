# Pythonista'dan Geçiş

Cove, Pythonista'nın `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` ve `keychain` modüllerinin adlarına ve işlevlerine sahip modüller içerir. Birçok Pythonista betiği Cove'da hiç değiştirilmeden çalışır.

Bu modüller Cove SDK (`import cove`) üzerine kuruludur; bu nedenle `import cove` komutunun çalıştığı her yerde çalışırlar. Pythonista'nın yapabildiği bir şeyi Cove yapamadığında, ilgili işlev `NotImplementedError` hatası verir ve bunun yerine ne kullanılacağını söyler. Hiçbir zaman çalışıyormuş gibi davranmaz.

## Modülleri etkinleştirme

Cove'un terminalinde şu komutu bir kez çalıştırın:

```sh
python3 -m cove.pythonista
```

Bundan sonra her Python betiği `import console`, `import dialogs` ve diğer modülleri içe aktarabilir. Bir Pythonista betiğini Cove'un klasörüne kopyalayın ve çalıştırın.

Bu komut, Python'ın paketler klasörüne `cove_pythonista.pth` adlı küçük bir dosya ekler. Sanal ortamda (virtual environment) çalışıyorsanız komutu o ortamın içinde çalıştırın. Modülleri tekrar kapatmak için `python3 -m cove.pythonista --remove` komutunu çalıştırın.

Tek bir betik için, dosyanın en üstüne ekleyeceğiniz iki satır da aynı işi görür:

```python
import cove.pythonista
cove.pythonista.activate()
```

## Temel farklar

- **Gerçek Python.** Cove'un Python'ı, pip ve terminal içeren CPython'dır. Betiğiniz Pythonista modüllerinin yanında istediğiniz herhangi bir paketi kullanabilir.
- **`ui` ve Pythonista `scene` modülü yoktur.** Pythonista'nın `ui` modülü ve `scene` API'si Cove'da bulunmaz. İletişim kutuları için `dialogs` ve `console` kullanın veya [ui.showWebPage](reference/ui.md#ui.showWebPage) ile kendi web sayfanızı gösterin. `ui` veya `scene` içe aktarıldığında kısa bir ipucuyla `ImportError` hatası verir.
- **İptal işlemi Pythonista'daki gibi çalışır.** Bir uyarının İptal düğmesi (`console.alert`, `input_alert` ...) `KeyboardInterrupt` hatası verir. İptal edilen bir iletişim kutusu (`list_dialog`, `form_dialog`, `date_dialog` ...) `None` döndürür.
- **Görseller PIL görselleridir.** Bir resim döndüren işlevler, Pillow kullanılabilir olduğunda Pythonista'daki gibi bir PIL görseli verir (Cove Python, Pillow'u hazır olarak içerir; Pillow olmayan bir ortamda dosyanın baytlarını verir).
- **Aynı anda tek bir ses.** Cove'da tek bir oynatıcı vardır. Yeni bir ses, çalmakta olanın yerini alır.
- **Kendi modülleriniz önceliklidir.** Python, Pythonista'nın adlarını her şeyden sonra, en son arar. pip ile aynı ada sahip bir paket yüklerseniz (örneğin `keyboard` veya `sound`) ya da betiğinizin yanında `sound.py` gibi bir dosya bulundurursanız, Python sizinkini kullanır.

## Tüm modüller

| Pythonista | Cove'da çalışanlar | Çalışmayanlar |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | 0'dan büyük bir dizinle `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` hiçbir şey yapmaz | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` ve `console` uyarıları | form alanlarının `tint_color` ve `icon` özellikleri (yok sayılır) |
| `notification` | gecikmeli `schedule`, tarih tetikleyicisi, tekrarlar (saatlik, günlük, haftalık, aylık), bağlantı, düğmeler ve bir resim; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | konum tetikleyicileri, metin alanlı düğmeler, düğme başına farklı bağlantı, özel sesler (varsayılan ses çalar) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | diğer albümler, fotoğrafları düzenleme, gizleme, favorilere ekleme veya silme, `get_ui_image`, meta veriler. `get_assets` ve albümler en yeni 100 fotoğrafı tutar |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` ve `stop_updates` kabul edilir | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` ve `stop_updates` kabul edilir | her okuma yaklaşık saniyenin onda biri kadar sürer |
| `sound` | bir ses dosyasıyla `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, süreli `Recorder` | Pythonista'nın yerleşik sesleri (`'arcade:Coin_1'`), `pitch` ve `pan` (yok sayılır), kaydı erken durdurma, `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; adlar, kurum, unvan, telefonlar, e-postalar, web adresleri ve doğum günleri | notlar, resimler, adresleri değiştirme (okunabilirler), fonetik adlar, ön ekler ve son ekler, ilgili kişiler, sosyal profiller, grup oluşturma veya değiştirme |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ile `Reminder`, `delete_reminder`, tarihli bir `Alarm` | liste oluşturma, yeniden adlandırma veya silme, konum alarmları, birden fazla alarm |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` Safari'yi açar | Pythonista'nın yerleşik tarayıcısı |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | içe aktarıldığında bunun yerine ne kullanılacağını söyler |

## Uyarılar ve iletişim kutuları

Bu Pythonista betiği Cove'da hiç değiştirilmeden çalışır:

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` içinde İptal'e dokunmak `KeyboardInterrupt` hatası verir ve betiği durdurur. `list_dialog` kapatıldığında `None` döndürür.

Aynı işlem, İptal'in betiği hiçbir zaman durdurmadığı Cove SDK ile şöyle yapılır:

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` ve `edit_list_dialog` bir sayfada küçük bir web sayfası gösterir. Bitti düğmesi değerleri döndürür, sayfayı kapatmak ise `None` döndürür.

## Fotoğraflar ve kamera

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` ve `photos.pick_image()` izin gerektirmeyen sistem fotoğraf seçicisini kullanır. `get_assets()` ve `get_screenshots_album()` ilk seferde fotoğraf arşivine erişim izni ister. Öğeleri `~/Cove SDK/Photos` içindeki kopyalardır; bu nedenle bunları okuyabilirsiniz ancak arşivde düzenleyemez veya silemezsiniz.

Arşivdeki en yeni fotoğraflar genellikle HEIC biçimindedir ve Pillow, HEIC açamaz. Bu durumda `Asset.get_image()` bunu belirtir. `pick_image()`, `pick_asset()` ve `capture_image()` işlevlerinden gelen resimler JPEG biçimindedir.

## Ses ve konuşma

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

Cove'da `Recorder.record()` saniye cinsinden bir süre gerektirir ve kayıt bu süre boyunca devam eder: sürenin dolmasından önce `stop()` çağrılması `NotImplementedError` hatası verir. `recorder.wait()` bir Cove eklentisidir: dosya kaydedilene kadar bekler.

`play_effect()`, betiğinizin yanına koyduğunuz `.wav`, `.mp3` veya `.m4a` gibi bir ses dosyasını çalar. Pythonista'nın yerleşik sesleri Cove'da yoktur.

## Bildirimler

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` gibi bir bağlantı, dokunulduğunda Cove'da `Scripts/log.py` betiğini çalıştıran bir bildirime dönüşür. Yol, Cove'un klasöründen alınır. Diğer tüm bağlantılar olduğu gibi açılır.

## Anahtar Zinciri, Kişiler ve Anımsatıcılar

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain modülü, parolalarını betiklerinizin [data.keychain.set](reference/data.md#data.keychain.set) ile kaydettiği parolaların yanında tutar. `contacts` ve `reminders` ilk seferde Pythonista'daki gibi erişim izni ister. Cove'da kişi kimlikleri sayı değil metindir.

## Terminalden kişisel verilere erişim

Terminaldeki bir program panoyu, anahtar zincirini veya diğer kişisel verileri ilk kez okuduğunda, Cove size terminal programlarının bunu yapıp yapamayacağını bir kez sorar (bkz. [Kavramlar](concepts.md)).

## Cove SDK'ya geçiş

Pythonista'nın modülleri eski betikleri taşımanın hızlı bir yoludur. Yeni betikler için `cove` modülü daha fazlasını yapabilir: takvimler, araç takımları, Canlı Etkinlikler, Kestirmeler, aygıt içi model, hava durumu, haritalar, Sağlık, NFC ve daha fazlası. [Başlangıç](getting-started.md) ile başlayın veya [başvuru](reference/index.md) bölümünde istediğiniz yöntemi bulun.
