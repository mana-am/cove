# Cove SDK

Fes que l'iPhone o l'iPad facin coses amb poques línies de codi: un recordatori cada matí, un giny amb un botó o el text d'una foto. El Cove SDK ve integrat a Cove. No cal instal·lar res, funciona sense connexió i és igual a Python, Node i el terminal.

## Què pots fer

Cada exemple és una recepta breu amb tot el script, a punt per copiar.

- **[Un giny amb un botó](guides/water-widget.md)**: Compta gots d'aigua des de la pantalla d'inici, sense obrir Cove.
- **[El teu dia en una notificació](guides/morning-agenda.md)**: Els esdeveniments d'avui del teu calendari, cada matí.
- **[Text d'una foto](guides/photo-ocr.md)**: Tria una foto i copia'n el text.
- **[Resumeix el que has copiat](guides/summarize-clipboard.md)**: La IA d'Apple al dispositiu, gratuïta i privada.
- **[Desa una pàgina web](guides/save-web-page.md)**: Guarda qualsevol article en Markdown net.
- **[Safari i el full de compartició](guides/safari-and-share.md)**: Executa scripts d'usuari a Safari i envia pàgines, text o fotos a Cove.
- **[Executa-ho des de Dreceres o Siri](guides/shortcuts.md)**: Passa-hi dades d'entrada i obtén un resultat.
- **[On soc i quin temps fa](guides/location-weather.md)**: La teva adreça, la previsió i cafeteries a prop.
- **[Exemples llestos per fer servir](examples.md)**: Ja són al teu dispositiu. Obre'n un i prem Executar.

## El teu primer script

Això costa menys d'un minut. Obre Cove, crea un fitxer nou anomenat `hello.py` (o `hello.mjs` per a Node) i enganxa-hi això:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Prem ▶ (Executar) a la part superior dreta de l'editor. La primera vegada, iOS et demanarà si Cove pot enviar notificacions: toca Permetre. Apareixerà una notificació i el dispositiu et dirà hola.

Una crida a l'SDK és només això: un nom, com `notify`, i uns quants valors, com el títol. [Primers passos](getting-started.md) va un pas més enllà, amb una pregunta i una resposta.

## Què pot fer

- Notificacions, ginys de la pantalla d'inici, Activitats en directe i cerca a Spotlight.
- Els teus calendaris, recordatoris i contactes, la ubicació, mapes, alarmes i temporitzadors, el temps i Salut.
- Fotos i càmera, lectura de text i codis QR, síntesi de veu i escolta, reproducció i gravació de so.
- El porta-retalls, el Clauer per a contrasenyes i claus, el selector de fitxers i iCloud Drive.
- Alertes, llistes, selectors de data, previsualitzacions de fitxers i pàgines web en pantalla.
- Dreceres i Siri, enllaços que executen els teus scripts, i la IA i la traducció d'Apple al dispositiu.

Tot s'executa al teu dispositiu. Cove no té cap servidor entremig: el teu calendari, les fotos i la ubicació no surten mai de l'iPhone o l'iPad llevat que el teu propi script els enviï enlloc.

## Paraules que veuràs

- **Mètode**: una cosa que pot fer l'SDK, com `pim.calendar.getEvents` (llegir esdeveniments del calendari). La part anterior a l'últim punt n'és el grup: `pim` per a dades personals, `media` per a fotos i so, etc.
- **Paràmetre**: un valor que passes a un mètode, com el `title` d'una notificació.
- **Permís**: iOS et pregunta una vegada abans que Cove pugui fer servir el calendari, les fotos, la ubicació i altres dades privades. Pots canviar la resposta més endavant a Configuració › Apps › Cove.
- **JSON**: una manera senzilla d'escriure dades com a text, com `{"title": "Hi"}`. El terminal el fa servir per als paràmetres i els resultats.
- **Promise i await**: a Node, una crida retorna una Promise, que vol dir "la resposta arribarà una mica més tard". Escriu `await` davant de la crida per esperar-la.

## Com continuar

- [Primers passos](getting-started.md): els teus primers scripts en Python, Node i el terminal, pas a pas.
- [Exemples](examples.md): els scripts llestos per fer servir, què fa cadascun i com obrir-lo.
- [Quan alguna cosa falla](troubleshooting.md): cada error explicat amb paraules senzilles i què cal fer.
- [Ús amb assistents d'IA](ai-assistants.md): deixa que ChatGPT, Claude, Codex o Cursor escriguin scripts de Cove per a tu.
- [Conceptes](concepts.md): com funcionen les crides, els permisos, el segon pla i els fitxers.
- [Si vens de Scriptable](from-scriptable.md): cada API de Scriptable i què fer servir a Cove al seu lloc.
- [Si vens de Pythonista](from-pythonista.md): els mòduls de Pythonista a Cove, què funciona i què no.
- [El paquet Python d'Apple (apple_fm_sdk)](apple-foundation-models.md): el paquet oficial d'Apple per al seu model al dispositiu, integrat a Cove: converses, streaming i eines, amb el mateix codi que en un Mac.
- [Referència](reference/index.md): cada mètode, amb l'ús en Python, Node i terminal i un exemple.

Per obrir aquesta documentació des de Cove, executa **Cove SDK: Open Documentation** al menú Ajuda, o des de la paleta d'ordres (la llista cercable de totes les ordres de Cove; ⇧⌘P en un teclat). S'obrirà en aquest lloc web en el teu idioma. Cove inclou una còpia en anglès per a quan no tinguis connexió.
