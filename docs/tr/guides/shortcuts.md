# Kestirmeler’den ve bağlantılardan betik çalıştırın

Cove’un Kestirmeler eylemleri Python, Node veya kabuk betiklerinizi Cove’u açmadan çalıştırır. `shortcuts.getInput` girdi metnini alır, `shortcuts.setOutput` çıktı metnini verir. `shortcuts.run` bir betikten kestirme çağırır. `cove://run` bağlantıları ise dilediğiniz yerden betik başlatır.

## Cove’un Kestirmeler eylemleri

| Eylem | Ne yapar? |
| --- | --- |
| **Python Kodu Çalıştır** | Yazdığınız kodu, Cove’u açmadan Cove Python’da çalıştırır. Argümanları `sys.argv[1:]` olarak iletir. Kodun yazdırdığı çıktıyı döndürür. |
| **Python Betiği Çalıştır** | Cove klasöründeki bir `.py` dosyasını (örneğin `Scripts/report.py`) Cove’u açmadan çalıştırır. Argümanları `sys.argv[1:]` olarak iletir. |
| **Kabuk Komutu Çalıştır** | Cove’u açmadan, Cove’un Linux ortamında ve Cove klasöründe komut çalıştırır. Girdiyi standart girdiye iletir. Node (`node Scripts/tool.mjs`), Bash ve diğer diller için kullanabilirsiniz. |
| **Cove’da Komut Çalıştır** | Cove’u açar ve komutu yeni bir terminalde çalıştırır. Çıktıyı terminalde görebilirsiniz. |

Tüm eylemler kişisel otomasyonlarda ve Siri ile çalışır. İlk üç eylemde Hata Durumunda Durdur seçeneğini açabilirsiniz. Böylece betik hatayla sonlandığında kestirme durur.

## Girdi ve çıktı

`shortcuts.getInput()`, kestirmenin o çalıştırmada verdiği metni, yani **Kabuk Komutu Çalıştır** eyleminin Girdi alanını döndürür. Çalıştırma Kestirmeler’den başlatılmadıysa Python’da `None`, Node’da `null` döndürür. Python eylemlerinde metni Argümanlar alanından verin ve `sys.argv` ile okuyun.

`shortcuts.setOutput` eylemin döndüreceği sonucu belirler. Bu değer, betiğin yazdırdığı çıktının tamamının yerini alır. Metin olduğu gibi, listeler ve nesneler ise JSON metni olarak döndürülür. Çalıştırmayı Kestirmeler başlatmadıysa yöntem false döndürür.

**Kabuk Komutu Çalıştır** eyleminin komut alanına `python3 Scripts/words.py`, Girdi alanına da bir metin yazarak şu Python betiğini çalıştırabilirsiniz.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Kestirme `{"words": 12, "characters": 64}` sonucunu alır. Değerleri okumak için Girdiden Sözlük Al eylemini kullanın.

Aynı işlemi Node’da `node Scripts/words.mjs` komutuyla yapabilirsiniz.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash’te terminal komutuyla şöyle yapabilirsiniz.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Pencere olmadan neler çalışır?

Yukarıdaki eylemler, araç takımı düğmeleri ve x-callback-url bağlantıları, Cove kapalıyken betiğinizi çalıştırabilir.

- Pencere gerektirmeyen yöntemler çalışır. Bunlar arasında bildirimler, takvim, anımsatıcılar, kişiler, dosyalar, Anahtar Zinciri, iCloud, `web.evaluate`, aygıttaki model ve araç takımları bulunur.
- Ekranda bir şey gösteren veya Cove’un ekranda açık olmasını gerektiren yöntemler `needs-foreground` hatası verir. Bunlar arasında `ui.*`, seçiciler, kamera, paylaşma sayfası, pano okuma, güncel konum, dokunuş geri bildirimi ve `shortcuts.run` bulunur.
- İzinler yalnızca Cove açıkken istenir. Otomasyonu kurmadan önce betiği Cove’da bir kez çalıştırıp izin sorularını yanıtlayın.
- Arka plandaki uygulamalara daha az bellek ayrılır. Sistem, büyük NumPy dizileri veya Pandas tabloları kullanan betikleri durdurabilir. Böyle betikler için **Cove’da Komut Çalıştır** eylemini kullanın.

Denemeden önce kontrol edebilirsiniz. Pencere yoksa `cove.app.capabilities.get()["methods"]["ui.alert"]` sonucu `{"available": false, "reason": "needs-foreground"}` olur.

