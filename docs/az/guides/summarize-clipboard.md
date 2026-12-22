# Mübadilə buferindəki mətni cihazdakı modellə xülasə edin

`ai.local.generate` sorğunu Apple-ın cihazdakı modeli ilə cavablandırır. Skript kopyaladığınız mətni oxuyur, xülasə edir və xülasəni mübadilə buferinə köçürür. Bütün bunlar cihazda və oflayn baş verir.

## Nə hazırlayacaqsınız

Məqaləni və ya uzun mesajı kopyalayıb skripti işə salın. Açılan pəncərədə üç cümləlik xülasə görünür. «Köçür» düyməsinə toxunduqda mübadilə buferindəki mətn xülasə ilə əvəz olunur.

## Nə lazımdır

- iOS və ya iPadOS 26 və ya daha yeni versiya, Apple Intelligence dəstəkləyən cihaz və Parametrlərdə aktiv edilmiş Apple Intelligence.
- Cove ekranda açıq olmalıdır. Həm mübadilə buferini oxumaq, həm də xəbərdarlıq göstərmək üçün bu tələb olunur.
- Şəbəkə və API açarı lazım deyil. Məlumat cihazdan kənara çıxmır.

Model kiçikdir. Mətnləri xülasə etmək, yenidən yazmaq və onlardan təfərrüatları çıxarmaq üçün əlverişlidir. Modelin öz biliyinə əsaslanmalı olduğu fakt suallarında imkanları məhduddur.

## Modelin əlçatanlığını yoxlayın

```python
import cove

print(cove.ai.local.get_status())
```

Modeldən istifadə etmək mümkündürsə, `available` dəyəri true olur. Əks halda `reason` səbəbi göstərir: `os` (sistem 26-cı versiyadan köhnədir) və ya `device`. `detail` daha ətraflı məlumat verir, məsələn, `appleIntelligenceNotEnabled` və ya `modelNotReady` (model hələ endirilir). `message` istifadəçiyə göstərə biləcəyiniz cümlədir.

<a id="in-python"></a>

## Python skripti

Faylı `Scripts/summarize.py` adı ilə saxlayın.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` və `cove.copy()` müvafiq olaraq `cove.data.clipboard.read()` və `cove.data.clipboard.write()` metodlarının qısa adlarıdır.
- `ui.alert` toxunulan düymənin indeksini qaytarır, ona görə 0 «Köçür» düyməsinə uyğundur. Pəncərə seçim edilmədən bağlanarsa, `None` qaytarır.
- Mətn 12 000 simvola qədər qısaldılır. Model bir dəfəyə məhdud həcmdə mətn oxuya bilir və çox uzun mətnlər xəta verir.

<a id="in-node"></a>

## Node skripti

Faylı `Scripts/summarize.mjs` adı ilə saxlayın.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Skripti işə salın

Mətni kopyalayın, Cove-a keçin və «İşə sal» düyməsinə toxunun və ya terminalda bu əmri yazın:

```sh
python3 Scripts/summarize.py
```

Sistem Cove-un başqa tətbiqdən mətn yapışdırmasına icazə istəyərsə, «Yapışdırmağa icazə ver» düyməsinə toxunun.

## Strukturlaşdırılmış cavablar

`ai.local.generate_object` (Node-da `ai.local.generateObject`) sərbəst mətn əvəzinə JSON Schema-ya uyğun məlumat qaytarır. Məsələn, mesajdan görüləcək işləri çıxara bilərsiniz:

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Cavab həmişə həmin struktura uyğun olur. Hər xassənin `description` dəyəri modelə istiqamət verir.

## Mümkün problemlər

- `capability-unavailable`: model burada əlçatan deyil. Səbəbini `ai.local.getStatus()` göstərir.
- `needs-foreground`: mübadilə buferini oxumaq və xəbərdarlıq göstərmək üçün Cove ekranda açıq olmalıdır. Buna görə skript vidcet düyməsindən və ya arxa plandakı qısayoldan işləyə bilmir. Mətni qısayolun girişi kimi ötürüb xülasəni bildirişlə göndərin.
- `invalid-input`: sorğu və cavab model üçün həddən artıq uzundur və ya mətn modelin dəstəkləmədiyi dildədir. `status["languages"]` dəstəklənən dilləri göstərir.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Növbəti addımlar

- Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda hazır skriptlər var: `web_summary.mjs` (veb səhifəni xülasə edir və ya modelin niyə əlçatan olmadığını izah edir) və `clipboard.mjs` (kopyalanan mətni səliqəyə salır).
- Xülasəni oflayn tərcümə edin. [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- Xülasəni səsləndirin: `cove.speak(text=summary)`.
- Veb səhifələri xülasə edin. [Veb səhifəni Markdown kimi saxlayın](save-web-page.md)
