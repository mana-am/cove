# Başlangıç

İlk Cove SDK betiğinizi hazırlamak yalnızca birkaç dakika sürer: bir bildirim gönderir ve sesli olarak merhaba der. Cove dışında başka hiçbir şeye ihtiyacınız yoktur: `cove` modülü (betiklerinizin Cove ile iletişim kuran bölümü) yerleşik olarak gelir, bu nedenle kurmanız gereken bir şey yoktur.

## Python

Cove'da açık olan herhangi bir klasörde `hello.py` adında bir dosya oluşturun:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Düzenleyicinin sağ üst köşesindeki ▶ (Çalıştır) düğmesine basın veya Cove'un terminaline `python3 hello.py` yazın. İlk seferde iOS, Cove'un bildirim göndermesine izin verip vermediğinizi sorar: İzin Ver'e dokunun. Ardından bildirim görünür ve aygıtınız "Hello from Cove" der.

Python'da her çağrı tamamlanana kadar bekler ve sonucu döndürür. Adlarda alt çizgi kullanılır ve her parametre (çağrıya verdiğiniz bir değer) adlandırılmıştır: `title="..."`.

### Cove Python ve Linux Python

Cove iki Python ortamı içerir ve `cove` modülü her ikisinde de çalışır:

- **Cove Python (`python3`, `pip`, ▶ Çalıştır düğmesi, not defterleri ve Kestirmeler)**: Uygulamanın içinde yerel olarak çalışan Python 3.14. Milisaniyeler içinde başlar; NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ve `apple_fm_sdk` yerleşik olarak geldiği için çevrimdışı çalışır ve `pip install` ile saf Python paketleri yüklemenize olanak tanır.
- **Linux Python (`python3-linux`, `pip-linux` veya `COVE_PYTHON_DISABLE=1`)**: Cove'un terminal ortamındaki tam Linux Python'dur. Bir paket yerel C/Rust derlemesi ya da Linux sistem kütüphaneleri gerektirdiğinde veya Cove'un klasörleri dışındaki dosyalarla çalışırken kullanın.

## JavaScript ve TypeScript

`hello.mjs` adında bir dosya oluşturun:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Çalıştır) düğmesine basın veya terminale `node hello.mjs` yazın. Node'da her çağrı bir Promise döndürür: Bu, JavaScript'in "yanıt birazdan gelecek" deme biçimidir. Yanıtı beklemek için çağrının başına `await` yazın. Parametreler tek bir nesne olarak verilir: `{ title: '...' }`. `.mjs` uzantısı, dosyanın en üst düzeyinde `await` kullanmanıza olanak tanır. Bir `.js` dosyasında ise bir `async` işlevinin içinde `const { notify } = require('cove')` kullanın. TypeScript mi tercih ediyorsunuz? Dosyayı `hello.ts` olarak adlandırın: Cove dosyayı olduğu gibi çalıştırır ve düzenleyici her yöntemin türlerini bilir.

## Terminal

Cove'un terminalindeki herhangi bir program `cove call` ile SDK'yı kullanabilir; böylece Bash, PHP, Ruby ve Linux programlarından da çalışır:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call`, yöntemin tam adını ve parametrelerini JSON (metin olarak yazılmış veri, örneğin `{"text":"Hi"}`) biçiminde alır ve sonucu JSON olarak yazdırır. Sonuç olmadığında (`null`, örneğin Vazgeç'e dokunulduktan sonra) hiçbir şey yazdırmaz. `cove methods`, her yöntemi ve şu anda kullanılıp kullanılamayacağını listeler.

## Soru sorma

İletişim kutuları da aynı şekilde çalışır. Bu betik adınızı sorar ve sizi selamlar:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Vazgeç'e dokunduğunuzda çağrı Python'da `None`, Node'da ise `null` döndürür. Bu bir hata değildir.

## Bir şeyler ters gittiğinde

Çalışmayan bir çağrı, nedenini belirten bir kodla hata fırlatır:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

En yaygın kodlar: `permission-denied` (bir izni reddettiniz; Ayarlar › Uygulamalar › Cove bölümünden değiştirin) ve `needs-foreground` (yöntem ekranda bir şey gösterir, bu nedenle Cove'un açık olması gerekir). Tüm kodlar, sade bir dille açıklamaları ve ne yapmanız gerektiği için: [Bir şeyler ters gittiğinde](troubleshooting.md).

## Çalıştırmaya hazır örnekler

Cove, SDK'nın her bölümü için kısa örnek betiklerle birlikte gelir. Cove'da **Dosya › Örnekleri Aç**'ı seçin (veya Cove simgesine basılı tutup **Örnekler ve Kurslar**'ı seçin), `cove-sdk` klasörünü açın, bir dosya seçin ve ▶ düğmesine basın. [Örnekler](examples.md) sayfası tümünü, her birinin ne yaptığını ve isteyebileceği izni listeler.

- `hello_device.py`: Yukarıdaki betikler tek dosyada: aygıt bilgileri, hissedebileceğiniz bir dokunuş, sesli bir cümle.
- `dialogs.py`: Metin alanları, listeler, tarihler, uyarılar ve başlıklar.
- `notifications.py`: Dokunduğunuzda betiği yeniden çalıştıran düğmelere sahip bir bildirim.
- `device_status.sh`: Aynı işlemin `cove call` ve `jq` ile bash'ten yapılışı.

Her örnek, aygıtta bulunmayan bir özelliği (örneğin simülatörde kamera olmaması) kısa bir mesajla ele alır; böylece hepsini çalıştırabilirsiniz.

## Sonraki adımlar

- Bir ana ekran araç takımı yapın: [Su araç takımı](guides/water-widget.md).
- Her sabah bugünün etkinliklerini alın: [Sabah gündemi](guides/morning-agenda.md).
- Kestirmeler veya Siri'den bir betik çalıştırın: [Kestirmeler](guides/shortcuts.md).
- Apple'ın kendi Python paketiyle, Mac'tekiyle aynı kodu kullanarak Apple'ın aygıt içi modeliyle konuşun: [Apple'ın Python paketi (apple_fm_sdk)](apple-foundation-models.md).
- Bir yapay zeka asistanının sizin için betik yazmasını sağlayın: Komut Paleti'nden **Cove SDK: Add Instructions for AI to This Project** komutunu çalıştırın veya [Yapay zeka asistanlarıyla kullanım](ai-assistants.md) sayfasına bakın.
- Bu belgeleri Cove'dan açın: Komut Paleti'nden veya Yardım menüsünden **Cove SDK: Open Documentation** komutunu çalıştırın. Belgeleri web sitesinde kendi dilinizde veya çevrimdışı olduğunuzda Cove'da yerleşik İngilizce kopyasıyla açar.
- Tüm yöntemleri görün: [Başvuru](reference/index.md).
