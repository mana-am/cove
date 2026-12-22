# Bir şeyler ters gittiğinde

Gördüğünüz mesajı aşağıda bulun. Her bölüm, hatanın basitçe ne anlama geldiğini ve ne yapmanız gerektiğini açıklar.

## Hatalara hızlı bakış

Bir çağrı çalışmadığında betiğiniz kısa bir kod içeren bir hatayla durur. Python ve Node bir `CoveError` gösterir, terminal ise `cove: <code>: <message>` yazdırır.

| Kod | Ne anlama gelir | Ne yapmalı |
| --- | --- | --- |
| `permission-denied` | Siz (veya betiği kullanan kişi) bir izne hayır dediniz. | Ayarlar › Uygulamalar › Cove bölümünden izni açın. [Daha fazla](#permission-denied) |
| `needs-foreground` | Yöntem ekranda bir şey gösterir ancak Cove açık değildir. | Cove'u açın ve betiği orada çalıştırın. [Daha fazla](#needs-foreground) |
| `capability-unavailable` | Bu cihaz veya iOS sürümü bunu yapamaz. | `cove methods` ile kontrol edin. [Daha fazla](#capability-unavailable) |
| `timeout` | Çok uzun sürdü, bu yüzden Cove işlemi durdurdu. | Tekrar deneyin veya daha fazla süre tanıyın. [Daha fazla](#timeout) |
| `invalid-input` | Verdiğiniz bir değer eksik, yanlış yazılmış veya yanlış türde. | Başvuru kılavuzundaki yöntem sayfasıyla karşılaştırın. [Daha fazla](#invalid-input) |
| `busy` | Şu anda başka bir şey bunu kullanıyor. | Biraz bekleyin ve tekrar deneyin. |
| `cancelled` | Program çağrıyı durdurdu: Ctrl+C veya önce program sonlandı. | Node'da her çağrı için `await` kullanın. |
| `unknown-method` | Bu Cove sürümünde o yöntem yok. | Yazımı kontrol edin veya Cove'u güncelleyin. |
| `native-error` | iOS bir sorun bildirdi. | Mesajı okuyun: iOS'un ne dediğini gösterir. |
| `needs-app` | Betik Cove dışında çalışıyor. | Cove içinde çalıştırın. [Daha fazla](#needs-app) |

Bir iletişim kutusunda veya seçicide Vazgeç'e dokunmak hata değildir. Çağrı Python'da `None`, Node'da `null` döndürür; bu nedenle bunu kontrol edin.

<a id="permission-denied"></a>

## `permission-denied`: hayır dediniz

iOS; Cove'un takvimleriniz, anımsatıcılarınız, kişileriniz, fotoğraflarınız, konumunuz, kameranız, mikrofonunuz gibi özel verileri kullanabilmesinden önce bir kez sorar. İzin Verme'ye dokunduysanız sonraki her çağrı `permission-denied` ile başarısız olur ve iOS bir daha sormaz.

Bunu düzeltmek için Ayarlar uygulamasını açın, **Uygulamalar › Cove** bölümüne gidin ve izni açın. Ardından betiği yeniden çalıştırın.

> İzin yalnızca Cove ekranda açıkken istenir. Yeni bir betiği bir araç takımından veya kestirmeden başlatmadan önce Cove içinde bir kez çalıştırıp soruları yanıtlayın.

<a id="terminal-approval"></a>

## Terminal "Terminal programlarının … kullanmasına izin verilsin mi?" diye soruyor

Yüklediğiniz programlar da dahil olmak üzere herhangi bir Linux programı Cove'un terminalinde çalışabilir. Bu nedenle bir terminal programı `cove call` ile takviminiz gibi bir tür özel veriyi ilk kez okuduğunda Cove size bir kez sorar. Yanıtınız o veri türü için saklanır.

- Cove içindeki Python ve Node betikleri (`python3`, `node`, Çalıştır düğmesi) sormaz. Yalnızca diğer terminal programları sorar.
- Yanıtlarınızı görün: `cove call app.terminalAccess.list`.
- Fikrinizi değiştirin: `cove call app.terminalAccess.reset` tüm yanıtları unutur, böylece bir sonraki sefer yeniden sorulur. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` ise yalnızca birini unutur.

Hayır dediyseniz çağrı `permission-denied` ile başarısız olur.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ekranda değil

Bazı yöntemler ekranda bir şey gösterir: uyarılar, listeler, seçiciler, kamera, paylaşım sayfası. Bazıları ise mevcut konumunuz veya panoyu okuma gibi başka nedenlerle Cove'un ekranda olmasına ihtiyaç duyar. Bunlar yalnızca Cove açıkken çalışır.

Bir araç takımı düğmesinden, bir araç takımının yenileme betiğinden veya Cove'u açmayan bir Kestirmeler işleminden başlatılan betikler pencere olmadan çalışır. Bu durumda söz konusu yöntemler `needs-foreground` ile başarısız olur.

- Bunun yerine betiği Cove içinde ▶ ile veya terminalde çalıştırın.
- Kestirmeler'de **Cove'da Komut Çalıştır** işlemini kullanın: önce Cove'u açar.
- Ya da önce kontrol edip bildirim göndermek gibi daha sessiz bir şey yapın. `app.capabilities.get` şu anda nelerin çalıştığını söyler. Bkz. [Ön plan ve arka plan](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: bu cihaz bunu yapamaz

Yöntem mevcuttur ancak bu cihaz veya bu iOS sürümü bunu yapamaz. Yaygın nedenler:

- Cihazda donanım yoktur: iPad, NFC etiketlerini okuyamaz veya dokunsal desenler oynatamaz; simülatörde ise kamera yoktur.
- iOS çok eskidir: cihaz içi yapay zeka (`ai.local`), çeviri (`ai.translate`) ve alarmlar (`pim.alarm`) için iOS 26 veya daha yenisi gerekir.
- Bir ayar kapalıdır: cihaz içi yapay zeka için Ayarlar'da Apple Intelligence'ın açık olması gerekir.
- İnternet yoktur: hava durumu ve haritalar için internet gerekir.

Her yöntemi ve şu anda bu cihazda çalışıp çalışmadığını görmek için terminalde `cove methods` yazın. Bir betikte `app.capabilities.get` aynı listeyi nedenleriyle birlikte verir. [Örnekler](examples.md) eksik bir özelliği kısa bir mesajla atlar; onların bunu nasıl yaptığını kopyalayabilirsiniz.

<a id="timeout"></a>

## `timeout`: çok uzun sürdü

Bir betiğin sonsuza kadar beklememesi için her yöntemin bir zaman sınırı vardır. Uyarılar ve seçiciler sizi on dakikaya kadar bekler; diğer çağrıların çoğu ise 30 saniye bekler. Başvuru kılavuzundaki her yöntem sayfası kendi sınırını belirtir.

- Tekrar deneyin: yavaş bir ağ veya meşgul bir cihaz genellikle bunun nedenidir.
- Web sayfaları (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` ve iCloud indirmeleri bir `timeout` parametresi alır: onlara daha fazla saniye verin.

<a id="invalid-input"></a>

## `invalid-input`: bir değer yanlış

Bir parametre eksik, yanlış yazılmış veya yanlış türdedir (sayı olması gereken yerde metin gibi). Önce şunları kontrol edin:

- Adlar: Python alt çizgi (`start_date`), Node tek bir nesne içinde camelCase (`{ startDate }`) kullanır; terminal ise JSON içinde Node ile aynı adları kullanır.
- Tarihler `2026-12-15` veya `2026-12-15T09:30` gibi metinlerdir.
- Terminalde JSON'u tek tırnak içine alın: `cove call ui.toast '{"text":"Hi"}'`.

Hata mesajı parametrenin adını verir. [Başvuru kılavuzundaki](reference/index.md) her yöntem sayfası kendi parametrelerini listeler.

## Bildirimler görünmüyor

- Cove için bildirimler kapalı olabilir. Ayarlar › Uygulamalar › Cove › Bildirimler bölümünü kontrol edin veya `cove call extension.notification.getStatus` komutunu çalıştırın.
- Rahatsız Etme veya Uyku gibi bir Odak modu bildirimleri gizliyor olabilir.
- `delay` veya `date` içeren bir bildirim daha sonra gelir. `extension.notification.getPending` hâlâ bekleyenleri listeler.
- Aynı `id` ile tekrar göndermek, yenisini eklemek yerine öncekinin yerini alır.

<a id="files"></a>

## Dosyalarım nerede?

SDK'nın sizin için oluşturduğu dosyalar (seçtiğiniz fotoğraflar, taramalar, kayıtlar ve web sayfası ekran görüntüleri gibi), terminalin ana klasöründeki `Cove SDK` adlı bir klasöre gider: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` vb. Yöntemler her dosyanın tam yolunu döndürür ve bu yol Python, Node ve terminalde çalışır.

Dosyalar uygulaması bu klasörü göstermez. Bir dosyayı saklamak için onu Cove'un klasörüne veya bir projeye taşıyın ya da kullanıcının `data.fileExport.save` ile kaydetmesini sağlayın. Artık ihtiyacınız olmayan dosyaları silin.

Bir yönteme dosya yolu verirken en güvenlisi tam yol kullanmaktır. Göreli yollar [Dosyalar ve yollar](concepts.md#files-and-paths) bölümünde açıklanmıştır.

<a id="needs-app"></a>

## `needs-app` veya "No module named cove"

`cove` modülü yalnızca iPhone ve iPad'deki Cove içinde çalışır.

- Bilgisayarda çalışamaz: konuşabileceği bir cihaz yoktur. Betiği bilgisayarda yazın, ardından Cove'da çalıştırın.
- `pip install cove` veya `npm install cove` çalıştırmayın. Bunlar aynı ada sahip başka kişilerin paketleridir. Cove'un kendi modülü zaten oradadır.
- Cove'un terminalinde Linux `node-linux` bu modüle sahip değildir (`python3-linux` sahiptir). Cove'un `python3` veya `node` komutunu ya da diğer herhangi bir Linux programından `cove call` komutunu kullanın.

## Hâlâ takıldınız mı?

- `cove methods` ve `cove call app.capabilities.get` komutlarını çalıştırıp yöntem hakkında ne söylediklerine bakın.
- İlgili [örneği](examples.md) deneyin. Çalışırsa kendi betiğinizle karşılaştırın.
- Bize sorun: [Destek](https://coveide.app/support/).
