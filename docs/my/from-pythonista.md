# Pythonista မှ ပြောင်းသုံးခြင်း

Cove တွင် Pythonista ၏ အမည်များနှင့် လုပ်ဆောင်ချက်များအတိုင်း module များ ပါဝင်ပါသည်- `clipboard`, `console`, `dialogs`, `notification`, `photos`, `location`, `motion`, `sound`, `speech`, `contacts`, `reminders` နှင့် `keychain` တို့ ဖြစ်သည်။ Pythonista script အများစုသည် Cove တွင် ပြောင်းလဲစရာမလိုဘဲ run နိုင်ပါသည်။

ဤ module များကို Cove SDK (`import cove`) ပေါ်တွင် တည်ဆောက်ထားသောကြောင့် `import cove` အလုပ်လုပ်သည့် နေရာတိုင်းတွင် အလုပ်လုပ်ပါသည်။ Pythonista က လုပ်နိုင်သော်လည်း Cove က မလုပ်နိုင်သည့်အရာ ဖြစ်ပါက `NotImplementedError` ပြပြီး အစားထိုးသုံးရမည့်အရာကို ပြောပြပါမည်။ အလုပ်လုပ်သယောင် ဟန်ဆောင်မည် မဟုတ်ပါ။

## ၎င်းတို့ကို ဖွင့်ခြင်း

Cove ၏ terminal တွင် ဤ command ကို တစ်ကြိမ် run ပါ-

```sh
python3 -m cove.pythonista
```

ထို့နောက် Python script တိုင်းသည် `import console`, `import dialogs` နှင့် ကျန် module များကို ခေါ်သုံးနိုင်ပါပြီ။ Pythonista script တစ်ခုကို Cove ၏ ဖိုဒါထဲသို့ ကူးထည့်ပြီး run ကြည့်ပါ။

ဤ command သည် သင့် Python ၏ packages ဖိုဒါထဲသို့ `cove_pythonista.pth` ဟူသော ဖိုင်ငယ်တစ်ခုကို ထည့်ပေးပါသည်။ virtual environment ထဲတွင်ဆိုပါက ထို environment အတွင်း၌ run ပါ။ module များကို ပြန်ပိတ်လိုပါက `python3 -m cove.pythonista --remove` ကို run ပါ။

script တစ်ခုတည်းအတွက်ဆိုလျှင် ထိပ်ဆုံးတွင် စာကြောင်းနှစ်ကြောင်း ထည့်ရုံဖြင့် အတူတူပင် ဖြစ်သည်-

```python
import cove.pythonista
cove.pythonista.activate()
```

## အဓိက ကွာခြားချက်များ

