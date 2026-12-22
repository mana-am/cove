# Skopiuj tekst ze zdjęcia

`media.photoPicker.pickSingle` pozwala wybrać zdjęcie, a `media.scan.text` odczytuje z niego tekst na urządzeniu. Wystarczy dziesięć linii kodu, by ze zdjęcia kartki, szyldu lub paragonu uzyskać tekst do skopiowania.

## Co zbudujesz

Uruchom skrypt i wybierz zdjęcie. Skrypt wypisze rozpoznany tekst i skopiuje go do schowka.

## Czego potrzebujesz

- Cove otwartego na ekranie iPhone lub iPad, ponieważ wybór zdjęcia odbywa się w osobnym oknie.
- System udostępnia tylko wybrane zdjęcie, więc skrypt działa bez dodatkowych uprawnień. Tekst jest rozpoznawany na urządzeniu, bez dostępu do internetu.

<a id="in-python"></a>

## Skrypt w Python

Zapisz go jako `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` kopiuje zdjęcie do `~/Cove SDK/Photos` i zwraca `{path, type, width, height, ...}`. Jeśli anulujesz wybór, zwraca `None`.
- `scan.text` zwraca `{text, lines}`. Każdy wiersz zawiera `text`, `confidence` (od 0 do 1) oraz `box`, czyli położenie wiersza wyrażone w ułamkach wymiarów obrazu, licząc od lewego górnego rogu.
- Zdjęcia często są w formacie HEIC. `scan.text` obsługuje HEIC, JPEG i PNG.

<a id="in-node"></a>

## Skrypt w Node

Zapisz go jako `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## Uruchom skrypt

Stuknij „Uruchom” w edytorze skryptu lub wpisz poniższe polecenie w terminalu.

```sh
python3 Scripts/photo_text.py
```

Jeśli obraz jest już w folderze Cove, możesz odczytać tekst bezpośrednio z terminala.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Ścieżki mogą być bezwzględne lub względne wobec folderu Cove (Na moim iPhonie › Cove w aplikacji Pliki).

## Jak poprawić wyniki

- Jeśli znasz języki tekstu, podaj je w kolejności preferencji, np. `languages=["en-US", "zh-Hans"]`. Domyślnie są wykrywane automatycznie.
- `level="fast"` szybciej odczytuje duży, wyraźny tekst. Domyślne `accurate` lepiej radzi sobie z drobnym drukiem.
- Zachowaj tylko wiersze rozpoznane z odpowiednią pewnością, używając `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Inne sposoby pobrania obrazu

- Aby wybrać kilka zdjęć naraz, użyj `cove.media.photo_picker.pick(limit=0)`. Metoda zwraca listę, a 0 oznacza brak limitu.
- Aby zrobić zdjęcie, użyj `cove.media.camera.take_photo()`. Przy pierwszym wywołaniu pojawi się prośba o dostęp do aparatu.
- `cove.media.scan.document()` otwiera systemowy skaner dokumentów, prostuje kolejne strony i zwraca ścieżki do ich obrazów w odpowiedniej kolejności. Przekaż każdą ścieżkę do `scan.text`.
- `cove.media.photo_library.get_latest(limit=1)` pobiera najnowsze zdjęcia i zrzuty ekranu bez otwierania okna wyboru. Wymaga dostępu do całej biblioteki zdjęć, więc system zapyta o zgodę przy pierwszym użyciu.
- `cove.media.scan.barcode_in_image(path=...)` odczytuje kody QR i kody kreskowe z obrazu.

## Co może pójść nie tak

- `needs-foreground` — okno wyboru zdjęcia wymaga otwarcia Cove na ekranie. W skrócie działającym w tle przekaż plik bezpośrednio do `scan.text`, które działa bez okna.
- `invalid-input` — ścieżka nie wskazuje pliku. Użyj ścieżki bezwzględnej lub względnej wobec folderu Cove.
- `permission-denied` — dotyczy tylko aparatu, skanera dokumentów i `photo_library.get_latest`, gdy dostęp jest wyłączony. Włącz go w Ustawieniach › Aplikacje › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Co dalej

- Gotowy skrypt `photo_text.py` znajdziesz w folderze `cove-sdk` w przykładach Cove. W tym samym folderze `camera_and_photos.py` robi zdjęcie, zapisuje obraz w aplikacji Zdjęcia i znajduje najnowszy zrzut ekranu.
- Streść lub przetłumacz tekst. Zobacz [Streszczanie tekstu ze schowka](summarize-clipboard.md) i [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Zapisz wynik jako przypomnienie za pomocą [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Wszystkie metody skanowania znajdziesz w [dokumentacji media](../reference/media.md#media.scan.text).
