# მდებარეობა, ამინდი და ახლომდებარე ადგილები

`pim.location.getCurrent` აბრუნებს მოწყობილობის მდებარეობას, `pim.location.reverseGeocode` კოორდინატებით მისამართს პოულობს, `pim.weather.getCurrent` და `pim.weather.getDaily` ამ ადგილის ამინდს Apple Weather-იდან იღებს, `pim.map.search` კი ახლომდებარე ადგილებს ეძებს.

## რას შექმნით

სკრიპტი დაბეჭდავს „წვიმა, 12 °C ჰანჯოუში“, მომდევნო სამი დღის პროგნოზს და სამ უახლოეს კაფეს. შემდეგ შემოგთავაზებთ პირველი კაფის გახსნას Maps-ში.

## რა გჭირდებათ

- ეკრანზე გახსნილი Cove. მიმდინარე მდებარეობის წაკითხვა მხოლოდ მაშინ შეიძლება, როცა Cove ეკრანზეა.
- მდებარეობაზე წვდომის ნებართვა. Cove მას პირველ ჯერზე მოგთხოვთ.
- ქსელთან კავშირი მისამართების, ამინდისა და ადგილების მოსაძებნად.

<a id="in-python"></a>

## სკრიპტი Python-ში

შეინახეთ ფაილად `Scripts/weather.py`.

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

- `get_current` აბრუნებს `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`-ს. თუ მხოლოდ მიახლოებითი მდებარეობა დაუშვით, `precise` არის false.
- `accuracy="hundredMeters"` ნაგულისხმევ `best`-ზე სწრაფია და ამინდის გასაგებად საკმარისია.
- ტემპერატურა მოცემულია °C-ში, ქარის სიჩქარე კი კმ/სთ-ში. თუ სხვა ერთეულები გჭირდებათ, თავად გადაიყვანეთ. მომხმარებლის სასურველ საზომ სისტემას გაჩვენებთ `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## სკრიპტი Node-ში

შეინახეთ ფაილად `Scripts/weather.mjs`.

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

## გაშვება

შეეხეთ Run-ს ან ტერმინალში გაუშვით:

```sh
python3 Scripts/weather.py
```

Cove გკითხავთ, შეუძლია თუ არა თქვენი მდებარეობის გამოყენება, სანამ აპი გახსნილია. ტერმინალიდან `cove call` ასევე ერთხელ მოგთხოვთ ნებართვას, რომ ტერმინალის პროგრამებმა თქვენი მდებარეობა გამოიყენოს:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ამინდი კონკრეტულ ადგილას

თუ `latitude` და `longitude` მითითებულია, ამინდის მეთოდებს მოწყობილობის მდებარეობა აღარ სჭირდება. ამიტომ მათი გამოყენება შეუძლია ვიჯეტის განახლების სკრიპტს ან ფონურად გაშვებულ მალსახმობს. ამ პარამეტრების გარეშე მეთოდები მიმდინარე მდებარეობას იყენებს და Cove ეკრანზე უნდა იყოს გახსნილი.

ადგილის კოორდინატები ერთხელ მოძებნეთ `pim.location.geocode`-ით:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## მიუთითეთ წყარო

Apple აპებისგან ამინდის მონაცემების წყაროს მითითებას მოითხოვს. სადაც არ უნდა აჩვენოთ ამინდი, ვიჯეტში, შეტყობინებაში თუ გვერდზე, მიუთითეთ `attribution.serviceName` და დაამატეთ `attribution.legalPageURL` ბმულად.

## მარშრუტი

`pim.map.getDirections` აბრუნებს მარშრუტს, რომელშიც მოცემულია მანძილი მეტრებში, მგზავრობის დრო წამებში და გზის ინსტრუქციები.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin`-ის გარეშე მარშრუტი მიმდინარე მდებარეობიდან იწყება, ამიტომ Cove ღია უნდა იყოს. საზოგადოებრივი ტრანსპორტის მარშრუტებში ხშირად მხოლოდ დროა მოცემული, ნაბიჯების გარეშე.

## შესაძლო ხარვეზები

- `needs-foreground` — მიმდინარე მდებარეობა მოითხოვეთ, როცა Cove ეკრანზე არ იყო, მაგალითად ვიჯეტიდან ან ფონური მალსახმობიდან. ასეთ შემთხვევაში გადასცით `latitude` და `longitude`.
- `permission-denied` — მდებარეობაზე წვდომა გამორთულია. ჩართეთ მენიუში Settings › Apps › Cove › Location.
- `capability-unavailable` — აპის ამ ანაწყობიდან ან ამ მოწყობილობიდან ამინდის სერვისი მიუწვდომელია.
- `native-error` ან `timeout` — ქსელი მიუწვდომელია ან Apple-ის სერვისმა არ უპასუხა. მოგვიანებით ხელახლა სცადეთ.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## შემდეგი ნაბიჯები

- გასაშვებად მზა ვერსიაა `where_am_i.py`, Cove-ის მაგალითების `cove-sdk` საქაღალდეში. ის აჩვენებს მდებარეობას, მისამართს, ახლომდებარე ადგილებს და ამინდს. თითოეული ნაწილის ხარვეზს ცალ-ცალკე ამუშავებს.
- გამოაჩინეთ ტემპერატურა ვიჯეტში. [წყლის ვიჯეტი ღილაკით](water-widget.md) გაჩვენებთ, როგორ მუშაობს განლაგება და განახლების სკრიპტები.
- დაამატეთ ამინდი [დილის შეტყობინებას დღის განრიგით](morning-agenda.md).
- მდებარეობისა და რუკის ყველა მეთოდი იხილეთ [pim-ის ცნობარში](../reference/pim.md#pim.location.getCurrent).
