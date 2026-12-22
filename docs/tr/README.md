# Cove SDK

Birkaç satır kodla iPhone veya iPad'inize işler yaptırın: her sabah bir anımsatıcı, düğmeli bir araç takımı, bir fotoğraftaki metin. Cove SDK, Cove'un içinde yerleşik olarak gelir. Kurulacak hiçbir şey yoktur, çevrimdışı çalışır ve Python, Node ve terminalde aynıdır.

## Neler yapabilirsiniz

Bunların her biri, kopyalamaya hazır tüm betiği içeren kısa bir tariftir.

- **[Düğmeli bir araç takımı](guides/water-widget.md)**: Cove'u açmadan, Ana Ekran'ınızdan içtiğiniz su bardaklarını sayın.
- **[Tek bildirimde gününüz](guides/morning-agenda.md)**: Her sabah takviminizden bugünün etkinlikleri.
- **[Bir fotoğraftan metin](guides/photo-ocr.md)**: Bir fotoğraf seçin ve içindeki metni kopyalayın.
- **[Kopyaladıklarınızı özetleyin](guides/summarize-clipboard.md)**: Apple'ın aygıt içi yapay zekası, ücretsiz ve gizli.
- **[Bir web sayfasını kaydedin](guides/save-web-page.md)**: Herhangi bir makaleyi temiz Markdown olarak saklayın.
- **[Safari ve Paylaşım Sayfası](guides/safari-and-share.md)**: Safari'de kullanıcı betikleri çalıştırın ve sayfaları, metinleri veya fotoğrafları Cove'a gönderin.
- **[Kestirmeler veya Siri'den çalıştırın](guides/shortcuts.md)**: Girdi verin ve sonuç alın.
- **[Neredeyim ve hava durumu](guides/location-weather.md)**: Adresiniz, hava tahmini ve yakındaki kahveciler.
- **[Hazır örnekler](examples.md)**: Aygıtınızda zaten mevcut. Birini açın ve Çalıştır'a basın.

## İlk betiğiniz

Bu bir dakikadan az sürer. Cove'u açın, `hello.py` (veya Node için `hello.mjs`) adında yeni bir dosya oluşturun ve şunu yapıştırın:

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

Düzenleyicinin sağ üstündeki ▶ (Çalıştır) düğmesine basın. İlk seferde iOS, Cove'un bildirim gönderip gönderemeyeceğini sorar: İzin Ver'e dokunun. Bir bildirim görünür ve aygıtınız merhaba der.

Bir SDK çağrısı bundan ibarettir: `notify` gibi bir ad ve başlık gibi birkaç değer. [Başlarken](getting-started.md), bir soru ve bir yanıtla bir adım daha ileri gider.

## Neler yapabilir

- Bildirimler, Ana Ekran araç takımları, Canlı Etkinlikler ve Spotlight araması.
- Takvimleriniz, anımsatıcılarınız ve kişileriniz, konumunuz, haritalar, alarmlar ve sayaçlar, hava durumu ve Sağlık.
- Fotoğraflar ve kamera, metin ve QR kod okuma, konuşma ve dinleme, ses çalma ve kaydetme.
- Pano, parolalar ve anahtarlar için Anahtar Zinciri, dosya seçici ve iCloud Drive.
- Ekranda uyarılar, listeler, tarih seçiciler, dosya önizlemeleri ve web sayfaları.
- Kestirmeler ve Siri, betiklerinizi çalıştıran bağlantılar ve Apple'ın aygıt içi yapay zekası ile çevirisi.

Her şey aygıtınızda çalışır. Cove'un arada bir sunucusu yoktur: Kendi betiğiniz bir yere göndermedikçe takviminiz, fotoğraflarınız ve konumunuz asla iPhone veya iPad'inizden dışarı çıkmaz.

## Göreceğiniz terimler

- **Yöntem**: SDK'nın yapabileceği bir şey; örneğin `pim.calendar.getEvents` (takvim etkinliklerini okuma). Son noktadan önceki kısım grubunu belirtir: kişisel veriler için `pim`, fotoğraflar ve ses için `media` gibi.
- **Parametre**: Bir yönteme verdiğiniz değer; örneğin bir bildirimin `title` değeri.
- **İzin**: iOS, Cove'un takviminizi, fotoğraflarınızı, konumunuzu ve diğer özel verilerinizi kullanabilmesinden önce size bir kez sorar. Yanıtınızı daha sonra Ayarlar › Uygulamalar › Cove bölümünden değiştirebilirsiniz.
- **JSON**: Verileri metin olarak yazmanın basit bir yolu; örneğin `{"title": "Hi"}`. Terminal bunu parametreler ve sonuçlar için kullanır.
- **Promise ve await**: Node'da bir çağrı bir Promise döndürür; bu "yanıt birazdan gelecek" anlamına gelir. Yanıtı beklemek için çağrının önüne `await` yazın.

## Bundan sonra nereye gitmeli

- [Başlarken](getting-started.md): Python, Node ve terminaldeki ilk betikleriniz, adım adım.
- [Örnekler](examples.md): Hazır betikler, her birinin ne yaptığı ve nasıl açılacağı.
- [Bir şeyler ters gittiğinde](troubleshooting.md): Her hata sade bir dille ve ne yapmanız gerektiğiyle.
- [Yapay zeka asistanlarıyla kullanın](ai-assistants.md): ChatGPT, Claude, Codex veya Cursor'ın sizin için Cove betikleri yazmasına izin verin.
- [Kavramlar](concepts.md): Çağrıların, izinlerin, arka planın ve dosyaların nasıl çalıştığı.
- [Scriptable'dan geçiş](from-scriptable.md): Her Scriptable API'si ve Cove'da onun yerine ne kullanılacağı.
- [Pythonista'dan geçiş](from-pythonista.md): Cove'daki Pythonista modülleri, nelerin çalışıp nelerin çalışmadığı.
- [Apple'ın Python paketi (apple_fm_sdk)](apple-foundation-models.md): Apple'ın aygıt içi modeli için Cove'da yerleşik resmi paketi: Mac'tekiyle aynı kodla konuşmalar, akış ve araçlar.
- [Başvuru](reference/index.md): Python, Node ve terminal kullanımı ile birer örnekle her yöntem.

Bu belgeleri Cove içinden açmak için Yardım menüsünden veya Komut Paleti'nden (Cove'un tüm komutlarının aranabilir listesi; klavyede ⇧⌘P) **Cove SDK: Open Documentation** komutunu çalıştırın. Belgeleri bu web sitesinde kendi dilinizde açar. Çevrimdışı olduğunuz zamanlar için Cove'un içinde İngilizce bir kopya yerleşik olarak bulunur.
