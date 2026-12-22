# Shortcuts və keçidlərdən skriptləri işə salın

Shortcuts-da Cove əməliyyatları Python, Node və shell skriptlərini Cove-u açmadan işə salır. `shortcuts.getInput` və `shortcuts.setOutput` mətn qəbul edib qaytarır, `shortcuts.run` skriptdən qısayol çağırır, `cove://run` keçidləri isə istənilən yerdən skripti başladır.

## Shortcuts-da Cove əməliyyatları

| Əməliyyat | Nə edir |
| --- | --- |
| **Python kodunu işə sal** | Cove Python-da yazdığınız kodu Cove-u açmadan işə salır. Arqumentlər `sys.argv[1:]` vasitəsilə ötürülür. Kodun çap etdiyini qaytarır. |
| **Python skriptini işə sal** | Cove qovluğundakı `Scripts/report.py` kimi `.py` faylını Cove-u açmadan işə salır. Arqumentlər `sys.argv[1:]` vasitəsilə ötürülür. |
| **Shell əmrini işə sal** | Əmri Cove-un Linux mühitində, Cove qovluğunda, tətbiqi açmadan işə salır. Giriş standart girişə ötürülür. Node (`node Scripts/tool.mjs`), Bash və digər dillər üçün istifadə edin. |
| **Əmri Cove-da işə sal** | Cove-u açır və əmri yeni terminalda işə salır. Nəticəni həmin terminalda görürsünüz. |

Hamısı şəxsi avtomatlaşdırmalarda və Siri ilə işləyir. İlk üçündə «Xəta olarsa dayandır» seçimini aktiv edə bilərsiniz. Skript xəta ilə bitdikdə qısayol dayanır.

## Giriş və çıxış

`shortcuts.getInput()` qısayolun bu dəfə ötürdüyü mətni, yəni **Shell əmrini işə sal** əməliyyatının girişini qaytarır. Skript Shortcuts-dan başladılmayıbsa, `None` (Node-da `null`) qaytarır. Python əməliyyatlarında mətni arqument kimi ötürüb `sys.argv` vasitəsilə oxuyun.

`shortcuts.setOutput` əməliyyatın skriptin çap etdiyi bütün mətnin əvəzinə hansı nəticəni qaytaracağını təyin edir. Mətn olduğu kimi, siyahılar və obyektlər isə JSON mətni kimi qaytarılır. Skripti Shortcuts işə salmayıbsa, metod false qaytarır.

**Shell əmrini işə sal** əməliyyatında əmr kimi `python3 Scripts/words.py`, giriş kimi isə istənilən mətn verin:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Qısayol `{"words": 12, "characters": 64}` nəticəsini alır. Dəyərləri oxumaq üçün «Girişdən lüğət al» əməliyyatından istifadə edin.

Node-da eyni nümunəni `node Scripts/words.mjs` əmri ilə işə salın:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash-də isə terminaldan bu əmrləri işlədin:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Pəncərəsiz nə işləyir

Yuxarıdakı əməliyyatlar, vidcet düymələri və x-callback-url keçidləri Cove bağlı qaldığı halda skriptinizi işə salır. Bu halda:

- Pəncərə tələb etməyən metodlar işləyir. Bunlara bildirişlər, təqvim, xatırlatmalar, kontaktlar, fayllar, Keychain, iCloud, `web.evaluate`, cihazdakı model və vidcetlər daxildir.
- Ekranda nəsə göstərən və ya Cove-un açıq olmasını tələb edən metodlar `needs-foreground` xətası verir. Bunlara `ui.*`, seçim pəncərələri, kamera, paylaşma menyusu, mübadilə buferini oxuma, cari məkan, toxunuş reaksiyaları və `shortcuts.run` daxildir.
- İcazə yalnız Cove açıq olanda soruşulur. Skripti Cove-da bir dəfə işə salıb suallara cavab verin, sonra avtomatlaşdırın.
- Arxa plandakı tətbiqlərə daha az yaddaş ayrılır. Sistem iri NumPy massivləri və ya böyük Pandas cədvəlləri ilə işləyən skriptləri dayandıra bilər. Belə skriptlər üçün **Əmri Cove-da işə sal** əməliyyatından istifadə edin.

Əvvəlcədən yoxlaya bilərsiniz. Pəncərə olmadıqda `cove.app.capabilities.get()["methods"]["ui.alert"]` `{"available": false, "reason": "needs-foreground"}` qaytarır.