- **Python အစစ်ဖြစ်ခြင်း။** Cove ၏ Python သည် pip နှင့် terminal ပါဝင်သော CPython ဖြစ်သည်။ သင့် script သည် Pythonista ၏ module များနှင့်အတူ မည်သည့် package ကိုမဆို တွဲသုံးနိုင်သည်။
- **`ui` နှင့် Pythonista `scene` မပါဝင်ပါ။** Pythonista ၏ `ui` module နှင့် ၎င်း၏ `scene` API တို့ Cove တွင် မပါဝင်ပါ။ dialog များအတွက် `dialogs` နှင့် `console` ကို သုံးပါ၊ သို့မဟုတ် [ui.showWebPage](reference/ui.md#ui.showWebPage) ဖြင့် သင့်ကိုယ်ပိုင် web page ကို ပြသပါ။ `ui` သို့မဟုတ် `scene` ကို import လုပ်ပါက အကြံပြုချက်တိုတစ်ခုနှင့်အတူ `ImportError` ပြပါမည်။
- **Cancel သည် Pythonista အတိုင်း အလုပ်လုပ်သည်။** alert တစ်ခု၏ Cancel ခလုတ် (`console.alert`, `input_alert` ...) သည် `KeyboardInterrupt` ကို ဖြစ်စေသည်။ ပယ်ဖျက်လိုက်သော dialog (`list_dialog`, `form_dialog`, `date_dialog` ...) သည် `None` ကို ပြန်ပေးသည်။
- **ပုံများသည် PIL image များဖြစ်သည်။** Pillow ရှိနေသရွေ့ (Cove Python တွင် Pillow ကို အသင့်ထည့်သွင်းထားပြီး ဖြစ်သည်) ပုံပြန်ပေးသော function များသည် Pythonista ကဲ့သို့ပင် PIL image ကို ပေးပါသည် (Pillow မရှိသော environment တွင် ဖိုင်၏ bytes များကို ပေးသည်)။
- **တစ်ကြိမ်လျှင် အသံတစ်ခုသာ။** Cove တွင် player တစ်ခုသာ ရှိသည်။ အသံအသစ်တစ်ခုသည် လက်ရှိဖွင့်နေသော အသံကို အစားထိုးပါမည်။
- **သင့်ကိုယ်ပိုင် module များကို ဦးစားပေးသည်။** Python သည် အခြားအရာအားလုံးပြီးမှသာ Pythonista ၏ အမည်များကို နောက်ဆုံးမှ ရှာဖွေသည်။ အမည်တူ package တစ်ခုကို (ဥပမာ `keyboard` သို့မဟုတ် `sound`) pip ဖြင့် သွင်းထားလျှင် သို့မဟုတ် သင့် script ဘေးတွင် `sound.py` ကဲ့သို့ ဖိုင်တစ်ခု ထားရှိလျှင် Python သည် သင့်ဖိုင်ကိုသာ သုံးပါမည်။

## Module တစ်ခုချင်းစီ

| Pythonista | Cove တွင် အလုပ်လုပ်သည် | အလုပ်မလုပ်ပါ |
| --- | --- | --- |
| `clipboard` | `get`, `set`, `get_image`, `set_image` | index 0 ထက်ကျော်သော `get_image(idx)` |
| `console` | `alert`, `input_alert`, `password_alert`, `login_alert`, `hud_alert`, `clear`, `quicklook`, `open_in`, `show_image`, `secure_input`, `set_idle_timer_disabled`, `write_link`; `set_color`, `set_font`, `hide_output`, `show_activity`, `hide_activity` တို့သည် မည်သည့်အရာမှ မလုပ်ပါ | `is_in_background` |
| `dialogs` | `list_dialog`, `form_dialog`, `text_dialog`, `edit_list_dialog`, `date_dialog`, `time_dialog`, `datetime_dialog`, `duration_dialog`, `share_text`, `share_url`, `share_image`, `pick_document` နှင့် `console` မှ alert များ | form field များ၏ `tint_color` နှင့် `icon` (လျစ်လျူရှုသည်) |
| `notification` | နှောင့်နှေးချိန် (delay)၊ ရက်စွဲ trigger၊ ထပ်ကျော့ခြင်း (နာရီစဉ်၊ နေ့စဉ်၊ အပတ်စဉ်၊ လစဉ်)၊ လင့်ခ်၊ ခလုတ်များနှင့် ပုံတစ်ပုံပါသော `schedule`; `get_scheduled`, `cancel`, `cancel_all`, `remove_delivered`, `remove_all_delivered` | တည်နေရာ trigger များ၊ စာသားကွက်ပါသော ခလုတ်များ၊ ခလုတ်တစ်ခုစီအတွက် မတူညီသော လင့်ခ်များ၊ စိတ်ကြိုက်အသံများ (မူလအသံသာ မြည်သည်) |
| `photos` | `pick_asset`, `pick_image`, `capture_image`, `save_image`, `get_assets`, `get_screenshots_album`, `get_recently_added_album`, `create_image_asset`, `get_image`; `Asset.get_image`, `get_image_data` | အခြား album များ၊ တည်းဖြတ်ခြင်း၊ ဖွက်ခြင်း၊ အကြိုက်ဆုံးမှတ်ခြင်း သို့မဟုတ် ဓာတ်ပုံဖျက်ခြင်း၊ `get_ui_image`, metadata။ `get_assets` နှင့် album များတွင် နောက်ဆုံးရိုက်ထားသော ပုံ ၁၀၀ သာ ပါဝင်သည် |
| `location` | `get_location`, `geocode`, `reverse_geocode`, `is_authorized`; `start_updates` နှင့် `stop_updates` တို့ကို လက်ခံသည် | `render_map_snapshot` |
| `motion` | `get_gravity`, `get_user_acceleration`, `get_attitude`, `get_magnetic_field`; `start_updates` နှင့် `stop_updates` တို့ကို လက်ခံသည် | ဖတ်ရှုမှုတစ်ခုစီသည် တစ်စက္ကန့်၏ ဆယ်ပုံတစ်ပုံခန့် ကြာမြင့်သည် |
| `sound` | အသံဖိုင်ပါသော `play_effect`, `stop_effect`, `stop_all_effects`, `set_volume`, `Player`, အချိန်အတိုင်းအတာပါသော `Recorder` | Pythonista ၏ မူလအသံများ (`'arcade:Coin_1'`)၊ `pitch` နှင့် `pan` (လျစ်လျူရှုသည်)၊ အသံသွင်းနေစဉ် စောစီးစွာ ရပ်ခြင်း၊ `Recorder.pause`, `meters`, `MIDIPlayer` |
| `speech` | `say`, `stop`, `is_speaking`, `recognize`, `get_synthesis_languages`, `get_recognition_languages` | |
| `contacts` | `get_all_people`, `find`, `get_person`, `add_person`, `remove_person`, `save`, `revert`, `get_all_groups`, `get_group`, `Group.get_members`; အမည်များ၊ အဖွဲ့အစည်း၊ အလုပ်အကိုင်၊ ဖုန်းများ၊ အီးမေးလ်များ၊ ဝဘ်လိပ်စာများနှင့် မွေးနေ့များ | မှတ်စုများ၊ ပုံများ၊ လိပ်စာများ ပြောင်းလဲခြင်း (ဖတ်ရှု၍တော့ ရသည်)၊ အသံထွက်အမည်များ၊ ရှေ့ဆက်နှင့် နောက်ဆက်များ၊ ဆက်စပ်အမည်များ၊ လူမှုကွန်ရက် ပရိုဖိုင်များ၊ အဖွဲ့များ ဖန်တီးခြင်း သို့မဟုတ် ပြောင်းလဲခြင်း |
| `reminders` | `get_reminders`, `get_all_calendars`, `get_default_calendar`, `get_calendar`, `save()` ပါသော `Reminder`, `delete_reminder`, ရက်စွဲပါသော `Alarm` တစ်ခု | စာရင်းများ ဖန်တီးခြင်း၊ အမည်ပြောင်းခြင်း သို့မဟုတ် ဖျက်ခြင်း၊ တည်နေရာ alarm များ၊ alarm တစ်ခုထက်ပိုခြင်း |
| `keychain` | `get_password`, `set_password`, `delete_password`, `get_services`, `reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)` သည် Safari ကို ဖွင့်ပေးသည် | Pythonista ၏ built-in browser |
| `ui`, `scene`, `objc_util`, `appex`, `editor`, `keyboard`, `canvas`, `cb` | | ၎င်းတို့ကို import လုပ်ပါက အစားထိုးသုံးရမည့်အရာကို ပြောပြပါမည် |

## Alert များနှင့် dialog များ

ဤ Pythonista script သည် Cove တွင် ပြောင်းလဲစရာမလိုဘဲ run နိုင်သည်-

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert` တွင် Cancel ကို နှိပ်ပါက `KeyboardInterrupt` ဖြစ်ပေါ်ပြီး script ရပ်သွားပါမည်။ `list_dialog` ကို ပိတ်လိုက်ပါက `None` ပြန်ပေးပါမည်။

Cancel နှိပ်သော်လည်း script ဘယ်တော့မှ မရပ်သည့် Cove SDK ဖြင့် အလားတူ ရေးသားပုံမှာ-

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`, `text_dialog` နှင့် `edit_list_dialog` တို့သည် sheet တစ်ခုထဲတွင် web page ငယ်တစ်ခုကို ပြသသည်။ ၎င်း၏ Done ခလုတ်က တန်ဖိုးများကို ပြန်ပေးပြီး sheet ကို ပိတ်လိုက်ပါက `None` ပြန်ပေးသည်။

## ဓာတ်ပုံများနှင့် ကင်မရာ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()` နှင့် `photos.pick_image()` တို့သည် ခွင့်ပြုချက်မလိုအပ်သည့် စနစ်၏ ဓာတ်ပုံရွေးချယ်ကိရိယာကို အသုံးပြုသည်။ `get_assets()` နှင့် `get_screenshots_album()` တို့သည် ပထမဆုံးအကြိမ်တွင် ဓာတ်ပုံစာကြည့်တိုက်သို့ ဝင်ရောက်ခွင့် တောင်းခံပါမည်။ ၎င်းတို့၏ asset များသည် `~/Cove SDK/Photos` ထဲမှ မိတ္တူများ ဖြစ်သောကြောင့် ဖတ်ရှုနိုင်သော်လည်း စာကြည့်တိုက်ထဲတွင် တည်းဖြတ်ခြင်း သို့မဟုတ် ဖျက်ခြင်း မပြုလုပ်နိုင်ပါ။

စာကြည့်တိုက်ထဲမှ နောက်ဆုံးရိုက်ထားသော ဓာတ်ပုံများသည် HEIC ဖိုင်များ ဖြစ်လေ့ရှိပြီး Pillow သည် HEIC ကို ဖွင့်၍မရပါ။ ထိုအခါ `Asset.get_image()` က ထိုအကြောင်းကို ပြောပြပါမည်။ `pick_image()`, `pick_asset()` နှင့် `capture_image()` တို့မှ ရသော ပုံများမှာ JPEG ဖြစ်သည်။

## အသံနှင့် စကားပြော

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

`Recorder.record()` သည် Cove တွင် စက္ကန့်ဖြင့် အချိန်အတိုင်းအတာတစ်ခု လိုအပ်ပြီး အသံသွင်းခြင်းသည် ထိုအချိန်အတိုင်း ကြာမြင့်ပါမည်- အချိန်မပြည့်မီ `stop()` ခေါ်ပါက `NotImplementedError` ပြပါမည်။ `recorder.wait()` သည် Cove မှ ထပ်ပေါင်းထည့်ထားသော လုပ်ဆောင်ချက်ဖြစ်ပြီး ဖိုင်သိမ်းဆည်းပြီးသည်အထိ စောင့်ဆိုင်းပေးပါသည်။

`play_effect()` သည် သင့် script ဘေးတွင် ထားရှိသော `.wav`, `.mp3` သို့မဟုတ် `.m4a` ကဲ့သို့သော အသံဖိုင်ကို ဖွင့်ပေးသည်။ Pythonista ၏ မူလအသံများ Cove တွင် မပါဝင်ပါ။

## အသိပေးချက်များ (Notifications)

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning` ကဲ့သို့သော လင့်ခ်တစ်ခုကို နှိပ်လိုက်သောအခါ Cove တွင် `Scripts/log.py` ကို run ပေးသည့် အသိပေးချက်တစ်ခု ဖြစ်လာပါမည်။ လမ်းကြောင်းကို Cove ၏ ဖိုဒါမှ ယူပါသည်။ အခြားမည်သည့် လင့်ခ်မဆို မူလအတိုင်း ပွင့်သွားပါမည်။

## Keychain, contacts နှင့် reminders

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

keychain module သည် ၎င်း၏ စကားဝှက်များကို သင့် script များက [data.keychain.set](reference/data.md#data.keychain.set) ဖြင့် သိမ်းဆည်းထားသော စကားဝှက်များဘေးတွင် သိမ်းဆည်းထားသည်။ `contacts` နှင့် `reminders` တို့သည် Pythonista ကဲ့သို့ပင် ပထမဆုံးအကြိမ်တွင် ဝင်ရောက်ခွင့် တောင်းခံပါမည်။ Cove တွင် contact id များသည် ဂဏန်းများမဟုတ်ဘဲ စာသားများ ဖြစ်သည်။

## Terminal မှ ကိုယ်ရေးကိုယ်တာ အချက်အလက်များ

terminal ထဲရှိ ပရိုဂရမ်တစ်ခုက clipboard, keychain သို့မဟုတ် အခြား ကိုယ်ရေးကိုယ်တာ အချက်အလက်များကို ပထမဆုံးအကြိမ် ဖတ်ရှုသည့်အခါ terminal ပရိုဂရမ်များကို ထိုသို့ပြုလုပ်ခွင့် ပေးမပေး Cove က သင့်အား တစ်ကြိမ် မေးမြန်းပါမည် ([အခြေခံသဘောတရားများ](concepts.md) တွင် ကြည့်ပါ)။

## Cove SDK သို့ ဆက်လက်ကူးပြောင်းခြင်း

Pythonista ၏ module များသည် script အဟောင်းများကို ယူဆောင်လာရန် မြန်ဆန်သော နည်းလမ်းတစ်ခု ဖြစ်သည်။ script အသစ်များအတွက်မူ `cove` module သည် ပြက္ခဒိန်များ၊ widget များ၊ Live Activities, Shortcuts, စက်တွင်းမော်ဒယ်၊ မိုးလေဝသ၊ မြေပုံများ၊ Health, NFC နှင့် အခြားအရာများစွာကို ပိုမိုလုပ်ဆောင်နိုင်ပါသည်။ [စတင်အသုံးပြုခြင်း](getting-started.md) ဖြင့် စတင်ပါ၊ သို့မဟုတ် [အညွှန်း](reference/index.md) တွင် မည်သည့် method ကိုမဆို ရှာဖွေပါ။
