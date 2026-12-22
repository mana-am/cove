# Տեղադրություն, եղանակ և մոտակա վայրեր

`pim.location.getCurrent`-ը որոշում է սարքի տեղադրությունը, իսկ `pim.location.reverseGeocode`-ը կոորդինատներով գտնում է հասցեն։ `pim.weather.getCurrent`-ը և `pim.weather.getDaily`-ն ստանում են այդ վայրի եղանակը Apple Weather-ից, իսկ `pim.map.search`-ը գտնում է մոտակա վայրերը։

## Ինչ եք ստեղծելու

Սկրիպտը տպում է «Անձրևոտ, 12 °C Հանչժոուում», հաջորդ երեք օրվա կանխատեսումն ու երեք ամենամոտ սրճարանները, ապա առաջարկում է առաջինը բացել Maps-ում։

## Ինչ է անհրաժեշտ

- Cove-ը պետք է բաց լինի էկրանին։ Ընթացիկ տեղադրությունը հասանելի է միայն այդ ժամանակ։
- Տեղադրության հասանելիության թույլտվություն։ Cove-ն այն խնդրում է առաջին անգամ։
- Ինտերնետ կապ՝ հասցեների, եղանակի և վայրերի տվյալների համար։

<a id="in-python"></a>

## Սկրիպտը Python-ով

Պահեք որպես `Scripts/weather.py`։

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

- `get_current`-ը վերադարձնում է `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`։ Եթե թույլատրել եք միայն մոտավոր տեղադրությունը, `precise`-ի արժեքը false է։
- `accuracy="hundredMeters"`-ն ավելի արագ է, քան լռելյայն `best`-ը, և բավականաչափ ճշգրիտ է եղանակի համար։
- Ջերմաստիճանը տրվում է °C-ով, քամու արագությունը՝ կմ/ժ-ով։ Եթե այլ միավորներ են պետք, փոխարկեք ինքներդ։ `cove.device.locale.get_all()["measurementSystem"]`-ը ցույց է տալիս, թե չափման որ համակարգն է նախընտրում օգտատերը։

<a id="in-node"></a>

## Սկրիպտը Node-ով

Պահեք որպես `Scripts/weather.mjs`։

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

## Գործարկում

Հպեք «Գործարկել» կոճակին կամ տերմինալում մուտքագրեք՝

```sh
python3 Scripts/weather.py
```

Cove-ը հարցնում է՝ կարո՞ղ է օգտագործել ձեր տեղադրությունը, քանի դեռ բաց է։ Տերմինալում `cove call`-ը ևս մեկ անգամ հարցնում է՝ կարո՞ղ են տերմինալի ծրագրերն օգտագործել ձեր տեղադրությունը։

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Եղանակը որոշակի վայրում

Երբ նշում եք `latitude`-ը և `longitude`-ը, եղանակը ստանալու համար սարքի տեղադրությունը պետք չէ։ Այդպես հարցումը կարող է կատարել նաև վիջեթի թարմացման սկրիպտը կամ ֆոնային արագ հրամանը։ Եթե կոորդինատները բաց են թողնված, օգտագործվում է ընթացիկ տեղադրությունը, ուստի Cove-ը պետք է բաց լինի էկրանին։

Վայրի կոորդինատները մեկ անգամ գտեք `pim.location.geocode`-ով։

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Նշեք աղբյուրը

Apple-ը պահանջում է նշել եղանակի տվյալների աղբյուրը։ Որտեղ էլ ցույց տաք այդ տվյալները՝ վիջեթում, ծանուցման մեջ կամ էջում, ցուցադրեք `attribution.serviceName`-ը և հղում տվեք `attribution.legalPageURL`-ին։

## Երթուղիներ

`pim.map.getDirections`-ը վերադարձնում է երթուղին՝ հեռավորությունը մետրերով, ճանապարհի տևողությունը վայրկյաններով և քայլերը։

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Եթե `origin`-ը նշված չէ, երթուղին սկսվում է ընթացիկ տեղադրությունից, ուստի Cove-ը պետք է բաց լինի։ Հասարակական տրանսպորտի երթուղիները հաճախ ունեն ժամանակի տվյալներ, իսկ քայլերը կարող են բացակայել։

## Հնարավոր խնդիրներ

- `needs-foreground` — ընթացիկ տեղադրությունը հարցվել է, երբ Cove-ը բաց չի եղել էկրանին (օրինակ՝ վիջեթից կամ ֆոնային արագ հրամանից)։ Փոխանցեք `latitude`-ը և `longitude`-ը։
- `permission-denied` — տեղադրության հասանելիությունն անջատված է։ Միացրեք «Կարգավորումներ › Հավելվածներ › Cove › Տեղադրություն» բաժնում։
- `capability-unavailable` — եղանակի ծառայությունն անհասանելի է հավելվածի այս տարբերակից կամ այս սարքից։
- `native-error` կամ `timeout` — կապ չկա կամ Apple-ի ծառայությունը չի պատասխանել։ Ավելի ուշ նորից փորձեք։

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Հաջորդ քայլերը

- Պատրաստի օրինակ՝ `where_am_i.py`-ը Cove-ի օրինակների `cove-sdk` պանակում։ Այն ստանում է տեղադրությունը, հասցեն, մոտակա վայրերն ու եղանակը և առանձին մշակում յուրաքանչյուրի սխալները։
- Ցույց տվեք ջերմաստիճանը վիջեթում։ [Ջրի հաշվիչ վիջեթ՝ կոճակով](water-widget.md) ուղեցույցը ցույց է տալիս, թե ինչպես են աշխատում դասավորությունն ու թարմացման սկրիպտները։
- Ավելացրեք եղանակը [Ձեր օրվա ամփոփումը մեկ առավոտյան ծանուցմամբ](morning-agenda.md) օրինակին։
- Տեղադրության և քարտեզների բոլոր մեթոդները՝ [pim տեղեկատուում](../reference/pim.md#pim.location.getCurrent)։