## Skriptdən qısayol işə salın

`shortcuts.run` Shortcuts tətbiqini açır, qısayolu dəqiq adına görə işə salır, Cove-a qayıdır və qısayolun nəticəsini mətn kimi qaytarır. Cove ekranda açıq olmalıdır.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Qısayol nəticə vermədikdə və ya onu dayandırdıqda `None` (`null`) qaytarılır. Shortcuts-dan Cove-a qayıdış baş verməzsə, `timeout` saniyədən sonra (standart olaraq 300) `timeout` xətası yaranır. `shortcuts.open(name="Log Water")` yalnız qısayolu göstərir.

## Skripti keçidlə başladın

İstənilən tətbiq, veb səhifə və ya qısayol («URL-ləri aç» əməliyyatı ilə) Cove qovluğundakı skripti işə sala bilər:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` Cove qovluğuna nəzərən nisbi və ya mütləq fayl yoludur. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby və shell skriptləri işləyir.
- Hər `arg` bir arqumentə çevrilir (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` skriptin `cove.context["input"]` vasitəsilə oxuya biləcəyi mətni ötürür.
- Cove açılır və skripti yeni terminalda işə salır. İlk dəfə «İşə sal», «Həmişə icazə ver» və «Ləğv et» seçimlərini göstərir. Belə keçidi istənilən veb səhifə aça bilər, ona görə bu üsulla yalnız etibar etdiyiniz skriptləri işə salmağa icazə verin.

Terminal açmadan skripti işə salıb nəticəsini almaq üçün x-callback-url formasından istifadə edin:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Skript 0 statusu ilə bitdikdə Cove `x-success` ünvanını `result=<what it printed>` ilə açır. Digər hallarda `x-error` ünvanını `errorMessage` və `errorCode` ilə açır.

## Skriptin necə başladıldığını öyrənin

`cove.context` (Python) və `context` (Node) skriptin necə başladıldığını göstərir. Skripti özünüz və ya Shortcuts əməliyyatı ilə işə saldıqda onların dəyəri `{}` olur. Shortcuts əməliyyatlarında `shortcuts.getInput()` istifadə edin.

| `source` | İşə salan | Kontekstdəki digər məlumatlar |
| --- | --- | --- |
| `link` | `cove://run` keçidi | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` keçidi | `url`, `input` |
| `notification` | `run` ilə göndərilən bildirişə toxunuş | `notification`: `{id, action}` (`open` və ya düymənin identifikatoru) |
| `widget` | vidcetin düyməsi və ya yeniləmə skripti | `widget` (identifikatoru), `action` (`button` və ya `refresh`) |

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

Kontekst `COVE_CONTEXT` mühit dəyişənində JSON kimi saxlanılır. Shell skriptləri və digər dillər də onu oxuya bilər.

## Mümkün problemlər

- Əməliyyat nəticə qaytarmırsa, skript heç nə çap etməyib və `setOutput` çağırmayıb. Nə baş verdiyini görmək üçün Cove-da «Son icralar» bölməsinə baxın. Bu bölmə vidcet kimi də mövcuddur.
- `needs-foreground`: skript Cove-un ekranda açıq olmasını tələb edən metoddan istifadə edib. Yuxarıdakı siyahıya baxın.
- `permission-denied`: icazə verilməyib. Parametrlər › Tətbiqlər › Cove bölməsində onu aktiv edin.
- Keçid işləmirsə, `script` yolu Cove qovluğunda mövcud olmaya bilər və ya «Ləğv et» düyməsinə toxunmusunuz.

## Növbəti addımlar

- Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda hazır skriptlər var: `shortcuts_io.sh` («Shell əmrini işə sal» əməliyyatı ilə giriş və çıxış) və `run_from_link.py` (skripti başladan `cove://run` keçidi, Spotlight elementi və `cove.context` məlumatları).
- [Gününüz bir səhər bildirişində](morning-agenda.md) skripti avtomatlaşdırma ilə hər səhər işə düşür.
- [Veb səhifəni Markdown kimi saxlayın](save-web-page.md) skripti qısayol vasitəsilə Safari-nin paylaşma menyusundan işə düşür.
- İcazələr, arxa planda icra və xətalar haqqında ətraflı məlumat. [Əsas anlayışlar](../concepts.md)
