# ຕຳແໜ່ງ, ສະພາບອາກາດ ແລະສະຖານທີ່ໃກ້ຄຽງ

`pim.location.getCurrent` ບອກຕຳແໜ່ງອຸປະກອນ, `pim.location.reverseGeocode` ແປງພິກັດເປັນທີ່ຢູ່, `pim.weather.getCurrent` ແລະ `pim.weather.getDaily` ດຶງຂໍ້ມູນຈາກ Apple Weather ແລະ `pim.map.search` ຊອກຫາສະຖານທີ່ໃກ້ໆ.

## ສິ່ງທີ່ຈະສ້າງ

ສະຄຣິບທີ່ພິມ “ຝົນຕົກ, 12 °C ໃນຫາງໂຈວ”, ພະຍາກອນອີກສາມມື້ ແລະຮ້ານກາເຟສາມຮ້ານທີ່ໃກ້ສຸດ ແລ້ວຖາມວ່າຈະເປີດຮ້ານທຳອິດໃນ Maps ບໍ່.

## ສິ່ງທີ່ຕ້ອງມີ

- ເປີດ Cove ຢູ່ເທິງໜ້າຈໍເພື່ອອ່ານຕຳແໜ່ງປັດຈຸບັນ.
- ສິດເຂົ້າເຖິງຕຳແໜ່ງ. Cove ຈະຂໍສິດໃນເທື່ອທຳອິດ.
- ອິນເຕີເນັດເພື່ອຫາທີ່ຢູ່, ອາກາດ ແລະສະຖານທີ່.

<a id="in-python"></a>

## ສະຄຣິບ Python

ບັນທຶກເປັນ `Scripts/weather.py`.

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

- `get_current` ຄືນ `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` ເປັນ false ເມື່ອອະນຸຍາດສະເພາະຕຳແໜ່ງໂດຍປະມານ.
- `accuracy="hundredMeters"` ໄວກວ່າຄ່າເລີ່ມຕົ້ນ `best` ແລະລະອຽດພໍສຳລັບກວດອາກາດ.
- ອຸນຫະພູມໃຊ້ °C ແລະຄວາມໄວລົມໃຊ້ km/h. ແປງໜ່ວຍເອງເມື່ອຕ້ອງການ. `cove.device.locale.get_all()["measurementSystem"]` ບອກລະບົບໜ່ວຍທີ່ຜູ້ໃຊ້ເລືອກ.

<a id="in-node"></a>

## ສະຄຣິບ Node

ບັນທຶກເປັນ `Scripts/weather.mjs`.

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

## ເອີ້ນໃຊ້ສະຄຣິບ

ແຕະ Run ຫຼືພິມໃນເທີມິນັລ.

```sh
python3 Scripts/weather.py
```

Cove ຈະຖາມວ່າສາມາດໃຊ້ຕຳແໜ່ງຂອງທ່ານຕອນແອັບເປີດຢູ່ໄດ້ບໍ່. ໃນເທີມິນັລ `cove call` ຈະຖາມອີກເທື່ອດຽວວ່າໃຫ້ໂປຣແກຣມເທີມິນັລໃຊ້ຕຳແໜ່ງໄດ້ບໍ່.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ສະພາບອາກາດຂອງສະຖານທີ່ຄົງທີ່

ເມື່ອສົ່ງ `latitude` ແລະ `longitude` ການດຶງຂໍ້ມູນອາກາດຈະໃຊ້ພິກັດນັ້ນໂດຍກົງ. ສະຄຣິບໂຫຼດວິດເຈັດຄືນໃໝ່ ຫຼືທາງລັດເບື້ອງຫຼັງຈຶ່ງໃຊ້ໄດ້. ຖ້າບໍ່ລະບຸພິກັດ ຈະໃຊ້ຕຳແໜ່ງປັດຈຸບັນ ແລະຕ້ອງໃຫ້ Cove ຢູ່ເທິງໜ້າຈໍ.

ຊອກຫາພິກັດຂອງສະຖານທີ່ເທື່ອດຽວດ້ວຍ `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## ສະແດງແຫຼ່ງຂໍ້ມູນ

Apple ກຳນົດໃຫ້ແອັບສະແດງແຫຼ່ງຂໍ້ມູນອາກາດ. ທຸກບ່ອນທີ່ສະແດງຂໍ້ມູນອາກາດ (ວິດເຈັດ, ການແຈ້ງເຕືອນ ຫຼືໜ້າເວັບ) ໃຫ້ສະແດງ `attribution.serviceName` ແລະລິ້ງຫາ `attribution.legalPageURL`.

## ການນຳທາງ

`pim.map.getDirections` ຄືນເສັ້ນທາງພ້ອມໄລຍະທາງເປັນແມັດ, ເວລາເດີນທາງເປັນວິນາທີ ແລະຂັ້ນຕອນການນຳທາງ.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

ຖ້າບໍ່ລະບຸ `origin` ຈະເລີ່ມຈາກຕຳແໜ່ງປັດຈຸບັນ ຈຶ່ງຕ້ອງເປີດ Cove. ເສັ້ນທາງຂົນສົ່ງສາທາລະນະມັກມີເວລາ ແລະອາດບໍ່ມີຂັ້ນຕອນ.

## ບັນຫາທີ່ອາດພົບ

- `needs-foreground` ມີການຂໍຕຳແໜ່ງຂະນະທີ່ Cove ບໍ່ໄດ້ຢູ່ເທິງໜ້າຈໍ (ຈາກວິດເຈັດ ຫຼືທາງລັດເບື້ອງຫຼັງ). ໃຫ້ສົ່ງ `latitude` ແລະ `longitude`.
- `permission-denied` ສິດໃຊ້ຕຳແໜ່ງຖືກປິດ. ເປີດໃນ Settings › Apps › Cove › Location.
- `capability-unavailable` ແອັບລຸ້ນນີ້ ຫຼືອຸປະກອນນີ້ເຂົ້າເຖິງບໍລິການອາກາດບໍ່ໄດ້.
- `native-error` ຫຼື `timeout` ອິນເຕີເນັດຂາດ ຫຼືບໍລິການ Apple ບໍ່ຕອບ. ລອງໃໝ່ພາຍຫຼັງ.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ຂັ້ນຕໍ່ໄປ

- ລອງ `where_am_i.py` ໃນໂຟນເດີ `cove-sdk` ຂອງ Examples ໃນ Cove. ມັນຊອກຫາຕຳແໜ່ງ, ທີ່ຢູ່, ສະຖານທີ່ໃກ້ໆ ແລະອາກາດ ໂດຍຈັດການຂໍ້ຜິດພາດແຕ່ລະສ່ວນໃຫ້.
- ໃສ່ອຸນຫະພູມໃນວິດເຈັດ. ເບິ່ງວິທີຈັດວາງແລະໂຫຼດຄືນໃໝ່ໃນ [ວິດເຈັດນັບຈອກນ້ຳພ້ອມປຸ່ມ](water-widget.md).
- ເພີ່ມສະພາບອາກາດໃນ [ນັດໝາຍມື້ນີ້ໃນການແຈ້ງເຕືອນຍາມເຊົ້າ](morning-agenda.md).
- ເບິ່ງເມທອດຕຳແໜ່ງແລະແຜນທີ່ທັງໝົດໃນ [ເອກະສານອ້າງອີງ pim](../reference/pim.md#pim.location.getCurrent).
