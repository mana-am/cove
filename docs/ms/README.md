# Cove SDK

Jadikan iPhone atau iPad anda melakukan pelbagai perkara dengan hanya beberapa baris kod: peringatan setiap pagi, widget dengan butang, atau teks dalam foto. Cove SDK terbina dalam Cove. Tiada apa-apa yang perlu dipasang, ia berfungsi secara luar talian, dan ia berfungsi dengan cara yang sama dalam Python, Node dan terminal.

## Apa yang boleh anda buat

Setiap satu daripada ini ialah resipi ringkas dengan keseluruhan skrip, sedia untuk disalin.

- **[Widget dengan butang](guides/water-widget.md)**: Kira gelas air daripada Skrin Utama anda, tanpa membuka Cove.
- **[Hari anda dalam satu pemberitahuan](guides/morning-agenda.md)**: Acara hari ini daripada kalendar anda, setiap pagi.
- **[Teks daripada foto](guides/photo-ocr.md)**: Pilih foto dan salin teks di dalamnya.
- **[Ringkaskan apa yang anda salin](guides/summarize-clipboard.md)**: AI pada peranti Apple, percuma dan peribadi.
- **[Simpan halaman web](guides/save-web-page.md)**: Simpan mana-mana artikel sebagai Markdown yang kemas.
- **[Safari dan Helaian Kongsi](guides/safari-and-share.md)**: Jalankan skrip pengguna dalam Safari dan hantar halaman, teks atau foto ke Cove.
- **[Jalankan daripada Pintasan atau Siri](guides/shortcuts.md)**: Masukkan input dan dapatkan hasilnya semula.
- **[Di manakah saya, dan cuaca](guides/location-weather.md)**: Alamat anda, ramalan cuaca dan kopi berdekatan.
- **[Contoh sedia ada](examples.md)**: Sudah ada pada peranti anda. Buka satu dan tekan Run.

## Skrip pertama anda

Ini mengambil masa kurang daripada seminit. Buka Cove, buat fail baharu bernama `hello.py` (atau `hello.mjs` untuk Node), dan tampal ini:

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

Tekan ▶ (Run) di bahagian atas sebelah kanan editor. Kali pertama, iOS akan bertanya sama ada Cove boleh menghantar pemberitahuan: ketik Benarkan. Pemberitahuan akan muncul, dan peranti anda akan menyebut helo.

Itulah sahaja panggilan SDK: satu nama, seperti `notify`, dan beberapa nilai, seperti tajuk. [Bermula](getting-started.md) melangkah satu langkah lebih jauh, dengan soalan dan jawapan.

## Apa yang boleh dilakukannya

- Pemberitahuan, widget Skrin Utama, Aktiviti Langsung dan carian Spotlight.
- Kalendar, peringatan dan kenalan anda, lokasi, peta, penggera dan pemasa, cuaca serta Kesihatan.
- Foto dan kamera, membaca teks dan kod QR, bercakap dan mendengar, memainkan dan merakam bunyi.
- Papan keratan, Rantai Kunci untuk kata laluan dan kunci, pemilih fail dan iCloud Drive.
- Amaran, senarai, pemilih tarikh, pratonton fail dan halaman web, pada skrin.
- Pintasan dan Siri, pautan yang menjalankan skrip anda, serta AI dan terjemahan pada peranti Apple.

Semuanya berjalan pada peranti anda. Cove tidak mempunyai pelayan di tengah-tengah: kalendar, foto dan lokasi anda tidak pernah meninggalkan iPhone atau iPad anda melainkan skrip anda sendiri menghantarnya ke suatu tempat.

## Istilah yang akan anda lihat

- **Method**: satu perkara yang boleh dilakukan oleh SDK, seperti `pim.calendar.getEvents` (membaca acara kalendar). Bahagian sebelum titik terakhir ialah kumpulannya: `pim` untuk data peribadi, `media` untuk foto dan bunyi, dan sebagainya.
- **Parameter**: nilai yang anda berikan kepada method, seperti `title` bagi pemberitahuan.
- **Permission**: iOS meminta kebenaran anda sekali sebelum Cove boleh menggunakan kalendar, foto, lokasi dan perkara peribadi lain. Anda boleh menukar jawapan anda kemudian dalam Seting › Apps › Cove.
- **JSON**: cara mudah untuk menulis data sebagai teks, seperti `{"title": "Hi"}`. Terminal menggunakannya untuk parameter dan hasil.
- **Promise dan await**: dalam Node, panggilan mengembalikan Promise, yang bermaksud "jawapannya akan tiba sebentar lagi". Tulis `await` di hadapan panggilan untuk menunggunya.

## Ke mana seterusnya

- [Bermula](getting-started.md): skrip pertama anda dalam Python, Node dan terminal, langkah demi langkah.
- [Contoh](examples.md): skrip sedia ada, fungsi setiap satunya dan cara membukanya.
- [Apabila sesuatu tidak kena](troubleshooting.md): setiap ralat dalam bahasa yang mudah, dan apa yang perlu dilakukan.
- [Guna dengan pembantu AI](ai-assistants.md): biarkan ChatGPT, Claude, Codex atau Cursor menulis skrip Cove untuk anda.
- [Konsep](concepts.md): cara panggilan, kebenaran, latar belakang dan fail berfungsi.
- [Datang daripada Scriptable](from-scriptable.md): setiap API Scriptable dan apa yang perlu digunakan dalam Cove sebagai ganti.
- [Datang daripada Pythonista](from-pythonista.md): modul Pythonista dalam Cove, apa yang berfungsi dan apa yang tidak.
- [Pakej Python Apple (apple_fm_sdk)](apple-foundation-models.md): pakej rasmi Apple untuk model pada perantinya, terbina dalam Cove: perbualan, penstriman dan alatan, dengan kod yang sama seperti pada Mac.
- [Rujukan](reference/index.md): setiap method, dengan penggunaan Python, Node dan terminal serta contoh.

Untuk membuka dokumen ini daripada Cove, jalankan **Cove SDK: Open Documentation** daripada menu Help, atau daripada Command Palette (senarai boleh cari bagi semua arahan Cove; ⇧⌘P pada papan kekunci). Ia membukanya di laman web ini dalam bahasa anda. Salinan bahasa Inggeris terbina dalam Cove untuk ketika anda berada di luar talian.
