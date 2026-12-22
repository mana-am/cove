# တည်နေရာ၊ ရာသီဥတုနဲ့ အနီးနားက နေရာများ

`pim.location.getCurrent` က စက်ရဲ့တည်နေရာကို ပြန်ပေးပြီး `pim.location.reverseGeocode` က အဲဒီတည်နေရာကို လိပ်စာအဖြစ် ပြောင်းပေးပါတယ်။ `pim.weather.getCurrent` နဲ့ `pim.weather.getDaily` က အဲဒီနေရာအတွက် Apple Weather အချက်အလက်တွေ ပြန်ပေးပြီး `pim.map.search` က အနီးနားက နေရာတွေကို ရှာပေးပါတယ်။

## ဖန်တီးမယ့်အရာ

Script က «ဟန်ကျိုးမှာ မိုးရွာနေပြီး 12 °C ရှိပါတယ်» လို လက်ရှိအခြေအနေ၊ နောက်သုံးရက်စာ ခန့်မှန်းချက်နဲ့ အနီးဆုံး ကော်ဖီဆိုင်သုံးဆိုင်ကို ပြပေးပါတယ်။ ပြီးရင် ပထမဆိုင်ကို Maps မှာ ဖွင့်မလား မေးပါတယ်။

## လိုအပ်တာများ

- Cove ကို မျက်နှာပြင်မှာ ဖွင့်ထားပါ။ ဖွင့်ထားချိန်မှာပဲ လက်ရှိတည်နေရာကို ဖတ်နိုင်ပါတယ်။
- တည်နေရာသုံးခွင့် လိုပါတယ်။ ပထမဆုံးအကြိမ်မှာ Cove က မေးပါတယ်။
- လိပ်စာ၊ ရာသီဥတုနဲ့ နေရာတွေ ရှာဖို့ ကွန်ရက် လိုပါတယ်။

<a id="in-python"></a>

## Python နဲ့ ရေးထားတဲ့ script

`Scripts/weather.py` အဖြစ် သိမ်းပါ။

```python
from datetime import datetime

import cove

here = cove.pim.location.get_current(accuracy="hundredMeters")
lat, lon = here["latitude"], here["longitude"]

place = cove.pim.location.reverse_geocode(latitude=lat, longitude=lon)
city = place["city"] if place else "your location"

now = cove.pim.weather.get_current(latitude=lat, longitude=lon)
print(f"{now['description']}, {now['temperature']:.0f} °C in {city}")

forecast = cove.pim.weather.get_daily(latitude=lat, longitude=lon, days=3)
for day in forecast["days"]:
    print(f"{datetime.fromisoformat(day['date']).astimezone():%Y-%m-%d}  {day['lowTemperature']:.0f} to {day['highTemperature']:.0f} °C, "
          f"{day['precipitationChance']:.0%} rain")
print("Weather:", now["attribution"]["serviceName"], now["attribution"]["legalPageURL"])

shops = cove.pim.map.search(query="coffee", latitude=lat, longitude=lon, radius=1500, limit=3)
for shop in shops:
    print(f"{shop['name']}  {shop['distance']:.0f} m  {shop['address']}")

if shops and cove.ui.alert(title=shops[0]["name"], message="Open in Maps?", actions=["Open", "Not now"]) == 0:
    cove.pim.map.open(latitude=shops[0]["latitude"], longitude=shops[0]["longitude"], name=shops[0]["name"])
```

- `get_current` က `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ပြန်ပေးပါတယ်။ အနီးစပ်ဆုံးတည်နေရာပဲ ခွင့်ပြုထားရင် `precise` က false ဖြစ်ပါတယ်။
- `accuracy="hundredMeters"` က မူလတန်ဖိုး `best` ထက် မြန်ပြီး မိုးလေဝသအတွက် လုံလောက်ပါတယ်။
- အပူချိန်ကို °C နဲ့၊ လေတိုက်နှုန်းကို km/h နဲ့ ပြန်ပေးပါတယ်။ တခြားယူနစ် လိုရင် ကိုယ်တိုင် ပြောင်းပါ။ အသုံးပြုသူ သတ်မှတ်ထားတဲ့ စနစ်ကို `cove.device.locale.get_all()["measurementSystem"]` ကနေ သိနိုင်ပါတယ်။

<a id="in-node"></a>

## Node နဲ့ ရေးထားတဲ့ script

`Scripts/weather.mjs` အဖြစ် သိမ်းပါ။

```js
import { pim, ui } from 'cove';

const here = await pim.location.getCurrent({ accuracy: 'hundredMeters' });
const { latitude, longitude } = here;

const place = await pim.location.reverseGeocode({ latitude, longitude });
const city = place?.city ?? 'your location';

const now = await pim.weather.getCurrent({ latitude, longitude });
console.log(`${now.description}, ${Math.round(now.temperature)} °C in ${city}`);

const forecast = await pim.weather.getDaily({ latitude, longitude, days: 3 });
for (const day of forecast.days) {
  console.log(`${new Date(day.date).toLocaleDateString('en-CA')}  ${Math.round(day.lowTemperature)} to ${Math.round(day.highTemperature)} °C, ${Math.round(day.precipitationChance * 100)}% rain`);
}
console.log('Weather:', now.attribution.serviceName, now.attribution.legalPageURL);

const shops = await pim.map.search({ query: 'coffee', latitude, longitude, radius: 1500, limit: 3 });
for (const shop of shops) console.log(`${shop.name}  ${Math.round(shop.distance)} m  ${shop.address}`);

