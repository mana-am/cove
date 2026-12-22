# Konseptlər

Bu səhifədə Cove SDK-nın necə işlədiyi izah olunur: çağırışın yolu, nəyin səhv gedə biləcəyi, hansı icazələrin tələb olunduğu, arxa planda nələrin işlədiyi və faylların harada saxlanıldığı. Bunu bir dəfə oxuyun; bələdçilər və arayış materialları bunun üzərində qurulub.

## Çağırış necə işləyir

Hər bir metodun `pim.calendar.getEvents` kimi bir tam adı var. Cove bu metodların vahid cədvəlini saxlayır. Python, Node və terminal hamısı eyni cədvələ müraciət edir, buna görə də eyni metod hər yerdə eyni cür davranır.

- **Python** (Cove Python: Cove terminalında `python3`, Çalışdır düyməsi, bloknotlar, Qısayollar əməliyyatları): `import cove`. Çağırış bitənə qədər gözləyir və nəticəni qaytarır. Adlarda alt xətdən istifadə olunur (`cove.pim.calendar.get_events`) və hər bir parametr adlandırılır (`start_date="2026-12-15"`). Çağırış gözləyərkən digər Python axınları işləməyə davam edir.
- **Node** (Cove Node: Cove terminalında `node` və Çalışdır düyməsi): `import { pim } from 'cove'` və ya `const { pim } = require('cove')`. Çağırış Promise qaytarır. Adlarda camelCase istifadə olunur və parametrlər tək bir obyekt şəklində ötürülür (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` nəticəni `jq` üçün hazır JSON formatında çap edir; nəticə null olduqda (ləğv edildikdə, heç nə tapılmadıqda) heç nə çap etmir, buna görə `[ -z "$answer" ]` bunu yoxlamağa imkan verir. İstənilən dildən və istənilən Linux proqramından işləyir. Çağırış uğurlu olduqda 0, uğursuz olduqda 1, metod adı və ya parametrlər səhv olduqda 2, Ctrl+C-dən sonra isə 130 kodu ilə çıxır. İki qısa əmr: `cove notify "Title" "Text"` və `cove methods`.

Parametrlər və nəticələr məlumatı mətn kimi yazmağın sadə yolu olan JSON formatındadır: mətn, rəqəmlər, true və false, siyahılar və obyektlər. Tarixlər `2026-12-15` və ya `2026-12-15T09:30` (saat qurşağı olmadan yerli vaxt) kimi ISO 8601 mətnidir.

Ən çox istifadə olunan metodların Python və Node-da qısa adları var: `cove.notify`, `cove.speak`, `cove.copy` və `cove.paste`.

`cove` modulu Cove ilə birlikdə gəlir və həmişə tətbiqə uyğun olur. `cove` adlı paketi `pip install` və ya `npm install` ilə quraşdırmayın; onsuz da əvvəlcə Cove-un öz modulu tapılır. Əgər sizin Cove versiyanız modulda ehtiyacınız olan metoddan daha yenidirsə, onu adla çağırın: Python-da `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`, Node-da `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`.

Modul yalnız iPhone və iPad-də Cove daxilində işləyir (`python3`, `python3-linux` və Cove `node`). Kompüterdə və ya Linux `node-linux` mühitində `needs-app` xətası verir. Digər Linux proqramları `cove call` istifadə edə bilər.

<a id="errors"></a>

## Xətalar

İşləməyən çağırış Python-da `cove.CoveError`, Node-da isə `CoveError` xətası yaradır. Terminalda `cove call` əmri `cove: <code>: <message>` çap edir. Xətanın `code`, mesaj və `retryable` (sonra yenidən cəhd etməyin işləyib-işləməyəcəyini göstərən) sahələri var.

| Kod | Nə baş verdi | Yenidən cəhd edilə bilər |
| --- | --- | --- |
| `permission-denied` | İstifadəçi buna icazə vermədi (sistem icazəsi və ya terminal girişi). | xeyr |
| `needs-foreground` | Cove-un ekranda açıq olması lazımdır, lakin açıq deyil (vidjet düyməsi, arxa planda işləyən Qısayollar). | bəli |
| `capability-unavailable` | Bu cihaz və ya sistem bunu edə bilmir: kamera yoxdur, köhnə iOS, Apple Intelligence sönülüdür, şəbəkə yoxdur. | xeyr |
| `invalid-input` | Parametr çatışmır, tipi səhvdir və ya qəbul edilməyən dəyərə malikdir. | xeyr |
| `busy` | Hazırda başqa bir şey ondan istifadə edir. | bəli |
| `timeout` | Metodun icazə verdiyindən daha uzun çəkdi. Cove onu dayandırdı. | bəli |
| `cancelled` | Proqram onu dayandırdı: Ctrl+C və ya proqram əvvəl bitdi. | xeyr |
| `unknown-method` | Bu Cove versiyasında belə metod yoxdur. Cove-u yeniləyin və ya adı yoxlayın. | xeyr |
| `native-error` | iOS xəta bildirdi. Mesajda nə olduğu göstərilir. | xeyr |
| `needs-app` | Modul Cove-dan kənarda işləyir. | xeyr |

Hər biri ilə bağlı nə etməli olduğunuz sadə dildə: [Nəsə səhv getdikdə](troubleshooting.md).

İstifadəçinin ləğv etməsi xəta deyil. Kimsə dialoqda Ləğv et düyməsinə toxunduqda, seçicini və ya paylaşım vərəqini bağladıqda çağırış Python-da `None`, Node-da isə `null` qaytarır. Həmişə bunu yoxlayın.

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

## Ctrl+C ilə ləğv etmə

Çağırış gözləyərkən terminalda Ctrl+C basın və çağırış da ləğv olunacaq: açıq dialoq bağlanır, nitq dayanır, veb səhifənin yüklənməsi dayanır. Python-da adi `KeyboardInterrupt` alırsınız. `cove call` 130 kodu ilə çıxır. Node proqramı bitdikdə onun tamamlanmamış çağırışları ləğv edilir.

Hər bir metodun vaxt limiti də var. Vaxt bitdikdə Cove çağırışı ləğv edir və o, `timeout` xətası ilə uğursuz olur. Dialoqlar və seçicilər on dəqiqəyə qədər, əksər digər çağırışlar isə 30 saniyə gözləyir. Arayışda hər metodun limiti göstərilir.

## İcazələr

Şəxsi məlumatları oxuyan və ya avadanlıqdan istifadə edən metodlar ilk dəfə sistem icazəsi tələb edir: Təqvimlər, Xatırlatmalar, Kontaktlar, Məkan, Fotolar, Kamera, Mikrofon, Nitqin tanınması, Bildirişlər, Hərəkət və Fitnes, Bluetooth, Sağlamlıq və Zəngli saatlar. Arayışda hər metodun hansı icazəyə ehtiyacı olduğu göstərilir.

- İlk çağırış sistem sorğusunu göstərir. Bu ilk çağırışı Cove ekranda açıq ikən edin, məsələn, skripti redaktordan bir dəfə çalışdırın.
- İstifadəçi imtina edərsə, çağırışlar `permission-denied` xətası ilə uğursuz olur. İstifadəçi bunu Ayarlar › Tətbiqlər › Cove bölməsindən dəyişə bilər.
- Bəzi sahələrdə `pim.calendar.requestAccess` kimi yalnız icazə istəyən metod var. Buna ehtiyacınız yoxdur: lazım olduqda istənilən çağırış icazə istəyir.

Cove-dakı skriptlər sizindir, buna görə də Cove hər skript üçün yenidən soruşmur. iOS bütün Cove üçün bir dəfə qərar verir.

### Terminalın birdəfəlik təsdiqi

Cove terminalında istənilən Linux proqramı, o cümlədən quraşdırdığınız paketlər işləyə bilər. Buna görə də terminal proqramı (`cove call` və ya onu işə salan proqram) ilk dəfə təqviminiz və ya məkanınız kimi bir növ şəxsi məlumatı oxuduqda Cove sizdən soruşur: "Allow terminal programs to use calendar?". Cavabınız həmin məlumat növü üçün yadda saxlanılır.

- Cove Python və Cove Node proqramlarına (`python3`, `node`, Çalışdır düyməsi) bu lazım deyil; yalnız digər terminal proqramlarına lazımdır.
- Cavablarınızı `cove call app.terminalAccess.list` ilə görün. Yenidən soruşulması üçün onları `cove call app.terminalAccess.reset` ilə sıfırlayın.
- Əgər yox demisinizsə, çağırış `permission-denied` xətası ilə uğursuz olur. Sualın göstərilməsi üçün Cove ekranda olmalıdır; əks halda çağırış `needs-foreground` xətası ilə uğursuz olur.

<a id="foreground-and-background"></a>

## Ön plan və arxa plan

Bəzi metodlar ekranda nəsə göstərir: dialoqlar, siyahılar, seçicilər, paylaşım vərəqi, kamera, fayl önizləmələri. Bəziləri isə cari məkan kimi başqa səbəblərə görə Cove-un ekranda olmasını tələb edir. Onlar yalnız Cove ekranda açıq olduqda işləyir.

Skriptlər pəncərəsiz də işləyə bilər: Cove-u açmayan Qısayollar əməliyyatından, əsas ekran vidjetindəki düymədən, vidjetin yeniləmə skriptindən. Orada həmin metodlar `needs-foreground` xətası ilə uğursuz olur. Qalan hər şey işləyir: bildirişlər, təqvim (icazə verildikdən sonra), mübadilə buferinə yazma, Açarlıq, fayllar, görünməyən veb səhifələr, vidjetlər.

Çağırmazdan əvvəl yoxlayın. `app.capabilities.get` hər metod üçün onun burada və indi istifadə edilə bilib-bilməyəcəyini və əgər bilmirsə, səbəbini qaytarır:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Səbəb `device` (bu cihazda yoxdur), `os` (daha yeni iOS tələb edir), `needs-foreground` (Cove ekranda deyil) və ya `entry` (bu işəsalma üsulu ondan istifadə edə bilməz) olur. Terminaldan `cove methods` eyni siyahını göstərir.

<a id="files-and-paths"></a>

## Fayllar və yollar

SDK-nın sizin üçün yaratdığı fayllar `~/Cove SDK/<kind>` qovluğuna gedir: redaktorun hansı qovluğu açmasından asılı olmayaraq, Linux-da həmişə mövcud olan terminalın ev qovluğundakı (`~`) Cove SDK qovluğu. Bu, tətbiqin daxilindədir, buna görə də Fayllar tətbiqi onu göstərmir: faylı saxlamaq üçün onu Cove-un qovluğuna və ya bir layihəyə köçürün, ya da istifadəçiyə `data.fileExport.save` ilə yadda saxlamağa imkan verin. Məsələn:

- `Photos`: seçdiyiniz fotolar və ya kitabxananızdakı ən yenilər.
- `Camera`: çəkdiyiniz fotolar və videolar.
- `Scans`: skan edilmiş sənəd səhifələri.
- `Imports`: sistem fayl seçicisi ilə seçdiyiniz fayllar.
- `Clipboard`: mübadilə buferindən şəkillər.
- `Recordings`: yazdığınız səs.

Veb səhifələrin ekran görüntüləri (`web.screenshot`) də orada bir qovluq alır. Metodlar hər faylın tam yolunu qaytarır. Hansı qovluğu açmağınızdan asılı olmayaraq, eyni yol Cove Python, Cove Node və terminalda işləyir. Artıq ehtiyacınız olmadıqda bu faylları köçürün və ya silin.

Metoda fayl yolu verdikdə:

- Tam yollar ən etibarlıdır: Python-da `os.path.abspath("notes.txt")`, Node-da `path.resolve('notes.txt')`.
- Arayışda tipi `path` olan parametrlər nisbi yolu proqramın cari qovluğuna (`cove call` üçün terminalın cari qovluğuna) nisbətən qəbul edir.
- Digər fayl parametrləri nisbi yolu Cove-un qovluğuna (Documents) nisbətən oxuyur, məsələn `Scripts/water.py`. Vidjet düyməsi, bildiriş və ya `cove://run` linki ilə çağırılan skriptlər də eyni cür işləyir.
- Terminaldan fayl yalnız Linux daxilində (məsələn `/tmp`) deyil, Cove-un açdığı qovluqda (məsələn Cove-un öz qovluğu və ya açdığınız layihə) olmalıdır. Yuxarıdakı faylların yerləşdiyi ev qovluğu `~` da işləyir.

## İşəsalmanın haradan gəldiyi

Skriptləriniz redaktordan kənardan da başlaya bilər: linkdən, əsas ekran vidjetinin düyməsindən, toxunulan bildirişdən və ya Qısayollardan. Skript necə başladığını `cove.context` (Python) və ya `context` (Node) vasitəsilə öyrənir. Bu, `COVE_CONTEXT` mühit dəyişənindən oxunur, buna görə digər dillərdəki proqramlar da onu oxuya bilər. Skripti əl ilə çalışdırdıqda bu sahə boş olur.

| `source` | Başladan | Digər sahələr |
| --- | --- | --- |
| `link` | `cove://run?script=...` linki | `url`, `input` |
| `x-callback-url` | başqa tətbiqdən `cove://x-callback-url/run?script=...` linki | `url`, `input` |
| `notification` | `run` ilə göndərilən bildirişə toxunma | `notification`: `{ id, action }` |
| `widget` | vidjetin düyməsi və ya yeniləmə skripti | `widget`, `action` (`button` və ya `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Linklər:

- `cove://run?script=Scripts/report.py&arg=today` skripti yeni terminalda çalışdırır, beləliklə çıxışını görürsünüz. Daha çox arqument üçün `arg` parametrini təkrarlayın; onlar `sys.argv[1:]` və ya `process.argv.slice(2)` kimi gəlir.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` onu pəncərəsiz çalışdırır və `result=<output>` ilə `x-success` açır (uğursuz olduqda `errorMessage=` ilə `x-error`). x-callback-url dəstəkləyən tətbiqlər bundan istifadə edə bilər.
- Link ilk dəfə bir skripti göstərdikdə, Cove onu çalışdırıb-çalışdırmamağı soruşur. "Always Allow" həmin skripti yadda saxlayır.

Qısayollardan Cove-un Run Shell Command, Run Python Code və Run Python Script əməliyyatları Cove-u açmadan skriptinizi başladır. Skript qısayolun girişini `shortcuts.getInput` ilə oxuyur və əməliyyatın nəticəsini `shortcuts.setOutput` ilə təyin edir. [Qısayollar bələdçisinə](guides/shortcuts.md) baxın.

## Nələrin işlədiyini yoxlamaq

- Terminalda `cove methods` bütün metodları və onların hazırda istifadə edilə bilib-bilməyəcəyini sadalayır.
- Skriptdə `app.capabilities.get` SDK versiyası və sistem versiyası ilə birlikdə eyni məlumatı verir.
- Hər metodun arayış qeydində harada işlədiyi, hansı icazəyə ehtiyacı olduğu, vaxt limiti və onu əlavə edən Cove versiyası göstərilir.

Cove-un özü üzərində işləyənlər üçün: SDK-nın Cove mənbə kodunun `sdk/tests` qovluğunda özünü-testi var. O, simulyatorda Python, Node və terminalda işləyə bilən bütün metodları çalışdırır və yalnız insanın edə biləcəyi yoxlamaları sadalayır.
