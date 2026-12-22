# Yapay zeka asistanlarıyla kullanın

ChatGPT, Claude, Codex, Cursor ve GitHub Copilot gibi yapay zeka asistanları, Cove SDK'yı öğrendikten sonra sizin için Cove betikleri yazabilir. Cove, ihtiyaçları olan her şeyi sunar: bir skill, projeniz için kısa bir not ve tek bir dosyada tüm belgeler.

## En hızlı yol: tek bir bağlantı

Bir sohbet asistanında isteğinize tüm belgelerin bağlantısıyla başlayın:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Asistan bağlantıları açamıyorsa dosyayı indirip sohbete ekleyin.

## Cove içinde: tek bir komut

Projenizi Cove'da açın ve Yardım menüsünden veya Komut Paleti'nden (Cove'un tüm komutlarının aranabilir listesi; klavyede ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project** komutunu çalıştırın. Bu komut, projenin `AGENTS.md` dosyasına bir Cove SDK bölümü ekler ve `cove-sdk` skill'ini `.agents/skills/` ve `.claude/skills/` klasörlerine (bağlantı olarak değil, kopya olarak) ekler.

Dosyalar iCloud Drive veya Git üzerinden projeyle birlikte taşınır; böylece bilgisayarınızdaki yapay zeka aracı bunları bulur ve yazdığı betikler Cove'da çalışır.

Cove'un kendi API anahtarınızla çalışan sohbeti olan Cove AI, SDK'yı zaten bilir ve gerektiğinde tam yöntem parametrelerine ve örneklere bakabilir. Kurmanız gereken bir şey yoktur.

Cove ayrıca kenar çubuğunda açık kaynaklı **Cline** aracısının kendi anahtarınızı getirdiğiniz (bring-your-own-key) bir sürümünü içerir. Cline'ın da `AGENTS.md` dosyasını ve `cove-sdk` skill'ini okuyabilmesi için yukarıdaki komutu projenizde çalıştırın.

## Elle kurulum: skill

Skill, bir görev gerektirdiğinde yapay zeka aracının okuduğu talimatlar klasörüdür. Cove SDK skill'i kısa bir kılavuz (`SKILL.md`), her yöntemin bir listesi (`INDEX.md`) ve tam başvuru (`references/`) içerir.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) dosyasını indirin ve açın. `cove-sdk` adlı bir klasör elde edersiniz.
2. Bu klasörü aracınızın skill aradığı yere koyun. Claude Code: projenizde `.claude/skills/cove-sdk` veya her proje için `~/.claude/skills/cove-sdk`. Codex: projenizde `.agents/skills/cove-sdk` veya `~/.agents/skills/cove-sdk`.
3. İstediğiniz şeyi sorun; örneğin "bir fotoğraftaki metni okuyan bir Cove betiği". Görev Cove ile ilgili olduğunda araç skill'i kendiliğinden açar.

Cursor, GitHub Copilot ve skill okumayan diğer araçlar aşağıdaki notu kullanır.

## Herhangi bir araç: AGENTS.md notu

Birçok yapay zeka aracı projenizin en üstünde `AGENTS.md` adlı bir dosya okur. [Cove SDK notunu](https://coveide.app/docs/skill/AGENTS.md) bu dosyanın içine kopyalayın. Kısa bir nottur: Python, Node ve terminal kuralları, hatalar, izinler, dosyalar ve her yöntemin nerede bulunacağı yer alır.

Aynı metin `CLAUDE.md` (Claude Code) ve `.github/copilot-instructions.md` (GitHub Copilot) dosyalarında da çalışır.

## İyi sonuçlar için ipuçları

- Betiğin nerede çalışacağını belirtin: Python, Node veya terminalde "iPhone'da Cove için bir betik".
- İptal durumunu (Python'da `None`, Node'da `null`) ve `permission-denied` gibi düzeltebileceğiniz hataları işlemesini isteyin.
- iOS'in izin isteyebilmesi için yeni betiği uygulama açıkken Cove'da bir kez çalıştırın.
- Bir ad mevcut değilse betik hatayla durur. Asistandan adı `INDEX.md` içinde kontrol etmesini isteyin.

## Tüm dosyalar

| Dosya | Nedir |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Yapay zeka araçları için Cove'un web sayfalarının ve belgelerinin listesi. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Yalnızca belge sayfalarının listesi. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Tek bir Markdown dosyasında tüm belgeler. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Açılacak bir klasör olarak skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ve `references/<namespace>.md` ile birlikte skill kılavuzu. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Bir projenin `AGENTS.md` dosyası için not. |

Bu belgelerin her sayfası aynı zamanda son eğik çizgi yerine `.md` konularak düz Markdown olarak da erişilebilir; örneğin [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Başlangıç sayfası [docs/index.md](https://coveide.app/docs/index.md) adresindedir.
