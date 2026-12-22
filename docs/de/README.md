# Cove SDK

Bringe dein iPhone oder iPad mit ein paar Zeilen Code zum Arbeiten: eine Erinnerung jeden Morgen, ein Widget mit einem Button, der Text in einem Foto. Das Cove SDK ist direkt in Cove integriert. Du musst nichts installieren, es funktioniert offline und ist in Python, Node und im Terminal identisch.

## Was du alles bauen kannst

Jedes dieser Beispiele ist ein kurzes Rezept mit dem vollständigen Skript zum Kopieren.

- **[Ein Widget mit einem Button](guides/water-widget.md)**: Zähle Gläser Wasser direkt auf deinem Home-Bildschirm, ohne Cove zu öffnen.
- **[Dein Tag in einer Mitteilung](guides/morning-agenda.md)**: Die heutigen Termine aus deinem Kalender, jeden Morgen.
- **[Text aus einem Foto](guides/photo-ocr.md)**: Wähle ein Foto aus und kopiere den enthaltenen Text.
- **[Kopiertes zusammenfassen](guides/summarize-clipboard.md)**: Apples On-Device-KI, kostenlos und privat.
- **[Eine Webseite speichern](guides/save-web-page.md)**: Sichere jeden Artikel als sauberes Markdown.
- **[Safari und das Teilen-Menü](guides/safari-and-share.md)**: Führe eigene Skripte in Safari aus und sende Seiten, Text oder Fotos an Cove.
- **[Über Kurzbefehle oder Siri starten](guides/shortcuts.md)**: Übergib Eingaben und erhalte ein Ergebnis zurück.
- **[Wo bin ich und wie ist das Wetter](guides/location-weather.md)**: Deine Adresse, die Vorhersage und Cafés in der Nähe.
- **[Fertige Beispiele](examples.md)**: Bereits auf deinem Gerät. Öffne eines und tippe auf Ausführen.

## Dein erstes Skript

Das dauert weniger als eine Minute. Öffne Cove, erstelle eine neue Datei namens `hello.py` (oder `hello.mjs` für Node) und füge dies ein:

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

Tippe oben rechts im Editor auf ▶ (Ausführen). Beim ersten Mal fragt iOS, ob Cove dir Mitteilungen senden darf: Tippe auf Erlauben. Eine Mitteilung erscheint und dein Gerät sagt Hallo.

Mehr ist ein SDK-Aufruf nicht: ein Name wie `notify` und ein paar Werte wie der Titel. [Erste Schritte](getting-started.md) geht noch einen Schritt weiter – mit einer Frage und einer Antwort.

## Was es alles kann

- Mitteilungen, Home-Bildschirm-Widgets, Live-Aktivitäten und Spotlight-Suche.
- Deine Kalender, Erinnerungen und Kontakte, dein Standort, Karten, Wecker und Timer, das Wetter und Health.
- Fotos und die Kamera, Text- und QR-Code-Erkennung, Sprachausgabe und -erkennung, Audio abspielen und aufnehmen.
- Die Zwischenablage, der Schlüsselbund für Passwörter und Schlüssel, die Dateiauswahl und iCloud Drive.
- Hinweise, Listen, Datumsauswahl, Dateivorschau und Webseiten direkt auf dem Bildschirm.
- Kurzbefehle und Siri, Links, die deine Skripte starten, sowie Apples On-Device-KI und Übersetzung.

Alles läuft direkt auf deinem Gerät. Cove schaltet keinen Server dazwischen: Dein Kalender, deine Fotos und dein Standort verlassen dein iPhone oder iPad nie, es sei denn, dein eigenes Skript sendet sie irgendwohin.

## Begriffe, die dir begegnen werden

- **Methode**: eine Funktion des SDKs, zum Beispiel `pim.calendar.getEvents` (Kalendertermine lesen). Der Teil vor dem letzten Punkt ist die Gruppe: `pim` für persönliche Daten, `media` für Fotos und Audio usw.
- **Parameter**: ein Wert, den du einer Methode übergibst, wie etwa der `title` einer Mitteilung.
- **Berechtigung**: iOS fragt dich einmalig, bevor Cove auf deinen Kalender, deine Fotos, deinen Standort und andere private Daten zugreifen darf. Du kannst deine Entscheidung jederzeit unter Einstellungen › Apps › Cove ändern.
- **JSON**: eine einfache Schreibweise für Daten als Text, zum Beispiel `{"title": "Hi"}`. Im Terminal wird es für Parameter und Ergebnisse verwendet.
- **Promise und await**: In Node gibt ein Aufruf ein Promise zurück – das bedeutet, die Antwort kommt einen Moment später. Schreibe `await` vor den Aufruf, um darauf zu warten.

## Wie es weitergeht

- [Erste Schritte](getting-started.md): deine ersten Skripte in Python, Node und im Terminal, Schritt für Schritt.
- [Beispiele](examples.md): die fertigen Skripte, was jedes einzelne tut und wie du es öffnest.
- [Wenn etwas schiefgeht](troubleshooting.md): jede Fehlermeldung verständlich erklärt und was zu tun ist.
- [Mit KI-Assistenten nutzen](ai-assistants.md): lass ChatGPT, Claude, Codex oder Cursor Cove-Skripte für dich schreiben.
- [Konzepte](concepts.md): wie Aufrufe, Berechtigungen, der Hintergrundbetrieb und Dateien funktionieren.
- [Umstieg von Scriptable](from-scriptable.md): jede Scriptable-API und was du stattdessen in Cove nutzt.
- [Umstieg von Pythonista](from-pythonista.md): Pythonista-Module in Cove, was funktioniert und was nicht.
- [Apples Python-Paket (apple_fm_sdk)](apple-foundation-models.md): Apples offizielles Paket für das On-Device-Modell, integriert in Cove: Konversationen, Streaming und Tools, mit demselben Code wie auf dem Mac.
- [Referenz](reference/index.md): jede Methode mit Verwendung in Python, Node und Terminal sowie einem Beispiel.

Um diese Dokumentation direkt aus Cove zu öffnen, führe **Cove SDK: Open Documentation** über das Hilfe-Menü oder die Befehlspalette (die durchsuchbare Liste aller Cove-Befehle; ⇧⌘P auf einer Tastatur) aus. Sie öffnet sich dann auf dieser Website in deiner Sprache. Für den Offline-Betrieb ist eine englische Kopie direkt in Cove enthalten.
