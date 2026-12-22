# Localização, previsão do tempo e lugares por perto

`pim.location.getCurrent` informa onde o dispositivo está, e `pim.location.reverseGeocode` converte as coordenadas em um endereço. `pim.weather.getCurrent` e `pim.weather.getDaily` consultam o serviço Tempo da Apple para esse local, e `pim.map.search` encontra lugares nas proximidades.

## O que você vai criar

Um script que imprime algo como “Chuva, 12 °C em Hangzhou”, a previsão para os próximos três dias e as três cafeterias mais próximas. Depois, ele oferece a opção de abrir a primeira no app Mapas.

## O que você precisa

- Cove aberto na tela, pois a localização atual só pode ser lida enquanto o app está aberto.
- Acesso à localização. O Cove pede permissão na primeira vez.
- Conexão de rede para consultar endereços, previsão do tempo e lugares.

<a id="in-python"></a>

## O script em Python

Salve-o como `Scripts/weather.py`.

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

- `get_current` retorna `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. O campo `precise` é falso quando você permite apenas a localização aproximada.
- `accuracy="hundredMeters"` é mais rápido que o padrão `best` e tem precisão suficiente para a previsão do tempo.
- As temperaturas vêm em °C e o vento, em km/h. Se precisar de outras unidades, faça a conversão no script. Consulte `cove.device.locale.get_all()["measurementSystem"]` para saber a preferência do usuário.

<a id="in-node"></a>

## O script em Node

Salve-o como `Scripts/weather.mjs`.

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

## Execute o script

Toque em Executar ou digite este comando no terminal.

```sh
python3 Scripts/weather.py
```

O Cove pergunta se pode usar sua localização enquanto está aberto. No terminal, `cove call` também pergunta uma vez se os programas do terminal podem acessar sua localização.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Previsão do tempo para um local fixo

Ao receber `latitude` e `longitude`, os métodos de previsão do tempo dispensam a localização do dispositivo. Assim, funcionam em scripts de atualização de widget e em atalhos em segundo plano. Sem esses parâmetros, usam a localização atual, que exige o Cove aberto na tela.

Use `pim.location.geocode` uma vez para descobrir as coordenadas de um lugar.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Mostre a fonte dos dados

A Apple exige que os apps identifiquem a fonte dos dados meteorológicos. Sempre que exibir esses dados em um widget, uma notificação ou uma página, mostre `attribution.serviceName` e inclua um link para `attribution.legalPageURL`.

## Rotas

`pim.map.getDirections` retorna uma rota com a distância em metros, o tempo de viagem em segundos e as instruções de cada etapa.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Sem `origin`, a rota parte da localização atual, por isso o Cove precisa estar aberto. Rotas de transporte público costumam incluir os tempos de viagem, mas podem vir sem instruções por etapa.

## O que pode dar errado

- `needs-foreground`. O script pediu a localização atual com o Cove fora da tela, por exemplo, em um widget ou atalho em segundo plano. Passe `latitude` e `longitude`.
- `permission-denied`. O acesso à localização está desativado. Ative-o em Ajustes › Apps › Cove › Localização.
- `capability-unavailable`. O serviço de previsão do tempo está inacessível nesta versão do app ou neste dispositivo.
- `native-error` ou `timeout`. A rede está indisponível ou o serviço da Apple não respondeu. Tente mais tarde.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Próximos passos

- Execute o exemplo pronto `where_am_i.py` na pasta `cove-sdk` dos exemplos do Cove. Ele consulta a localização, o endereço, os lugares por perto e a previsão do tempo e trata separadamente as falhas de cada consulta.
- Mostre a temperatura em um widget. Aprenda a usar layouts e scripts de atualização em [Um widget de água com botão](water-widget.md).
- Inclua a previsão em [Seu dia em uma notificação pela manhã](morning-agenda.md).
- Consulte todos os métodos de localização e mapas na [referência de pim](../reference/pim.md#pim.location.getCurrent).
