# Die Zwischenablage mit dem Modell auf dem Gerät zusammenfassen

`ai.local.generate` beantwortet eine Eingabe mit Apples Modell auf dem Gerät. So kann ein Skript kopierten Text lesen, zusammenfassen und das Ergebnis wieder in die Zwischenablage legen. Alles läuft offline auf dem Gerät.

## Was du erstellst

Kopiere einen Artikel oder eine längere Nachricht und starte das Skript. Ein Dialog zeigt eine Zusammenfassung in drei Sätzen. Tippst du auf „Kopieren“, ersetzt die Zusammenfassung den Inhalt der Zwischenablage.

## Was du brauchst

- iOS oder iPadOS ab Version 26 und ein Gerät, das Apple Intelligence unterstützt. Aktiviere Apple Intelligence in den Einstellungen.
- Cove im Vordergrund, damit das Skript die Zwischenablage lesen und den Dialog anzeigen kann.
- Das Skript benötigt weder eine Internetverbindung noch einen API-Schlüssel. Alle Daten bleiben auf dem Gerät.

Das Modell ist klein und eignet sich besonders zum Zusammenfassen, Umformulieren und Herausfiltern von Details. Für Fragen, die eigenes Faktenwissen erfordern, eignet es sich weniger.

## Verfügbarkeit des Modells prüfen

```python
import cove

print(cove.ai.local.get_status())
```

`available` ist wahr, wenn das Modell verfügbar ist. Andernfalls nennt `reason` den Grund, etwa `os` (Systemversion vor 26) oder `device`. Unter `detail` stehen genauere Angaben, etwa `appleIntelligenceNotEnabled` oder `modelNotReady`, solange das Modell noch geladen wird. `message` enthält einen Satz, den du anzeigen kannst.

<a id="in-python"></a>

## Das Skript in Python

Speichere es als `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` und `cove.copy()` sind Kurzformen für `cove.data.clipboard.read()` und `cove.data.clipboard.write()`.
- `ui.alert` gibt den Index der angetippten Taste zurück. 0 steht für „Kopieren“. Wird der Dialog ohne Auswahl geschlossen, gibt die Methode `None` zurück.
- Das Skript kürzt den Text auf 12.000 Zeichen. Das Modell verarbeitet nur eine begrenzte Textmenge pro Aufruf. Sehr lange Texte führen zu einem Fehler.

<a id="in-node"></a>

## Das Skript in Node

Speichere es als `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Skript ausführen

Kopiere einen Text und wechsle zu Cove. Tippe dann auf „Ausführen“ oder gib im Terminal Folgendes ein.

```sh
python3 Scripts/summarize.py
```

Das System fragt möglicherweise, ob Cove Inhalte aus einer anderen App einfügen darf. Tippe auf „Einfügen erlauben“.

## Strukturierte Antworten

`ai.local.generate_object` (in Node `ai.local.generateObject`) liefert Daten nach einem JSON-Schema. So kannst du zum Beispiel Aufgaben aus einer Nachricht herausfiltern.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Die Antwort hat immer die vorgegebene Struktur. Die `description` jeder Eigenschaft gibt dem Modell einen Hinweis.

## Mögliche Probleme

- `capability-unavailable` bedeutet, dass das Modell hier nicht verfügbar ist. `ai.local.getStatus()` nennt den Grund.
- `needs-foreground` erscheint, wenn das Skript über eine Widget-Taste oder einen Kurzbefehl im Hintergrund gestartet wird. Die Zwischenablage und der Dialog brauchen Cove im Vordergrund. Übergib den Text stattdessen als Eingabe des Kurzbefehls und sende die Zusammenfassung als Mitteilung.
- `invalid-input` bedeutet, dass Eingabe und Antwort zu lang für das Modell sind oder der Text in einer nicht unterstützten Sprache vorliegt. `status["languages"]` listet die unterstützten Sprachen auf.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Nächste Schritte

- Probiere die Skripte im Ordner `cove-sdk` der Cove-Beispiele aus. `web_summary.mjs` fasst eine Webseite zusammen oder erklärt, warum das Modell nicht verfügbar ist. `clipboard.mjs` bereinigt kopierten Text.
- Übersetze die Zusammenfassung offline mit [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lass die Zusammenfassung mit `cove.speak(text=summary)` vorlesen.
- Fasse Webseiten zusammen. [Eine Webseite als Markdown speichern](save-web-page.md)
