# Kavramlar

Bu sayfa Cove SDK'nın nasıl çalıştığını açıklar: bir çağrı nasıl iletilir, neler ters gidebilir, hangi izinler gerekir, arka planda neler çalışır ve dosyalar nereye gider. Bir kez okuyun; kılavuzlar ve başvuru belgeleri bunun üzerine kuruludur.

## Bir çağrı nasıl çalışır

Her yöntemin `pim.calendar.getEvents` gibi tek bir tam adı vardır. Cove bu yöntemlerin tek bir tablosunu tutar. Python, Node ve terminal aynı tabloya ulaşır; bu nedenle aynı yöntem her yerde aynı şekilde davranır.

- **Python** (Cove Python: Cove terminalinde `python3`, Çalıştır düğmesi, not defterleri, Kestirmeler işlemleri): `import cove`. Çağrı tamamlanana kadar bekler ve sonucu döndürür. Adlarda alt çizgi kullanılır (`cove.pim.calendar.get_events`) ve her parametre adlandırılır (`start_date="2026-12-15"`). Bir çağrı beklerken diğer Python iş parçacıkları çalışmaya devam eder.
- **Node** (Cove Node: Cove terminalinde `node` ve Çalıştır düğmesi): `import { pim } from 'cove'` veya `const { pim } = require('cove')`. Çağrı bir Promise döndürür. Adlarda camelCase kullanılır ve parametreler tek bir nesne olarak verilir (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` sonucu `jq` için hazır JSON olarak yazdırır; sonuç null olduğunda (İptal, hiçbir şey bulunamadı) hiçbir şey yazdırmaz, böylece `[ -z "$answer" ]` ile bunu anlayabilirsiniz. Her dilden ve her Linux programından çalışır. Çağrı başarılı olduğunda 0, başarısız olduğunda 1, yöntem adı veya parametreler yanlış olduğunda 2 ve Ctrl+C sonrasında 130 çıkış koduyla sonlanır. İki kısa komut: `cove notify "Title" "Text"` ve `cove methods`.

Parametreler ve sonuçlar JSON formatındadır; verileri metin olarak yazmanın basit bir yoludur: metin, sayılar, true ve false, listeler ve nesneler. Tarihler `2026-12-15` veya `2026-12-15T09:30` (saat dilimi olmadan yerel saat) gibi ISO 8601 metinleridir.

En sık kullanılan yöntemlerin Python ve Node'da kısa adları vardır: `cove.notify`, `cove.speak`, `cove.copy` ve `cove.paste`.

`cove` modülü Cove ile birlikte gelir ve her zaman uygulamayla eşleşir. `cove` adlı bir paketi `pip install` veya `npm install` ile kurmayın; zaten önce Cove'un kendi modülü bulunur. Kullandığınız Cove sürümü modüldeki bir yöntemden daha yeniyse yöntemi adıyla çağırın: Python'da `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`, Node'da `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`.

Modül yalnızca iPhone ve iPad'deki Cove içinde çalışır (`python3`, `python3-linux` ve Cove `node`). Bir bilgisayarda veya Linux'taki `node-linux` içinde `needs-app` hatası verir. Diğer Linux programları `cove call` kullanabilir.

<a id="errors"></a>

## Hatalar

Çalışmayan bir çağrı Python'da `cove.CoveError`, Node'da `CoveError` hatası yükseltir. Terminalde `cove call` komutu `cove: <code>: <message>` yazdırır. Hatada bir `code`, bir mesaj ve daha sonra yeniden denemenin işe yarayıp yaramayacağını belirten `retryable` alanı bulunur.

| Kod | Ne oldu | Yeniden denenebilir |
| --- | --- | --- |
| `permission-denied` | Kullanıcı izin vermedi (sistem izni veya terminal erişimi). | hayır |
| `needs-foreground` | Cove'un ekranda açık olması gerekiyor, ancak değil (araç takımı düğmesi, arka planda çalışan bir Kestirme). | evet |
| `capability-unavailable` | Bu cihaz veya sistem bunu yapamıyor: kamera yok, eski bir iOS sürümü, Apple Intelligence kapalı, ağ yok. | hayır |
| `invalid-input` | Bir parametre eksik, yanlış türde veya alamayacağı bir değerde. | hayır |
| `busy` | Şu anda başka bir şey bunu kullanıyor. | evet |
| `timeout` | Yöntemin izin verdiğinden daha uzun sürdü. Cove durdurdu. | evet |
| `cancelled` | Program durdurdu: Ctrl+C veya program önce sonlandı. | hayır |
| `unknown-method` | Bu Cove sürümünde böyle bir yöntem yok. Cove'u güncelleyin veya adı kontrol edin. | hayır |
| `native-error` | iOS bir hata bildirdi. Mesaj hatanın ne olduğunu söyler. | hayır |
| `needs-app` | Modül Cove dışında çalışıyor. | hayır |

Her biri için ne yapılacağı açık bir dille burada anlatılır: [Bir şeyler ters gittiğinde](troubleshooting.md).

Kullanıcının iptal etmesi bir hata değildir. Biri bir iletişim kutusunda İptal'e dokunduğunda, bir seçiciyi veya paylaşım sayfasını kapattığında çağrı Python'da `None`, Node'da `null` döndürür. Bunu her zaman kontrol edin.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Ctrl+C ile iptal etme

Bir çağrı beklerken terminalde Ctrl+C tuşlarına basarsanız çağrı da iptal edilir: açık bir iletişim kutusu kapanır, konuşma durur, bir web sayfasının yüklenmesi durur. Python'da her zamanki `KeyboardInterrupt` hatasını alırsınız. `cove call` 130 çıkış koduyla sonlanır. Bir Node programı sonlandığında tamamlanmamış çağrıları iptal edilir.

Her yöntemin bir zaman sınırı da vardır. Süre dolduğunda Cove çağrıyı iptal eder ve çağrı `timeout` hatasıyla başarısız olur. İletişim kutuları ve seçiciler en fazla on dakika, diğer çoğu çağrı ise 30 saniye bekler. Başvuru belgeleri her yöntemin sınırını listeler.

## İzinler

Kişisel verileri okuyan veya donanımı kullanan yöntemler ilk kullanımda sistem izni ister: Takvimler, Anımsatıcılar, Kişiler, Konum, Fotoğraflar, Kamera, Mikrofon, Konuşma Tanıma, Bildirimler, Hareket ve Fitness, Bluetooth, Sağlık ve Alarmlar. Başvuru belgeleri her yöntemin hangi izne ihtiyaç duyduğunu belirtir.

- İlk çağrı sistem istemini gösterir. Bu ilk çağrıyı Cove ekranda açıkken yapın; örneğin betiği düzenleyiciden bir kez çalıştırarak.
- Kullanıcı hayır derse çağrılar `permission-denied` hatasıyla başarısız olur. Kullanıcı bunu Ayarlar › Uygulamalar › Cove bölümünden değiştirebilir.
- Bazı alanlarda `pim.calendar.requestAccess` gibi yalnızca izin isteyen bir yöntem bulunur. Buna ihtiyacınız yoktur: herhangi bir çağrı gerektiğinde zaten izin ister.

Cove'daki betikler size aittir; bu nedenle Cove her betik için tekrar sormaz. iOS, Cove'un tamamı için bir kez karar verir.

### Terminalin tek seferlik onayı

Cove terminalinde yüklediğiniz paketler dahil herhangi bir Linux programı çalışabilir. Bu nedenle bir terminal programı (`cove call` veya onu çalıştıran bir program) takviminiz veya konumunuz gibi bir kişisel veri türünü ilk kez okuduğunda Cove size sorar: "Terminal programlarının takvimi kullanmasına izin verilsin mi?". Yanıtınız o veri türü için saklanır.

- Cove Python ve Cove Node programları (`python3`, `node`, Çalıştır düğmesi) buna ihtiyaç duymaz; yalnızca diğer terminal programları ihtiyaç duyar.
- Yanıtlarınızı `cove call app.terminalAccess.list` ile görün. Tekrar sorulması için `cove call app.terminalAccess.reset` ile unutun.
- Hayır dediyseniz çağrı `permission-denied` hatasıyla başarısız olur. Soru için Cove'un ekranda olması gerekir; aksi halde çağrı `needs-foreground` hatasıyla başarısız olur.

<a id="foreground-and-background"></a>

## Ön plan ve arka plan

Bazı yöntemler ekranda bir şey gösterir: iletişim kutuları, listeler, seçiciler, paylaşım sayfası, kamera, dosya önizlemeleri. Bazıları ise geçerli konum gibi başka nedenlerle Cove'un ekranda olmasını gerektirir. Bunlar yalnızca Cove ekranda açıkken çalışır.

Betikler pencere olmadan da çalışabilir: Cove'u açmayan bir Kestirmeler işleminden, ana ekran araç takımındaki bir düğmeden veya bir araç takımının yenileme betiğinden. Bu durumlarda söz konusu yöntemler `needs-foreground` hatasıyla başarısız olur. Diğer her şey çalışır: bildirimler, takvim (izin verildikten sonra), pano yazma işlemleri, Anahtar Zinciri, dosyalar, görünmeyen web sayfaları, araç takımları.

Çağırmadan önce kontrol edin. `app.capabilities.get` her yöntem için burada ve şimdi kullanılıp kullanılamayacağını ve nedenini döndürür:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Neden `device` (bu cihazda yok), `os` (daha yeni bir iOS gerekiyor), `needs-foreground` (Cove ekranda değil) veya `entry` (bu çalıştırma yöntemi bunu kullanamıyor) olabilir. Terminalden `cove methods` aynı listeyi gösterir.

<a id="files-and-paths"></a>

## Dosyalar ve yollar

SDK'nın sizin için oluşturduğu dosyalar `~/Cove SDK/<kind>` konumuna gider: düzenleyicide hangi klasör açık olursa olsun Linux'un her zaman sahip olduğu terminal ana klasöründeki (`~`) Cove SDK klasörü. Uygulamanın içinde olduğu için Dosyalar uygulaması bunu göstermez: bir dosyayı saklamak için Cove'un klasörüne veya bir projeye taşıyın ya da kullanıcının `data.fileExport.save` ile kaydetmesini sağlayın. Örneğin:

- `Photos`: seçtiğiniz fotoğraflar veya arşivinizdeki en yeniler.
- `Camera`: çektiğiniz fotoğraf ve videolar.
- `Scans`: taranan belge sayfaları.
- `Imports`: sistem dosya seçicisiyle seçtiğiniz dosyalar.
- `Clipboard`: panodaki görseller.
- `Recordings`: kaydettiğiniz sesler.

Web sayfalarının ekran görüntüleri (`web.screenshot`) de burada bir klasör alır. Yöntemler her dosyanın tam yolunu döndürür. Hangi klasör açık olursa olsun aynı yol Cove Python, Cove Node ve terminalde çalışır. Artık ihtiyacınız kalmadığında bu dosyaları taşıyın veya silin.

Bir yönteme dosya yolu verirken:

- Tam yollar en güvenlisidir: Python'da `os.path.abspath("notes.txt")`, Node'da `path.resolve('notes.txt')`.
- Başvuru belgelerinde türü `path` olan parametreler göreli yolu programın geçerli klasörüne göre alır (`cove call` için terminalin geçerli klasörü).
- Diğer dosya parametreleri göreli yolu `Scripts/water.py` gibi Cove'un klasörüne (Belgeler) göre okur. Bir araç takımı düğmesi, bildirim veya `cove://run` bağlantısı tarafından adlandırılan betikler de aynı şekilde çalışır.
- Terminalden dosya, yalnızca Linux içinde (örneğin `/tmp`) değil, Cove'un açtığı bir klasörde (Cove'un kendi klasörü veya açtığınız bir proje gibi) olmalıdır. Yukarıdaki dosyaların bulunduğu ana klasör `~` de çalışır.

