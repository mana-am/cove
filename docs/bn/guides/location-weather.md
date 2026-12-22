# লোকেশন, আবহাওয়া ও কাছের জায়গা

`pim.location.getCurrent` ডিভাইসের লোকেশন জানায়, `pim.location.reverseGeocode` তা থেকে ঠিকানা বের করে, `pim.weather.getCurrent` ও `pim.weather.getDaily` সেখানকার Apple Weather-এর তথ্য দেয়, আর `pim.map.search` আশপাশের জায়গা খুঁজে দেয়।

## যা বানাবেন

স্ক্রিপ্টটি “হাংঝৌতে বৃষ্টি, ১২ °C”, পরের তিন দিনের পূর্বাভাস ও সবচেয়ে কাছের তিনটি কফির দোকান দেখাবে। তারপর প্রথম দোকানটি Maps-এ খুলতে চান কি না জিজ্ঞেস করবে।

## যা লাগবে

- স্ক্রিনে Cove খোলা থাকতে হবে। বর্তমান লোকেশন শুধু তখনই পড়া যায়।
- লোকেশনের অনুমতি। Cove প্রথমবারই চাইবে।
- ঠিকানা, আবহাওয়া ও জায়গা খুঁজতে নেটওয়ার্ক।

<a id="in-python"></a>

## Python স্ক্রিপ্ট

`Scripts/weather.py` নামে সেভ করুন।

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

- `get_current` থেকে `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` পাওয়া যায়। শুধু আনুমানিক লোকেশনের অনুমতি দিলে `precise` false হয়।
- `accuracy="hundredMeters"` ডিফল্ট `best`-এর চেয়ে দ্রুত এবং আবহাওয়ার জন্য যথেষ্ট।
- তাপমাত্রা °C-তে ও বাতাসের গতি km/h-তে আসে। অন্য একক দরকার হলে নিজে রূপান্তর করুন। ব্যবহারকারীর পছন্দ জানতে `cove.device.locale.get_all()["measurementSystem"]` দেখুন।

<a id="in-node"></a>

## Node স্ক্রিপ্ট

`Scripts/weather.mjs` নামে সেভ করুন।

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

## চালিয়ে দেখুন

Run চাপুন অথবা টার্মিনালে চালান।

```sh
python3 Scripts/weather.py
```

Cove খোলা থাকাকালে আপনার লোকেশন ব্যবহার করতে পারবে কি না, তা জানতে চাইবে। টার্মিনাল থেকে `cove call` চালালেও টার্মিনাল প্রোগ্রামগুলো লোকেশন ব্যবহার করতে পারবে কি না, তা একবার জিজ্ঞেস করা হবে।

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## নির্দিষ্ট জায়গার আবহাওয়া

`latitude` ও `longitude` দিলে আবহাওয়ার কলের জন্য ডিভাইসের লোকেশন লাগে না। তাই উইজেটের রিফ্রেশ স্ক্রিপ্ট বা ব্যাকগ্রাউন্ডে চলা শর্টকাট থেকেও কল করা যায়। এগুলো না দিলে কল বর্তমান লোকেশন ব্যবহার করে এবং Cove স্ক্রিনে খোলা থাকতে হয়।

`pim.location.geocode` দিয়ে কোনো জায়গার স্থানাঙ্ক একবার বের করে রাখুন।

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## তথ্যের উৎস দেখান

Apple-এর নিয়ম অনুযায়ী আবহাওয়ার তথ্যের উৎস দেখাতে হয়। উইজেট, নোটিফিকেশন বা পেজে যেখানে আবহাওয়ার তথ্য দেখাবেন, সেখানে `attribution.serviceName` দেখান ও `attribution.legalPageURL`-এর লিংক দিন।

## পথনির্দেশ

`pim.map.getDirections` পথের তথ্য ফেরত দেয়। এতে মিটারে দূরত্ব, সেকেন্ডে যাত্রার সময় এবং ধাপে ধাপে নির্দেশনা থাকে।

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` না দিলে পথ বর্তমান লোকেশন থেকে শুরু হয়, তাই Cove খোলা থাকতে হবে। গণপরিবহনের পথে প্রায়ই সময় পাওয়া যায়, তবে ধাপে ধাপে নির্দেশনা থাকে না।

## কী সমস্যা হতে পারে

- `needs-foreground` এলে Cove স্ক্রিনে খোলা না থাকতেই বর্তমান লোকেশন চাওয়া হয়েছে, যেমন উইজেট বা ব্যাকগ্রাউন্ড শর্টকাট থেকে। সে ক্ষেত্রে `latitude` ও `longitude` দিন।
- `permission-denied` এলে লোকেশনের অনুমতি বন্ধ আছে। Settings › Apps › Cove › Location-এ সেটি চালু করুন।
- `capability-unavailable` এলে এই বিল্ড বা ডিভাইস থেকে আবহাওয়া পরিষেবায় পৌঁছানো যাচ্ছে না।
- `native-error` বা `timeout` এলে নেটওয়ার্ক নেই বা Apple-এর পরিষেবা সাড়া দেয়নি। পরে আবার চেষ্টা করুন।

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## এরপর যা করতে পারেন

- সরাসরি চালাতে Cove-এর Examples-এর `cove-sdk` ফোল্ডারে `where_am_i.py` দেখুন। এটি লোকেশন, ঠিকানা, কাছের জায়গা ও আবহাওয়া দেখায়, আর কোনোটি না পেলে সেই পরিস্থিতিও সামলায়।
- উইজেটে তাপমাত্রা দেখাতে লেআউট ও রিফ্রেশ স্ক্রিপ্টের ব্যবহার শিখুন। [বোতামসহ পানি পানের উইজেট](water-widget.md)।
- আবহাওয়া যোগ করুন। [সকালের এক নোটিফিকেশনে সারাদিনের সূচি](morning-agenda.md)।
- লোকেশন ও ম্যাপের সব মেথড দেখুন। [pim রেফারেন্স](../reference/pim.md#pim.location.getCurrent)।
