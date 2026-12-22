# AI köməkçiləri ilə istifadə

ChatGPT, Claude, Codex, Cursor və GitHub Copilot kimi AI köməkçiləri Cove SDK-nı tanıdıqdan sonra sizin üçün Cove skriptləri yaza bilər. Cove onlara lazım olan hər şeyi dərc edir: bir bacarıq (skill), layihəniz üçün qısa qeyd və bütün sənədlər bir faylda.

## Ən sürətli yol: bir keçid

Çat köməkçisində sorğunuza bütün sənədlərə aparan keçidlə başlayın:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Köməkçi keçidləri aça bilmirsə, faylı endirib çata əlavə edin.

## Cove daxilində: bir əmr

Layihənizi Cove-da açın və Help menyusundan və ya Command Palette-dən (Cove-un bütün əmrlərinin axtarıla bilən siyahısı; klaviaturada ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project** əmrini işə salın. Bu, layihənin `AGENTS.md` faylına Cove SDK bölməsini, `.agents/skills/` və `.claude/skills/` qovluqlarına isə `cove-sdk` bacarığını əlavə edir (keçid kimi deyil, nüsxə kimi).

Fayllar layihə ilə birlikdə iCloud Drive və ya Git vasitəsilə ötürülür, beləliklə kompüterinizdəki AI aləti onları tapır və yazdığı skriptlər Cove-da işləyir.

Cove AI (öz API açarınızla işləyən Cove çatı) artıq SDK-nı tanıyır və lazım gəldikdə dəqiq metod parametrlərini və nümunələri özü tapa bilir. Əlavə heç nə quraşdırmağa ehtiyac yoxdur.

Cove həmçinin yan paneldə açıq mənbəli **Cline** agentinin öz açarınızla işləyən versiyasını da ehtiva edir. Cline-ın da `AGENTS.md` faylını və `cove-sdk` bacarığını oxuması üçün yuxarıdakı əmri layihənizdə işə salın.

## Əl ilə: bacarıq (skill)

Bacarıq, tapşırıq tələb etdikdə AI alətinin oxuduğu təlimatlar qovluğudur. Cove SDK bacarığında qısa bələdçi (`SKILL.md`), hər metodun siyahısı (`INDEX.md`) və tam istinad sənədləri (`references/`) var.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) faylını endirin və arxivdən çıxarın. `cove-sdk` adlı qovluq alacaqsınız.
2. Həmin qovluğu alətinizin bacarıqları axtardığı yerə qoyun. Claude Code: layihənizdə `.claude/skills/cove-sdk`, yaxud bütün layihələr üçün `~/.claude/skills/cove-sdk`. Codex: layihənizdə `.agents/skills/cove-sdk`, yaxud `~/.agents/skills/cove-sdk`.
3. İstədiyinizi soruşun, məsələn, "a Cove script that reads the text in a photo". Tapşırıq Cove ilə bağlı olduqda alət bacarığı özü açır.

Cursor, GitHub Copilot və bacarıqları oxumayan digər alətlər aşağıdakı qeyddən istifadə edir.

## İstənilən alət: AGENTS.md qeydi

Bir çox AI alətləri layihənizin əsas qovluğunda `AGENTS.md` adlı faylı oxuyur. [Cove SDK qeydini](https://coveide.app/docs/skill/AGENTS.md) ora köçürün. Qısadır: Python, Node və terminal üçün qaydalar, xətalar, icazələr, fayllar və hər metodun harada tapılacağı.

Eyni mətn `CLAUDE.md` (Claude Code) və `.github/copilot-instructions.md` (GitHub Copilot) fayllarında da işləyir.

## Yaxşı nəticələr üçün məsləhətlər

- Skriptin harada işləyəcəyini qeyd edin: Python, Node və ya terminalda "a script for Cove on iPhone".
- Ləğv etməni (Python-da `None`, Node-da `null`) və düzəldə biləcəyiniz xətaları, məsələn, `permission-denied` xətasını idarə etməsini istəyin.
- iOS-un icazə istəyə bilməsi üçün yeni skripti tətbiq açıq ikən Cove-da bir dəfə işə salın.
- Ad mövcud deyilsə, skript xəta ilə dayanır. Köməkçidən adı `INDEX.md` faylında yoxlamasını istəyin.

## Bütün fayllar

| Fayl | Nədir |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI alətləri üçün Cove veb-səhifələrinin və sənədlərinin siyahısı. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Yalnız sənəd səhifələrinin siyahısı. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Bütün sənədlər bir Markdown faylında. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Arxivdən çıxarılmalı qovluq şəklində bacarıq. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) və `references/<namespace>.md` ilə birlikdə bacarıq bələdçisi. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Layihənin `AGENTS.md` faylı üçün qeyd. |

Bu sənədlərin hər bir səhifəsi sonuncu əyri xəttin yerinə `.md` yazılmış ünvanında sadə Markdown formatında da mövcuddur, məsələn, [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Başlanğıc səhifəsi [docs/index.md](https://coveide.app/docs/index.md)-dir.