if (shops.length && (await ui.alert({ title: shops[0].name, message: 'Open in Maps?', actions: ['Open', 'Not now'] })) === 0) {
  await pim.map.open({ latitude: shops[0].latitude, longitude: shops[0].longitude, name: shops[0].name });
}
```

## စမ်းသုံးခြင်း

Run ကို နှိပ်ပါ သို့မဟုတ် terminal မှာ အောက်က command ကို ရိုက်ပါ။

```sh
python3 Scripts/weather.py
```

ဖွင့်ထားချိန်မှာ သင့်တည်နေရာ သုံးခွင့်ပေးမလား Cove က မေးပါတယ်။ terminal ကနေ `cove call` သုံးတဲ့အခါ terminal ပရိုဂရမ်တွေကို တည်နေရာသုံးခွင့် ပေးမလားဆိုတာလည်း တစ်ကြိမ် မေးပါတယ်။

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## သတ်မှတ်ထားတဲ့နေရာအတွက် မိုးလေဝသ

`latitude` နဲ့ `longitude` ပေးထားရင် ရာသီဥတု ရယူဖို့ စက်ရဲ့တည်နေရာ မလိုပါဘူး။ ဒါကြောင့် widget အချက်အလက်အသစ်တင်တဲ့ script သို့မဟုတ် နောက်ကွယ်မှာ လုပ်ဆောင်တဲ့ shortcut ကလည်း သုံးနိုင်ပါတယ်။ အဲဒီတန်ဖိုးတွေ မပေးရင် စက်ရဲ့ လက်ရှိတည်နေရာကို သုံးတဲ့အတွက် Cove ကို မျက်နှာပြင်မှာ ဖွင့်ထားရပါတယ်။

နေရာတစ်ခုရဲ့ လတ္တီတွဒ်နဲ့ လောင်ဂျီတွဒ်ကို `pim.location.geocode` နဲ့ တစ်ကြိမ် ရှာထားပါ။

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## အချက်အလက်ရင်းမြစ်ကို ပြသခြင်း

Apple က အက်ပ်တွေမှာ ရာသီဥတု အချက်အလက်ရင်းမြစ်ကို ပြဖို့ သတ်မှတ်ထားပါတယ်။ Widget၊ အသိပေးချက်၊ စာမျက်နှာ စသဖြင့် ရာသီဥတု အချက်အလက် ပြတဲ့ နေရာတိုင်းမှာ `attribution.serviceName` ကို ဖော်ပြပြီး `attribution.legalPageURL` ကို လင့်ခ်ချိတ်ပါ။

## လမ်းညွှန်

`pim.map.getDirections` က လမ်းကြောင်း၊ မီတာနဲ့ အကွာအဝေး၊ စက္ကန့်နဲ့ ခရီးကြာချိန်၊ လိုက်ရမယ့် အဆင့်တွေကို ပြန်ပေးပါတယ်။

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` မပေးရင် လက်ရှိတည်နေရာကနေ စတာကြောင့် Cove ကို ဖွင့်ထားရပါမယ်။ အများသုံးယာဉ် လမ်းကြောင်းတွေမှာ အချိန်တွေ ပါတတ်ပြီး လိုက်ရမယ့် အဆင့်တွေ မပါတတ်ပါဘူး။

## ဖြစ်နိုင်တဲ့ ပြဿနာများ

- `needs-foreground`: Cove ကို မျက်နှာပြင်မှာ မဖွင့်ထားချိန် (widget သို့မဟုတ် နောက်ကွယ်က shortcut) မှာ လက်ရှိတည်နေရာ တောင်းထားပါတယ်။ `latitude` နဲ့ `longitude` ကို ပေးပါ။
- `permission-denied`: တည်နေရာသုံးခွင့် ပိတ်ထားပါတယ်။ Settings › Apps › Cove › Location မှာ ဖွင့်ပါ။
- `capability-unavailable`: ဒီဗားရှင်း သို့မဟုတ် ဒီစက်ကနေ မိုးလေဝသဝန်ဆောင်မှုကို ဆက်သွယ်လို့ မရပါဘူး။
- `native-error` သို့မဟုတ် `timeout`: ကွန်ရက်မရှိတာ သို့မဟုတ် Apple ဝန်ဆောင်မှုက အကြောင်းမပြန်တာပါ။ နောက်မှ ထပ်စမ်းပါ။

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ဆက်လုပ်ကြည့်ရန်

- အသင့်သုံးနမူနာကို Cove ရဲ့ Examples ထဲက `cove-sdk` ဖိုင်တွဲမှာ `where_am_i.py` အမည်နဲ့ ရှာနိုင်ပါတယ်။ တည်နေရာ၊ လိပ်စာ၊ အနီးနားက နေရာနဲ့ ရာသီဥတုကို ရယူပြီး တစ်ခုချင်းစီရဲ့ အမှားကို ကိုင်တွယ်ပေးပါတယ်။
- Widget ထဲမှာ အပူချိန်ပြဖို့ [ခလုတ်ပါတဲ့ ရေသောက်မှတ်တမ်း widget](water-widget.md) မှာ အပြင်အဆင်နဲ့ အချက်အလက်အသစ်တင်တဲ့ script သုံးပုံ ကြည့်ပါ။
- [မနက်ခင်း အသိပေးချက်တစ်ခုထဲက တစ်နေ့တာအစီအစဉ်](morning-agenda.md) မှာ ရာသီဥတု ထည့်ပါ။
- တည်နေရာနဲ့ မြေပုံဆိုင်ရာ လုပ်ဆောင်ချက်အားလုံးကို [pim အကိုးအကား](../reference/pim.md#pim.location.getCurrent) မှာ ကြည့်ပါ။