## Çalıştırmanın nereden geldiği

Betikleriniz düzenleyici dışından başlatılabilir: bir bağlantı, ana ekran araç takımının düğmesi, dokunulan bir bildirim veya Kestirmeler. Betik nasıl başlatıldığını `cove.context` (Python) veya `context` (Node) içinde bulur. Bu bilgi `COVE_CONTEXT` ortam değişkeninden okunur, bu nedenle diğer dillerdeki programlar da okuyabilir. Bir betiği elle çalıştırdığınızda boştur.

| `source` | Başlatan | Diğer alanlar |
| --- | --- | --- |
| `link` | bir `cove://run?script=...` bağlantısı | `url`, `input` |
| `x-callback-url` | başka bir uygulamadan gelen `cove://x-callback-url/run?script=...` bağlantısı | `url`, `input` |
| `notification` | `run` ile gönderilen bir bildirime dokunulması | `notification`: `{ id, action }` |
| `widget` | bir araç takımının düğmesi veya yenileme betiği | `widget`, `action` (`button` veya `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Bağlantılar:

- `cove://run?script=Scripts/report.py&arg=today` betiği yeni bir terminalde çalıştırır, böylece çıktısını görürsünüz. Daha fazla argüman için `arg` parametresini tekrarlayın; bunlar `sys.argv[1:]` veya `process.argv.slice(2)` olarak gelir.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` betiği pencere olmadan çalıştırır ve `x-success` bağlantısını `result=<output>` ile açar (başarısız olduğunda `errorMessage=` ile `x-error`). x-callback-url destekleyen uygulamalar bunu kullanabilir.
- Bir bağlantı ilk kez bir betiği adlandırdığında Cove çalıştırılıp çalıştırılmayacağını sorar. "Her Zaman İzin Ver" o betiği hatırlar.

Kestirmeler'den Cove'un Kabuk Komutunu Çalıştır, Python Kodunu Çalıştır ve Python Betiğini Çalıştır işlemleri betiğinizi Cove'u açmadan başlatır. Betik kestirmenin girdisini `shortcuts.getInput` ile okur ve işlemin sonucunu `shortcuts.setOutput` ile ayarlar. [Kestirmeler kılavuzuna](guides/shortcuts.md) bakın.

## Neyin çalıştığını kontrol etme

- Terminalde `cove methods` her yöntemi ve şu anda kullanılıp kullanılamayacağını listeler.
- `app.capabilities.get` bir betik içinde SDK sürümü ve sistem sürümüyle birlikte aynı bilgiyi verir.
- Her yöntemin başvuru girişi nerede çalıştığını, hangi izni gerektirdiğini, zaman sınırını ve onu ekleyen Cove sürümünü belirtir.

Cove'un kendisi üzerinde çalışanlar için: SDK'nın Cove kaynak kodunun `sdk/tests` dizininde kendi kendini sınama paketi vardır. Bir simülatörde Python, Node ve terminalde çalıştırabildiği her yöntemi çalıştırır ve yalnızca bir kişinin yapabileceği kontrolleri listeler.
