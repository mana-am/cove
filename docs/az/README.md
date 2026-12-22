# Cove SDK

Bir neçə sətir kodla iPhone və ya iPad-inizə işlər gördürün: hər səhər xatırlatma, düyməli vidcet, şəkildəki mətn. Cove SDK Cove-un tərkibindədir. Heç nə quraşdırmağa ehtiyac yoxdur, oflayn işləyir və Python, Node və terminalda eynidir.

## Nələr yarada bilərsiniz

Bunların hər biri kopyalamağa hazır, tam skriptli qısa reseptdir.

- **[Düyməli vidcet](guides/water-widget.md)**: Cove-u açmadan Əsas Ekrandan su stəkanlarını sayın.
- **[Gününüz bir bildirişdə](guides/morning-agenda.md)**: Hər səhər təqviminizdən bugünkü tədbirlər.
- **[Şəkildən mətn](guides/photo-ocr.md)**: Şəkil seçin və içindəki mətni kopyalayın.
- **[Kopyaladığınızı xülasə edin](guides/summarize-clipboard.md)**: Apple-ın cihazdaxili süni intellekti, pulsuz və məxfi.
- **[Veb səhifəni yadda saxlayın](guides/save-web-page.md)**: İstənilən məqaləni təmiz Markdown kimi saxlayın.
- **[Safari və Paylaşım Vərəqi](guides/safari-and-share.md)**: Safari-də istifadəçi skriptlərini işə salın və səhifələri, mətni və ya şəkilləri Cove-a göndərin.
- **[Qısayollar və ya Siri-dən işə salın](guides/shortcuts.md)**: Giriş ötürün və nəticəni geri alın.
- **[Haradayam və hava necədir](guides/location-weather.md)**: Ünvanınız, hava proqnozu və yaxınlıqdakı kofe.
- **[Hazır nümunələr](examples.md)**: Artıq cihazınızdadır. Birini açın və İşə sal düyməsini basın.

## İlk skriptiniz

Bu, bir dəqiqədən az vaxt aparır. Cove-u açın, `hello.py` (və ya Node üçün `hello.mjs`) adlı yeni fayl yaradın və bunu yapışdırın:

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

Redaktorun yuxarı sağ küncündə ▶ (İşə sal) düyməsini basın. İlk dəfə iOS Cove-un bildiriş göndərə bilib-bilməyəcəyini soruşur: İcazə ver seçiminə toxunun. Bildiriş görünür və cihazınız salamlaşır.

SDK çağırışı elə bundan ibarətdir: `notify` kimi bir ad və başlıq kimi bir neçə dəyər. [Başlanğıc](getting-started.md) bir addım daha irəli gedir — sual və cavabla.

## Nələr edə bilər

- Bildirişlər, Əsas Ekran vidcetləri, Canlı Fəaliyyətlər və Spotlight axtarışı.
- Təqvimləriniz, xatırlatmalarınız və kontaktlarınız, məkanınız, xəritələr, zəngli saatlar və taymerlər, hava və Sağlamlıq.
- Şəkillər və kamera, mətn və QR kodların oxunması, danışma və dinləmə, səs oxutma və yazma.
- Mübadilə buferi, parollar və açarlar üçün Keychain, fayl seçicisi və iCloud Drive.
- Ekranda xəbərdarlıqlar, siyahılar, tarix seçiciləri, fayl önizləmələri və veb səhifələr.
- Qısayollar və Siri, skriptlərinizi işə salan keçidlər, həmçinin Apple-ın cihazdaxili süni intellekti və tərcüməsi.

Hər şey cihazınızda işləyir. Cove-un ortada heç bir serveri yoxdur: öz skriptiniz onları harasa göndərmədikcə təqviminiz, şəkilləriniz və məkanınız heç vaxt iPhone və ya iPad-inizi tərk etmir.

## Görəcəyiniz sözlər

- **Method**: SDK-nın edə biləcəyi bir iş, məsələn, `pim.calendar.getEvents` (təqvim tədbirlərini oxumaq). Son nöqtədən əvvəlki hissə onun qrupudur: şəxsi məlumatlar üçün `pim`, şəkillər və səs üçün `media` və s.
- **Parameter**: metoda verdiyiniz dəyər, məsələn, bildirişin `title` dəyəri.
- **Permission**: Cove təqviminizdən, şəkillərinizdən, məkanınızdan və digər şəxsi məlumatlarınızdan istifadə etməzdən əvvəl iOS sizdən bir dəfə soruşur. Cavabınızı daha sonra Ayarlar › Tətbiqlər › Cove bölməsində dəyişə bilərsiniz.
- **JSON**: məlumatları mətn kimi yazmağın sadə yolu, məsələn, `{"title": "Hi"}`. Terminal parametrlər və nəticələr üçün bundan istifadə edir.
- **Promise və await**: Node-da çağırış Promise qaytarır, bu da "cavab bir az sonra gələcək" deməkdir. Onu gözləmək üçün çağırışın qarşısına `await` yazın.

## Növbəti addımlar

- [Başlanğıc](getting-started.md): Python, Node və terminalda ilk skriptləriniz, addım-addım.
- [Nümunələr](examples.md): hazır skriptlər, hər birinin nə etdiyi və necə açılacağı.
- [Bir şey səhv getdikdə](troubleshooting.md): hər xəta sadə sözlərlə və nə etmək lazım olduğu.
- [AI köməkçiləri ilə istifadə](ai-assistants.md): ChatGPT, Claude, Codex və ya Cursor-un sizin üçün Cove skriptləri yazmasına imkan verin.
- [Konsepsiyalar](concepts.md): çağırışların, icazələrin, arxa planın və faylların necə işlədiyi.
- [Scriptable-dan keçid](from-scriptable.md): hər bir Scriptable API-si və Cove-da onun əvəzinə nədən istifadə ediləcəyi.
- [Pythonista-dan keçid](from-pythonista.md): Pythonista-nın Cove-dakı modulları, nəyin işlədiyi və nəyin işləmədiyi.
- [Apple-ın Python paketi (apple_fm_sdk)](apple-foundation-models.md): Apple-ın cihazdaxili modeli üçün rəsmi paketi, Cove-un tərkibindədir: söhbətlər, axın və alətlər, Mac-dakı ilə eyni kodla.
- [İstinad](reference/index.md): Python, Node və terminal istifadəsi və nümunə ilə hər bir metod.

Bu sənədləri Cove-dan açmaq üçün Kömək menyusundan və ya Əmrlər Palitrasından (Cove-un bütün əmrlərinin axtarıla bilən siyahısı; klaviaturada ⇧⌘P) **Cove SDK: Open Documentation** əmrini işə salın. Onları bu veb saytda sizin dilinizdə açır. Oflayn olduğunuz zamanlar üçün ingilis dilində nüsxə Cove-un tərkibindədir.
