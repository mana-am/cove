# מיקום, מזג אוויר ומקומות בסביבה

`pim.location.getCurrent` מחזירה את מיקום המכשיר, `pim.location.reverseGeocode` ממירה אותו לכתובת, `pim.weather.getCurrent` ו-`pim.weather.getDaily` מספקות נתוני מזג אוויר של Apple למיקום הזה, ו-`pim.map.search` מוצאת מקומות בסביבה.

## מה בונים

סקריפט שמדפיס ״גשום, 12 מעלות צלזיוס בהאנגג׳ואו״, את התחזית לשלושת הימים הבאים ואת שלושת בתי הקפה הקרובים ביותר, ואז מציע לפתוח את הראשון ב״מפות״.

## מה צריך

- Cove פתוחה על המסך. אפשר לקרוא את המיקום הנוכחי רק כשהיישום פתוח.
- גישה למיקום. Cove מבקשת הרשאה בפעם הראשונה.
- חיבור לרשת לקבלת כתובות, מזג אוויר ומקומות בסביבה.

<a id="in-python"></a>

## הסקריפט ב-Python

שמרו אותו בשם `Scripts/weather.py`.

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

- `get_current` מחזירה `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. הערך של `precise` הוא false אם אישרתם גישה למיקום משוער בלבד.
- `accuracy="hundredMeters"` מהירה יותר מברירת המחדל `best`, ומדויקת מספיק לתחזית מזג האוויר.
- הטמפרטורות נמדדות במעלות צלזיוס ומהירות הרוח בקמ״ש. אם צריך יחידות אחרות, המירו אותן לפי ההעדפה שמחזירה הקריאה `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## הסקריפט ב-Node

שמרו אותו בשם `Scripts/weather.mjs`.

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

## איך מריצים

הקישו על ״הפעלה״ או הריצו את הפקודה הבאה במסוף.

```sh
python3 Scripts/weather.py
```

Cove מבקשת אישור להשתמש במיקום כשהיא פתוחה. בשימוש במסוף, `cove call` מבקשת גם אישור חד-פעמי לתוכניות מסוף להשתמש במיקום.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## מזג אוויר למקום קבוע

אם מעבירים `latitude` ו-`longitude`, הקריאות לנתוני מזג האוויר לא זקוקות למיקום המכשיר, ולכן אפשר להשתמש בהן בסקריפט רענון לווידג׳ט או בקיצור שרץ ברקע. בלי הפרמטרים האלה הן משתמשות במיקום הנוכחי, שזמין רק כש-Cove פתוחה על המסך.

אפשר למצוא פעם אחת את הקואורדינטות של מקום בעזרת `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## הצגת מקור הנתונים

Apple דורשת מיישומים לציין את מקור נתוני מזג האוויר. בכל מקום שבו מוצגים הנתונים (וידג׳ט, עדכון או דף), הציגו את `attribution.serviceName` וצרפו קישור ל-`attribution.legalPageURL`.

## הוראות הגעה

`pim.map.getDirections` מחזירה מסלול ובו המרחק במטרים, משך הנסיעה בשניות והוראות ההגעה לפי שלבים.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

בלי `origin`, המסלול מתחיל במיקום הנוכחי ולכן Cove צריכה להיות פתוחה. במסלולי תחבורה ציבורית מופיעים לעיתים קרובות זמני נסיעה בלי הוראות לפי שלבים.

## מה עלול להשתבש

- `needs-foreground` מתקבלת כשמבקשים את המיקום הנוכחי בזמן ש-Cove אינה מוצגת, למשל מווידג׳ט או מקיצור שרץ ברקע. העבירו `latitude` ו-`longitude` במקום זאת.
- `permission-denied` מציינת שהגישה למיקום כבויה. הפעילו אותה דרך הגדרות › יישומים › Cove › מיקום.
- `capability-unavailable` מציינת ששירות מזג האוויר אינו נגיש בגרסה הזו או במכשיר הזה.
- `native-error` או `timeout` מציינות שאין חיבור לרשת או שהשירות של Apple לא הגיב. נסו שוב מאוחר יותר.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## לאן ממשיכים

- גרסה מוכנה להרצה נמצאת בקובץ `where_am_i.py` בתיקייה `cove-sdk` בדוגמאות של Cove. היא מציגה מיקום, כתובת, מקומות בסביבה ומזג אוויר, ומטפלת בשגיאות בכל שלב.
- להצגת הטמפרטורה בווידג׳ט, המדריך [וידג׳ט למעקב שתייה עם כפתור](water-widget.md) מסביר איך עובדות פריסות ואיך מריצים סקריפטים לרענון.
- הוסיפו את מזג האוויר ל[כל היום בעדכון בוקר אחד](morning-agenda.md).
- כל השיטות למיקום ולמפות מופיעות ב[תיעוד של pim](../reference/pim.md#pim.location.getCurrent).
