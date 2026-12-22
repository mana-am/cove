# Localização, meteorologia e locais próximos

`pim.location.getCurrent` indica onde está o dispositivo e `pim.location.reverseGeocode` converte as coordenadas numa morada. `pim.weather.getCurrent` e `pim.weather.getDaily` consultam a meteorologia da Apple para esse local e `pim.map.search` encontra locais próximos.

## O que vai criar

Um script que mostra «Chuva, 12 °C em Hangzhou», a previsão para os próximos três dias e os três cafés mais próximos. No fim, dá-lhe a opção de abrir o primeiro em Mapas.

## O que precisa

- O Cove aberto no ecrã, pois só assim é possível ler a localização atual.
- Acesso à localização. O Cove pede autorização na primeira vez.
- Ligação à internet para consultar moradas, a meteorologia e locais próximos.

<a id="in-python"></a>

## O script em Python

Guarde-o como `Scripts/weather.py`.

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

- `get_current` devolve `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` é false quando só autorizou a localização aproximada.
- `accuracy="hundredMeters"` é mais rápido do que o valor predefinido `best` e é suficiente para consultar a meteorologia.
- As temperaturas vêm em °C e a velocidade do vento em km/h. Se precisar de outras unidades, faça a conversão. `cove.device.locale.get_all()["measurementSystem"]` indica o sistema de unidades preferido pelo utilizador.

<a id="in-node"></a>

## O script em Node

Guarde-o como `Scripts/weather.mjs`.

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

## Executar o script

Toque em Executar ou use o comando abaixo no terminal.

```sh
python3 Scripts/weather.py
```

O Cove pergunta se pode usar a sua localização enquanto está aberto. No terminal, `cove call` também pede autorização uma vez para que os programas do terminal possam usar a localização.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Meteorologia para um local fixo

Se indicar `latitude` e `longitude`, as chamadas de meteorologia dispensam a localização do dispositivo. Assim, podem ser feitas por um script de atualização de um widget ou por um atalho em segundo plano. Se omitir as coordenadas, as chamadas usam a localização atual e precisam do Cove aberto no ecrã.

Pode obter as coordenadas de um local uma vez com `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Mostrar a fonte

A Apple exige que as aplicações identifiquem a fonte da informação meteorológica. Onde quer que apresente estes dados (num widget, numa notificação ou numa página), mostre `attribution.serviceName` e inclua uma ligação para `attribution.legalPageURL`.

## Itinerários

`pim.map.getDirections` devolve um itinerário com a distância em metros, o tempo de viagem em segundos e as indicações de cada etapa.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Se omitir `origin`, o percurso começa na localização atual, pelo que o Cove tem de estar aberto. Os itinerários de transportes públicos costumam indicar os tempos de viagem sem detalhar as etapas.

## O que pode correr mal

- `needs-foreground`. A localização atual foi pedida com o Cove fora do ecrã (a partir de um widget ou de um atalho em segundo plano). Passe `latitude` e `longitude`.
- `permission-denied`. O acesso à localização está desativado. Ative-o em Definições › Aplicações › Cove › Localização.
- `capability-unavailable`. O serviço de meteorologia está inacessível nesta versão ou neste dispositivo.
- `native-error` ou `timeout`. Falta a ligação à internet ou o serviço da Apple não respondeu. Tente novamente mais tarde.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Próximos passos

- Experimente `where_am_i.py`, um exemplo pronto a executar na pasta `cove-sdk` dos exemplos do Cove. Consulta a localização, a morada, locais próximos e a meteorologia, tratando os erros de cada consulta.
- Mostre a temperatura num widget. O guia [Um widget para contar copos de água com um botão](water-widget.md) explica como funcionam os layouts e os scripts de atualização.
- Junte a meteorologia a [O seu dia numa notificação matinal](morning-agenda.md).
- Consulte todos os métodos de localização e mapas na [referência de pim](../reference/pim.md#pim.location.getCurrent).
