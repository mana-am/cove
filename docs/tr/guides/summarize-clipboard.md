# Panodaki metni aygıttaki modelle özetleyin

`ai.local.generate`, Apple’ın aygıtta çalışan modeliyle bir istemi yanıtlar. Böylece bir betik kopyaladığınız metni okuyabilir, özetleyebilir ve özeti panoya geri yazabilir. Tüm işlemler aygıtta, çevrimdışı gerçekleşir.

## Ne yapacaksınız?

Bir yazıyı veya uzun bir mesajı kopyalayıp betiği çalıştırın. Açılan uyarıda üç cümlelik bir özet görünür. Kopyala’ya dokunduğunuzda özet panodaki metnin yerini alır.

## Gerekenler

- iOS veya iPadOS 26 ya da daha yenisi, Apple Intelligence’ı destekleyen bir aygıt ve Ayarlar’da Apple Intelligence’ın açık olması.
- Cove’un ekranda açık olması. Panoyu okumak ve uyarıyı göstermek için bu gereklidir.
- İnternet bağlantısı veya API anahtarı gerekmez. Tüm veriler aygıtta kalır.

Model küçüktür. Özetleme, yeniden yazma ve ayrıntıları ayıklama işlerinde iyidir. Metinde verilmeyen bilgilere dayalı sorularda zorlanabilir.

## Modelin kullanılabilirliğini kontrol edin

```python
import cove

print(cove.ai.local.get_status())
```

Model kullanılabiliyorsa `available` değeri true olur. Kullanılamıyorsa `reason` nedeni belirtir. Örneğin `os`, sistem sürümünün 26’dan eski olduğunu belirtir. Olası bir başka değer `device`’tır. `detail`, `appleIntelligenceNotEnabled` veya `modelNotReady` (model hâlâ indiriliyor) gibi ayrıntılar verir. `message`, kullanıcıya gösterebileceğiniz bir cümledir.

<a id="in-python"></a>

## Python betiği

`Scripts/summarize.py` adıyla kaydedin.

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

- `cove.paste()` ve `cove.copy()`, sırasıyla `cove.data.clipboard.read()` ve `cove.data.clipboard.write()` için kullanılan kısa adlardır.
- `ui.alert`, dokunulan düğmenin indeksini döndürür. 0, Kopyala’ya karşılık gelir. Bir seçim yapılmadan uyarı kapatılırsa `None` döndürür.
- Metin 12.000 karakterle sınırlandırılır. Model tek seferde sınırlı miktarda metin okuyabilir. Çok uzun metinler hata verir.

<a id="in-node"></a>

## Node betiği

`Scripts/summarize.mjs` adıyla kaydedin.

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

## Çalıştırın

Bir metni kopyalayın, Cove’a geçip Çalıştır’a dokunun veya terminalde şu komutu girin.

```sh
python3 Scripts/summarize.py
```

Sistem, Cove’un başka bir uygulamadan yapıştırmasına izin verip vermediğinizi sorabilir. Yapıştırmaya İzin Ver’e dokunun.

## Yapılandırılmış yanıtlar

`ai.local.generate_object` (Node’da `ai.local.generateObject`), verileri bir JSON Schema’ya uygun biçimde döndürür. Örneğin bir mesajdaki yapılacak işleri bu şekilde alabilirsiniz.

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

Yanıt her zaman bu yapıya uyar. Her özelliğin `description` değeri modele ne üretmesi gerektiğini anlatır.

## Karşılaşabileceğiniz sorunlar

- `capability-unavailable` modelin kullanılamadığını belirtir. Nedenini `ai.local.getStatus()` ile öğrenebilirsiniz.
- `needs-foreground`, pano ve uyarıların Cove’un ekranda açık olmasını gerektirdiğini belirtir. Bu nedenle betiği bir araç takımı düğmesinden veya arka plandaki kestirmeden çalıştıramazsınız. Bunun yerine metni kestirme girdisi olarak verin ve özeti bildirim olarak gönderin.
- `invalid-input`, istem ve yanıt model için fazla uzun olduğunda veya metin desteklenmeyen bir dilde olduğunda görülür. `status["languages"]` desteklenen dilleri listeler.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe çalıştırmaya hazır `web_summary.mjs` (bir web sayfasını özetler veya modelin neden kullanılamadığını açıklar) ve `clipboard.mjs` (kopyalanan metni düzenler) örneklerini bulabilirsiniz.
- Özeti [ai.translate.translate](../reference/ai.md#ai.translate.translate) ile çevrimdışı çevirin.
- Özeti seslendirmek için `cove.speak(text=summary)` kullanın.
- Web sayfalarını özetleyin. [Bir web sayfasını Markdown olarak kaydedin](save-web-page.md)
