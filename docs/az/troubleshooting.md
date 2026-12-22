# Nəsə düz getməyəndə

Aşağıda gördüyünüz mesajı tapın. Hər bölmədə onun sadə dildə nə demək olduğu və bununla bağlı nə etməli olduğunuz izah edilir.

## Xətalar qısa baxışda

Çağırış işləmədikdə skriptiniz qısa kodu olan bir xəta ilə dayanır. Python və Node `CoveError` göstərir, terminal isə `cove: <code>: <message>` çap edir.

| Kod | Nə deməkdir | Nə etməli |
| --- | --- | --- |
| `permission-denied` | Siz (və ya skripti işlədən şəxs) icazəyə yox dediniz. | Parametrlər › Tətbiqlər › Cove bölməsindən yandırın. [Ətraflı](#permission-denied) |
| `needs-foreground` | Metod ekranda nəsə göstərir, amma Cove açıq deyil. | Cove-u açın və orada işlədin. [Ətraflı](#needs-foreground) |
| `capability-unavailable` | Bu cihaz və ya iOS versiyası bunu edə bilmir. | `cove methods` ilə yoxlayın. [Ətraflı](#capability-unavailable) |
| `timeout` | Çox uzun çəkdi, ona görə də Cove onu dayandırdı. | Yenidən cəhd edin və ya daha çox vaxt verin. [Ətraflı](#timeout) |
| `invalid-input` | Verdiyiniz dəyər əskikdir, səhv yazılıb və ya yanlış növdədir. | Arayışdakı metodun səhifəsi ilə müqayisə edin. [Ətraflı](#invalid-input) |
| `busy` | Hazırda başqa bir şey ondan istifadə edir. | Bir az gözləyin və yenidən cəhd edin. |
| `cancelled` | Proqram çağırışı dayandırdı: Ctrl+C, yaxud əvvəl özü bitdi. | Node-da hər çağırışı `await` edin. |
| `unknown-method` | Bu Cove-da həmin metod yoxdur. | Yazılışı yoxlayın və ya Cove-u yeniləyin. |
| `native-error` | iOS problem bildirdi. | Mesajı oxuyun: orada iOS-in nə dediyi yazılıb. |
| `needs-app` | Skript Cove-dan kənarda işləyir. | Onu Cove-da işlədin. [Ətraflı](#needs-app) |

Dialoqda və ya seçicidə Ləğv et düyməsinə toxunmaq xəta deyil. Çağırış Python-da `None`, Node-da isə `null` qaytarır, buna görə də bunu yoxlayın.

<a id="permission-denied"></a>

## `permission-denied`: yox dediniz

Cove şəxsi məlumatlarınızdan — təqvimlər, xatırlatmalar, kontaktlar, fotolar, məkan, kamera, mikrofon və s. — istifadə etməzdən əvvəl iOS bir dəfə soruşur. Əgər İcazə vermə düyməsinə toxunmusunuzsa, sonrakı hər çağırış `permission-denied` ilə uğursuz olur və iOS bir daha soruşmur.

Bunu düzəltmək üçün Parametrlər tətbiqini açın, **Tətbiqlər › Cove** bölməsinə keçin və icazəni yandırın. Sonra skripti yenidən işlədin.

> İcazə yalnız Cove ekranda açıq olduqda soruşulur. Yeni skripti vidcetdən və ya qısa yoldan başlatmazdan əvvəl bir dəfə Cove-da işlədin və suallara cavab verin.

<a id="terminal-approval"></a>

## Terminal "Terminal proqramlarının … istifadə etməsinə icazə verilsin?" deyə soruşur

Quraşdırdığınız proqramlar da daxil olmaqla, istənilən Linux proqramı Cove-un terminalında işləyə bilər. Buna görə də terminal proqramı `cove call` ilə ilk dəfə bir növ şəxsi məlumatı, məsələn, təqviminizi oxuyanda Cove sizdən bir dəfə soruşur. Cavabınız həmin məlumat növü üçün yadda saxlanılır.

- Cove-dakı Python və Node skriptləri (`python3`, `node`, İşlət düyməsi) soruşmur. Yalnız digər terminal proqramları soruşur.
- Cavablarınıza baxın: `cove call app.terminalAccess.list`.
- Fikrinizi dəyişin: `cove call app.terminalAccess.reset` bütün cavabları unudur, beləliklə növbəti dəfə yenidən soruşulur. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` yalnız birini unudur.

Əgər yox demisinizsə, çağırış `permission-denied` ilə uğursuz olur.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove ekranda deyil

Bəzi metodlar nəsə göstərir: xəbərdarlıqlar, siyahılar, seçicilər, kamera, paylaşma vərəqi. Bəziləri isə cari məkanınız və ya mübadilə buferini oxumaq kimi başqa səbəblərə görə Cove-un ekranda olmasını tələb edir. Onlar yalnız Cove açıq olduqda işləyir.

Vidcet düyməsindən, vidcetin yeniləmə skriptindən və ya Cove-u açmayan Qısa Yollar (Shortcuts) əməliyyatından başladılan skriptlər pəncərəsiz işləyir. Orada bu metodlar `needs-foreground` ilə uğursuz olur.

- Bunun əvəzinə skripti Cove-da ▶ ilə və ya terminalda işlədin.
- Qısa Yollarda (Shortcuts) **Cove-da Əmr İşlət** (Run Command in Cove) istifadə edin: bu, əvvəlcə Cove-u açır.
- Yaxud əvvəlcə yoxlayın və bildiriş kimi daha sakit bir şey edin. `app.capabilities.get` sizə hazırda nəyin işlədiyini deyir. Baxın: [Ön plan və arxa plan](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: bu cihaz bunu edə bilmir

Metod mövcuddur, lakin bu cihaz və ya bu iOS versiyası bunu edə bilmir. Ümumi səbəblər:

- Cihazda aparat təminatı yoxdur: iPad NFC teqlərini oxuya və ya haptik nümunələri səsləndirə bilmir, simulyatorun isə kamerası yoxdur.
- iOS çox köhnədir: cihazdaxili AI (`ai.local`), tərcümə (`ai.translate`) və zəngli saatlar (`pim.alarm`) üçün iOS 26 və ya daha yeni versiya lazımdır.
- Parametr sönülüdür: cihazdaxili AI üçün Parametrlərdə Apple Intelligence yandırılmalıdır.
- İnternet yoxdur: hava və xəritələr üçün internet lazımdır.

Hazırda bu cihazda bütün metodları və onların işləyib-işləmədiyini görmək üçün terminalda `cove methods` yazın. Skriptdə `app.capabilities.get` eyni siyahını səbəbi ilə birlikdə verir. [Nümunələr](examples.md) əskik funksiyanı qısa mesajla ötürür, beləliklə onların bunu necə etdiyini köçürə bilərsiniz.

<a id="timeout"></a>

## `timeout`: çox uzun çəkdi

Hər metodun vaxt limiti var, beləliklə skript heç vaxt sonsuza qədər gözləmir. Xəbərdarlıqlar və seçicilər sizi on dəqiqəyə qədər gözləyir; digər çağırışların əksəriyyəti isə 30 saniyə. Arayışdakı hər metodun səhifəsində onun limiti göstərilir.

- Yenidən cəhd edin: yavaş şəbəkə və ya məşğul cihaz çox vaxt səbəb olur.
- Veb səhifələr (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` və iCloud endirmələri `timeout` parametri qəbul edir: onlara daha çox saniyə verin.

<a id="invalid-input"></a>

## `invalid-input`: dəyər yanlışdır

Parametr əskikdir, səhv yazılıb və ya yanlış növdədir (rəqəm olmalı yerdə mətn). Əvvəlcə bunları yoxlayın:

- Adlar: Python alt xəttlərdən (`start_date`), Node bir obyektdə camelCase (`{ startDate }`) istifadə edir, terminal isə JSON-da Node ilə eyni adlardan istifadə edir.
- Tarixlər `2026-12-15` və ya `2026-12-15T09:30` kimi mətn şəklindədir.
- Terminalda JSON-u tək dırnaq işarəsi içinə qoyun: `cove call ui.toast '{"text":"Hi"}'`.

Xəta mesajı parametrin adını göstərir. [Arayışdakı](reference/index.md) hər metodun səhifəsində onun parametrləri sadalanır.

## Bildirişlər göstərilmir

- Cove üçün bildirişlər sönülü ola bilər. Parametrlər › Tətbiqlər › Cove › Bildirişlər bölməsini yoxlayın və ya `cove call extension.notification.getStatus` işlədin.
- Narahat Etmə və ya Yuxu kimi bir Fokus rejimi onları gizlədə bilər.
- `delay` və ya `date` olan bildiriş daha sonra gəlir. `extension.notification.getPending` hələ gözləyənləri siyahıya alır.
- Eyni `id` ilə yenidən göndərmək başqa birini əlavə etmək əvəzinə əvvəlkini əvəz edir.

<a id="files"></a>

## Fayllarım haradadır?

SDK-nın sizin üçün yaratdığı fayllar — məsələn, seçdiyiniz fotolar, skanlar, səsyazmalar və veb səhifələrin ekran görüntüləri — terminalın ev qovluğundakı `Cove SDK` adlı qovluğa gedir: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` və s. Metodlar hər faylın tam yolunu qaytarır və həmin yol Python, Node və terminalda işləyir.

Fayllar tətbiqi bu qovluğu göstərmir. Faylı saxlamaq üçün onu Cove-un qovluğuna və ya bir layihəyə köçürün, yaxud şəxsin onu `data.fileExport.save` ilə yadda saxlamasına icazə verin. Artıq ehtiyacınız olmayan faylları silin.

Metoda fayl yolu verərkən tam yol ən təhlükəsizdir. Nisbi yollar [Fayllar və yollar](concepts.md#files-and-paths) bölməsində izah olunur.

<a id="needs-app"></a>

## `needs-app` və ya "No module named cove"

`cove` modulu yalnız iPhone və iPad-də Cove daxilində işləyir.

- Kompüterdə işləyə bilməz: danışılacaq cihaz yoxdur. Skripti kompüterdə yazın, sonra Cove-da işlədin.
- `pip install cove` və ya `npm install cove` etməyin. Bunlar eyni adlı başqa insanların paketləridir. Cove-un öz modulu artıq oradadır.
- Cove-un terminalında Linux-un `node-linux` proqramında bu yoxdur (`python3-linux` proqramında var). Cove-un `python3` və ya `node` proqramını, yaxud istənilən başqa Linux proqramından `cove call` istifadə edin.

## Hələ də ilişib qalmısınız?

- `cove methods` və `cove call app.capabilities.get` işlədin və metod haqqında nə dediklərinə baxın.
- Uyğun [nümunəni](examples.md) sınayın. İşləyirsə, onu öz skriptinizlə müqayisə edin.
- Bizdən soruşun: [Dəstək](https://coveide.app/support/).
