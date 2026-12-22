# Salin teks daripada foto

`media.photoPicker.pickSingle` membolehkan anda memilih foto, manakala `media.scan.text` membaca teks dalam foto itu terus pada peranti. Dengan skrip sepuluh baris, anda boleh menukar gambar halaman, papan tanda atau resit kepada teks yang boleh disalin.

## Apa yang akan anda bina

Jalankan skrip dan pilih foto. Teksnya akan dicetak dan disalin ke papan klip.

## Apa yang anda perlukan

- Cove pada iPhone atau iPad, terbuka pada skrin kerana pemilih foto dipaparkan dalam tetingkap.
- Tiada kebenaran diperlukan kerana pemilih foto sistem hanya berkongsi foto yang anda pilih. Rangkaian juga tidak diperlukan kerana teks dibaca terus pada peranti.

<a id="in-python"></a>

## Skrip dalam Python

Simpan sebagai `Scripts/photo_text.py`.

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

- `pick_single` menyalin foto ke `~/Cove SDK/Photos` dan mengembalikan `{path, type, width, height, ...}`. Jika anda membatalkan pilihan, kaedah ini mengembalikan `None`.
- `scan.text` mengembalikan `{text, lines}`. Setiap baris mempunyai `text`, `confidence` (0 hingga 1) dan `box`, iaitu kedudukannya dalam gambar dalam bentuk pecahan yang diukur dari penjuru kiri atas.
- Foto selalunya dalam format HEIC. `scan.text` boleh membaca HEIC, JPEG dan PNG.

<a id="in-node"></a>

## Skrip dalam Node

Simpan sebagai `Scripts/photo-text.mjs`.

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

## Jalankan skrip

Ketik Jalankan dalam editor skrip atau taip dalam terminal:

```sh
python3 Scripts/photo_text.py
```

Anda juga boleh menggunakan gambar yang sudah ada dalam folder Cove terus daripada terminal:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Laluan boleh berbentuk mutlak atau relatif kepada folder Cove (Pada iPhone Saya › Cove dalam app Fail).

## Dapatkan hasil yang lebih baik

- Jika anda tahu bahasanya, nyatakan mengikut turutan keutamaan, seperti `languages=["en-US", "zh-Hans"]`. Secara lalai, bahasa dikesan secara automatik.
- `level="fast"` lebih pantas untuk teks yang besar dan jelas. Tetapan lalai `accurate` lebih sesuai untuk tulisan kecil.
- Simpan hanya baris yang dikenal pasti dengan yakin oleh model menggunakan `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Cara lain untuk mendapatkan gambar

- Pilih beberapa foto sekaligus. `cove.media.photo_picker.pick(limit=0)` mengembalikan senarai (0 bermaksud tiada had).
- Ambil foto baharu. `cove.media.camera.take_photo()` meminta kebenaran menggunakan kamera pada kali pertama.
- Imbas dokumen. `cove.media.scan.document()` membuka pengimbas dokumen sistem, meluruskan setiap halaman dan mengembalikan laluan imej halaman mengikut turutan. Berikan setiap laluan kepada `scan.text`.
- Dapatkan tangkapan skrin terbaharu. `cove.media.photo_library.get_latest(limit=1)` mendapatkan foto dan tangkapan skrin terbaharu tanpa membuka pemilih. Kaedah ini perlu mengakses seluruh pustaka foto, jadi sistem meminta kebenaran pada kali pertama.
- Baca kod QR dan kod bar daripada gambar dengan `cove.media.scan.barcode_in_image(path=...)`.

## Masalah yang mungkin timbul

- `needs-foreground`: pemilih memerlukan Cove dipaparkan pada skrin. Jika pintasan berjalan di latar belakang, berikan fail dan panggil `scan.text` sahaja. Kaedah itu boleh berjalan tanpa tetingkap.
- `invalid-input`: laluan tidak menunjuk kepada fail. Gunakan laluan mutlak atau laluan relatif kepada folder Cove.
- `permission-denied`: ralat ini hanya berlaku apabila akses kamera, pengimbas dokumen atau `photo_library.get_latest` dimatikan. Hidupkan akses dalam Seting › App › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Langkah seterusnya

- Untuk versi yang sedia dijalankan, buka `photo_text.py` dalam folder `cove-sdk` di bahagian Contoh Cove. Fail `camera_and_photos.py` dalam folder itu mengambil foto, menyimpan gambar ke Foto dan mencari tangkapan skrin terbaharu.
- Ringkaskan atau terjemahkan teks dengan [Ringkaskan kandungan papan klip](summarize-clipboard.md) dan [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Simpan hasil sebagai peringatan dengan [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Lihat semua kaedah imbasan dalam [rujukan media](../reference/media.md#media.scan.text).
