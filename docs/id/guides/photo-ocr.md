# Salin teks dari foto

`media.photoPicker.pickSingle` memungkinkan Anda memilih foto. `media.scan.text` membaca teksnya langsung di perangkat. Dengan sepuluh baris skrip, Anda bisa menyalin teks dari foto halaman, papan tanda, atau struk.

## Yang akan Anda buat

Jalankan skrip dan pilih foto. Teksnya akan dicetak dan disalin ke papan klip.

## Yang Anda perlukan

- Cove di iPhone atau iPad, terbuka di layar agar jendela pemilih foto bisa muncul.
- Pemilih foto bawaan sistem hanya membagikan foto yang Anda pilih, jadi tidak perlu meminta izin. Teks dibaca langsung di perangkat tanpa koneksi internet.

<a id="in-python"></a>

## Skrip Python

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

- `pick_single` menyalin foto ke `~/Cove SDK/Photos` dan mengembalikan `{path, type, width, height, ...}`. Jika dibatalkan, hasilnya `None`.
- `scan.text` mengembalikan `{text, lines}`. Setiap baris memiliki `text`, `confidence` (0 hingga 1), dan `box`, yaitu posisi di gambar dalam koordinat pecahan yang diukur dari sudut kiri atas.
- Foto sering berformat HEIC. `scan.text` bisa membaca HEIC, JPEG, dan PNG.

<a id="in-node"></a>

## Skrip Node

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

Ketuk Run di editor skrip atau ketik perintah berikut di terminal.

```sh
python3 Scripts/photo_text.py
```

Gambar yang sudah ada di folder Cove juga bisa dibaca dari terminal.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Gunakan jalur absolut atau jalur relatif terhadap folder Cove (Di iPhone Saya › Cove di app File).

## Hasil yang lebih baik

- Jika tahu bahasa teksnya, cantumkan sesuai urutan prioritas dengan `languages=["en-US", "zh-Hans"]`. Secara bawaan, bahasa dideteksi otomatis.
- `level="fast"` lebih cepat untuk teks besar dan jelas. Pengaturan bawaan `accurate` lebih cocok untuk tulisan kecil.
- Simpan hanya baris dengan tingkat keyakinan yang cukup tinggi menggunakan `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Cara lain mendapatkan gambar

- Untuk memilih beberapa foto sekaligus, `cove.media.photo_picker.pick(limit=0)` mengembalikan daftar (0 berarti tanpa batas).
- Untuk mengambil foto baru, gunakan `cove.media.camera.take_photo()`. Akses kamera diminta saat pertama kali digunakan.
- Untuk memindai dokumen, `cove.media.scan.document()` membuka pemindai dokumen bawaan, meluruskan setiap halaman, dan mengembalikan jalur gambar sesuai urutan halaman. Teruskan setiap jalur ke `scan.text`.
- Untuk mendapatkan tangkapan layar terbaru, `cove.media.photo_library.get_latest(limit=1)` mengembalikan foto dan tangkapan layar terbaru tanpa membuka pemilih. Metode ini memerlukan akses ke seluruh perpustakaan foto, jadi sistem meminta izin saat pertama kali digunakan.
- Untuk membaca kode QR dan kode batang dari gambar, gunakan `cove.media.scan.barcode_in_image(path=...)`.

## Jika terjadi masalah

- `needs-foreground` berarti pemilih foto memerlukan Cove terbuka di layar. Jika memakai pintasan di latar belakang, teruskan file dan panggil `scan.text` saja karena metode ini tidak memerlukan jendela.
- `invalid-input` berarti jalur tidak mengarah ke file. Gunakan jalur absolut atau jalur relatif terhadap folder Cove.
- `permission-denied` hanya muncul untuk kamera, pemindai dokumen, atau `photo_library.get_latest` jika aksesnya dinonaktifkan. Aktifkan di Pengaturan › App › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Langkah berikutnya

- Coba `photo_text.py` di folder `cove-sdk` dalam Contoh Cove. Di folder yang sama, `camera_and_photos.py` mengambil foto, menyimpan gambar ke Foto, dan mencari tangkapan layar terbaru.
- Ringkas atau terjemahkan teks dengan [Ringkas isi papan klip](summarize-clipboard.md) dan [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Simpan hasil sebagai pengingat dengan [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Lihat semua metode pemindaian di [referensi media](../reference/media.md#media.scan.text).