## Bir betikten kestirme çalıştırın

`shortcuts.run` Kestirmeler uygulamasını açar, tam adını verdiğiniz kestirmeyi çalıştırır, Cove’a geri döner ve kestirmenin çıktısını metin olarak verir. Cove ekranda açık olmalıdır.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Kestirme çıktı vermezse veya siz durdurursanız yöntem `None` (`null`) döndürür. Kestirmeler’den geri dönülmezse `timeout` saniye (varsayılan 300) sonra `timeout` hatası verir. `shortcuts.open(name="Log Water")` ise yalnızca kestirmeyi gösterir.

## Bağlantıyla betik başlatın

Herhangi bir uygulama, web sayfası veya kestirme (URL’leri Aç), Cove klasöründeki bir betiği başlatabilir.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script`, Cove klasörüne göreli veya mutlak bir yoldur. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ve kabuk betikleri çalışır.
- Her `arg` bir argümana dönüşür (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` ile verilen metni betik `cove.context["input"]` içinde bulur.
- Cove açılır ve betiği yeni bir terminalde çalıştırır. İlk seferde Çalıştır, Her Zaman İzin Ver ve Vazgeç seçeneklerini gösterir. Her web sayfası böyle bir bağlantı açabildiği için yalnızca güvendiğiniz betiklerin bu şekilde çalışmasına izin verin.

Terminal açmadan betik çalıştırmak ve çıktısını almak için x-callback-url biçimini kullanın.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Betik 0 durum koduyla biterse Cove, `x-success` adresini `result=<what it printed>` ile açar. Aksi durumda `x-error` adresini `errorMessage` ve `errorCode` ile açar.

## Betiğin nasıl başlatıldığını öğrenin

`cove.context` (Python) ve `context` (Node), betiğin nasıl başlatıldığını belirtir. Betiği kendiniz başlattığınızda veya bir Kestirmeler eylemiyle çalıştırdığınızda değer `{}` olur. Kestirmeler eyleminde `shortcuts.getInput()` kullanın.

| `source` | Başlatan | Bağlamdaki diğer bilgiler |
| --- | --- | --- |
| `link` | Bir `cove://run` bağlantısı | `url`, `input` |
| `x-callback-url` | Bir `cove://x-callback-url/run` bağlantısı | `url`, `input` |
| `notification` | `run` ile gönderilen bir bildirime dokunma | `notification` alanında `{id, action}` (`open` veya düğmenin kimliği) |
| `widget` | Bir araç takımının düğmesi veya yenileme betiği | `widget` (araç takımının kimliği), `action` (`button` veya `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Bağlam, `COVE_CONTEXT` ortam değişkeninde JSON olarak tutulur. Kabuk betikleri ve diğer diller de bu bilgiyi okuyabilir.

## Karşılaşabileceğiniz sorunlar

- Eylem sonuç döndürmüyorsa betik herhangi bir çıktı yazdırmamış ve `setOutput` çağrısı yapmamış olabilir. Ne olduğunu görmek için Cove’daki Son Çalıştırmalar’a bakın. Bu görünüm araç takımı olarak da kullanılabilir.
- `needs-foreground`, betiğin Cove’un ekranda açık olmasını gerektiren bir yöntem kullandığını belirtir. Yukarıdaki listeye bakın.
- `permission-denied`, izin verilmediğini belirtir. Ayarlar › Uygulamalar › Cove bölümünden izni açın.
- Bağlantı hiçbir şey yapmıyorsa `script` yolu Cove klasöründe bulunmuyor olabilir veya Vazgeç’e dokunmuş olabilirsiniz.

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe çalıştırmaya hazır `shortcuts_io.sh` (Kabuk Komutu Çalıştır ile girdi ve çıktı) ve `run_from_link.py` (betiği başlatan bir `cove://run` bağlantısı, bir Spotlight öğesi ve `cove.context` içeriği) örneklerini bulabilirsiniz.
- Her sabah çalışan bir otomasyon kurun. [Gününüz tek bir sabah bildiriminde](morning-agenda.md)
- Safari’nin paylaşma menüsünden bir kestirmeyle betik çalıştırın. [Bir web sayfasını Markdown olarak kaydedin](save-web-page.md)
- İzinler, arka planda çalıştırma ve hatalar hakkında ayrıntılı bilgi alın. [Kavramlar](../concepts.md)
