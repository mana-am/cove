# Streść tekst ze schowka za pomocą modelu na urządzeniu

`ai.local.generate` odpowiada na polecenie za pomocą modelu Apple działającego na urządzeniu. Skrypt może odczytać skopiowany tekst, streścić go i zapisać streszczenie w schowku. Wszystko odbywa się na urządzeniu, bez internetu.

## Co zbudujesz

Skopiuj artykuł lub długą wiadomość i uruchom skrypt. W oknie pojawi się streszczenie w trzech zdaniach. Stuknij „Kopiuj”, aby zastąpić zawartość schowka streszczeniem.

## Czego potrzebujesz

- iOS lub iPadOS w wersji 26 lub nowszej oraz urządzenia, które obsługuje Apple Intelligence. Włącz Apple Intelligence w Ustawieniach.
- Cove otwartego na ekranie, by odczytać schowek i wyświetlić okno.
- Skrypt działa bez połączenia z internetem i bez klucza API. Dane zostają na urządzeniu.

To niewielki model. Dobrze radzi sobie ze streszczaniem, przeredagowywaniem i wyciąganiem szczegółów z tekstu. Trudniej mu odpowiadać na pytania wymagające wiedzy spoza tekstu.

## Sprawdź dostępność modelu

```python
import cove

print(cove.ai.local.get_status())
```

Gdy model jest dostępny, `available` ma wartość true. W przeciwnym razie `reason` wskazuje przyczynę, np. `os` (system starszy niż 26) lub `device`. Pole `detail` zawiera bliższe informacje, np. `appleIntelligenceNotEnabled` lub `modelNotReady` (trwa pobieranie). Pole `message` zawiera komunikat, który możesz wyświetlić.

<a id="in-python"></a>

## Skrypt w Python

Zapisz go jako `Scripts/summarize.py`.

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

- `cove.paste()` i `cove.copy()` to krótsze nazwy metod `cove.data.clipboard.read()` i `cove.data.clipboard.write()`.
- `ui.alert` zwraca indeks stukniętego przycisku. Wartość 0 oznacza „Kopiuj”. Po zamknięciu okna bez wyboru metoda zwraca `None`.
- Skrypt skraca tekst do 12 000 znaków. Model przetwarza ograniczoną ilość tekstu naraz, a zbyt długie teksty powodują błąd.

<a id="in-node"></a>

## Skrypt w Node

Zapisz go jako `Scripts/summarize.mjs`.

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

## Uruchom skrypt

Skopiuj tekst i przejdź do Cove. Stuknij „Uruchom” lub wpisz poniższe polecenie w terminalu.

```sh
python3 Scripts/summarize.py
```

System może zapytać, czy Cove może wkleić tekst z innej aplikacji. Stuknij „Pozwól wklejać”.

## Odpowiedzi o określonej strukturze

`ai.local.generate_object` (w Node `ai.local.generateObject`) zwraca dane zgodne z JSON Schema. W ten sposób możesz np. uzyskać listę zadań z wiadomości.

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

Odpowiedź zawsze ma strukturę zgodną ze schematem. Pole `description` każdej właściwości podpowiada modelowi, jakie dane zwrócić.

## Co może pójść nie tak

- `capability-unavailable` — model jest niedostępny. `ai.local.getStatus()` podaje przyczynę.
- `needs-foreground` — odczyt schowka i wyświetlanie okien wymagają Cove na ekranie. Aby użyć skrótu działającego w tle, przekaż tekst jako dane wejściowe skrótu, a streszczenie wyślij w powiadomieniu. Skrypt w tej postaci wymaga otwarcia Cove także przy uruchamianiu przyciskiem widżetu.
- `invalid-input` — polecenie i odpowiedź przekraczają limit modelu albo model nie obsługuje języka tekstu. Listę dostępnych języków znajdziesz w `status["languages"]`.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Co dalej

- Gotowe skrypty znajdziesz w folderze `cove-sdk` w przykładach Cove. `web_summary.mjs` streszcza stronę lub wyjaśnia, dlaczego model jest niedostępny. `clipboard.mjs` porządkuje skopiowany tekst.
- Przetłumacz streszczenie offline za pomocą [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Odczytaj je na głos za pomocą `cove.speak(text=summary)`.
- Streszczaj strony internetowe. Zobacz [Zapisz stronę jako Markdown](save-web-page.md).
