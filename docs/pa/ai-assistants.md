# AI ਸਹਾਇਕਾਂ ਨਾਲ ਵਰਤੋ

ChatGPT, Claude, Codex, Cursor ਅਤੇ GitHub Copilot ਵਰਗੇ AI ਸਹਾਇਕ ਤੁਹਾਡੇ ਲਈ Cove ਸਕ੍ਰਿਪਟਾਂ ਲਿਖ ਸਕਦੇ ਹਨ, ਬੱਸ ਇੱਕ ਵਾਰ ਉਹਨਾਂ ਨੂੰ Cove SDK ਦੀ ਜਾਣਕਾਰੀ ਮਿਲ ਜਾਵੇ। Cove ਉਹ ਸਭ ਕੁਝ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ ਜਿਸਦੀ ਉਹਨਾਂ ਨੂੰ ਲੋੜ ਹੈ: ਇੱਕ skill, ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਲਈ ਇੱਕ ਛੋਟਾ ਨੋਟ, ਅਤੇ ਪੂਰੀ ਦਸਤਾਵੇਜ਼ੀ ਇੱਕ ਫ਼ਾਈਲ ਵਿੱਚ।

## ਸਭ ਤੋਂ ਤੇਜ਼ ਤਰੀਕਾ: ਇੱਕ ਲਿੰਕ

ਕਿਸੇ ਚੈਟ ਸਹਾਇਕ ਵਿੱਚ, ਆਪਣੀ ਬੇਨਤੀ ਪੂਰੀ ਦਸਤਾਵੇਜ਼ੀ ਦੇ ਲਿੰਕ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ਜੇ ਸਹਾਇਕ ਲਿੰਕ ਨਹੀਂ ਖੋਲ੍ਹ ਸਕਦਾ, ਤਾਂ ਇਸ ਦੀ ਬਜਾਏ ਫ਼ਾਈਲ ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਚੈਟ ਵਿੱਚ ਨੱਥੀ ਕਰੋ।

## Cove ਵਿੱਚ: ਇੱਕ ਕਮਾਂਡ

Cove ਵਿੱਚ ਆਪਣਾ ਪ੍ਰੋਜੈਕਟ ਖੋਲ੍ਹੋ ਅਤੇ Help ਮੀਨੂ ਜਾਂ Command Palette (Cove ਦੀਆਂ ਸਾਰੀਆਂ ਕਮਾਂਡਾਂ ਦੀ ਖੋਜਯੋਗ ਸੂਚੀ; ਕੀਬੋਰਡ 'ਤੇ ⇧⌘P) ਤੋਂ **Cove SDK: Add Instructions for AI to This Project** ਚਲਾਓ। ਇਹ ਪ੍ਰੋਜੈਕਟ ਦੀ `AGENTS.md` ਵਿੱਚ ਇੱਕ Cove SDK ਭਾਗ, ਅਤੇ `.agents/skills/` ਤੇ `.claude/skills/` ਵਿੱਚ `cove-sdk` skill (ਲਿੰਕਾਂ ਵਜੋਂ ਨਹੀਂ, ਕਾਪੀਆਂ ਵਜੋਂ) ਜੋੜਦਾ ਹੈ।

ਇਹ ਫ਼ਾਈਲਾਂ iCloud Drive ਜਾਂ Git ਰਾਹੀਂ ਪ੍ਰੋਜੈਕਟ ਦੇ ਨਾਲ ਜਾਂਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਤੁਹਾਡੇ ਕੰਪਿਊਟਰ 'ਤੇ ਮੌਜੂਦ AI ਟੂਲ ਇਹਨਾਂ ਨੂੰ ਲੱਭ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੀਆਂ ਲਿਖੀਆਂ ਸਕ੍ਰਿਪਟਾਂ Cove ਵਿੱਚ ਚੱਲਦੀਆਂ ਹਨ।

Cove AI, ਜੋ ਤੁਹਾਡੀ API key ਨਾਲ Cove ਦੀ ਆਪਣੀ ਚੈਟ ਹੈ, ਪਹਿਲਾਂ ਹੀ SDK ਨੂੰ ਜਾਣਦੀ ਹੈ ਅਤੇ ਲੋੜ ਪੈਣ 'ਤੇ ਸਹੀ method parameters ਅਤੇ ਉਦਾਹਰਨਾਂ ਲੱਭ ਸਕਦੀ ਹੈ। ਕੁਝ ਵੀ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

Cove ਵਿੱਚ ਸਾਈਡਬਾਰ ਵਿੱਚ ਓਪਨ-ਸੋਰਸ **Cline** ਏਜੰਟ ਦਾ ਆਪਣੀ-key-ਲਿਆਓ (bring-your-own-key) ਬਿਲਡ ਵੀ ਸ਼ਾਮਲ ਹੈ। ਆਪਣੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਉੱਪਰ ਦਿੱਤੀ ਕਮਾਂਡ ਚਲਾਓ ਤਾਂ ਜੋ Cline ਵੀ `AGENTS.md` ਅਤੇ `cove-sdk` skill ਨੂੰ ਪੜ੍ਹ ਸਕੇ।

## ਹੱਥੀਂ: skill

skill ਹਦਾਇਤਾਂ ਦਾ ਇੱਕ ਫ਼ੋਲਡਰ ਹੁੰਦਾ ਹੈ ਜਿਸਨੂੰ AI ਟੂਲ ਉਦੋਂ ਪੜ੍ਹਦਾ ਹੈ ਜਦੋਂ ਕਿਸੇ ਕੰਮ ਲਈ ਇਸਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। Cove SDK skill ਵਿੱਚ ਇੱਕ ਛੋਟੀ ਗਾਈਡ (`SKILL.md`), ਹਰ method ਦੀ ਸੂਚੀ (`INDEX.md`) ਅਤੇ ਪੂਰਾ ਹਵਾਲਾ (`references/`) ਹੈ।

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਇਸਨੂੰ unzip ਕਰੋ। ਤੁਹਾਨੂੰ `cove-sdk` ਨਾਮ ਦਾ ਇੱਕ ਫ਼ੋਲਡਰ ਮਿਲੇਗਾ।
2. ਉਸ ਫ਼ੋਲਡਰ ਨੂੰ ਉੱਥੇ ਰੱਖੋ ਜਿੱਥੇ ਤੁਹਾਡਾ ਟੂਲ skills ਲੱਭਦਾ ਹੈ। Claude Code: ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ `.claude/skills/cove-sdk`, ਜਾਂ ਹਰ ਪ੍ਰੋਜੈਕਟ ਲਈ `~/.claude/skills/cove-sdk`। Codex: ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ `.agents/skills/cove-sdk`, ਜਾਂ `~/.agents/skills/cove-sdk`।
3. ਜੋ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਉਹ ਪੁੱਛੋ, ਜਿਵੇਂ "a Cove script that reads the text in a photo"। ਜਦੋਂ ਕੰਮ Cove ਬਾਰੇ ਹੁੰਦਾ ਹੈ ਤਾਂ ਟੂਲ ਆਪਣੇ ਆਪ skill ਖੋਲ੍ਹ ਲੈਂਦਾ ਹੈ।

Cursor, GitHub Copilot ਅਤੇ ਹੋਰ ਟੂਲ ਜੋ skills ਨਹੀਂ ਪੜ੍ਹਦੇ, ਹੇਠਾਂ ਦਿੱਤੇ ਨੋਟ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ।

## ਕੋਈ ਵੀ ਟੂਲ: AGENTS.md ਨੋਟ

ਬਹੁਤ ਸਾਰੇ AI ਟੂਲ ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਸਿਖਰ 'ਤੇ `AGENTS.md` ਨਾਮ ਦੀ ਫ਼ਾਈਲ ਪੜ੍ਹਦੇ ਹਨ। ਇਸ ਵਿੱਚ [Cove SDK ਨੋਟ](https://coveide.app/docs/skill/AGENTS.md) ਕਾਪੀ ਕਰੋ। ਇਹ ਛੋਟਾ ਹੈ: Python, Node ਅਤੇ ਟਰਮੀਨਲ ਲਈ ਨਿਯਮ, ਗਲਤੀਆਂ, ਇਜਾਜ਼ਤਾਂ, ਫ਼ਾਈਲਾਂ, ਅਤੇ ਹਰ method ਨੂੰ ਕਿੱਥੇ ਲੱਭਣਾ ਹੈ।

ਇਹੀ ਟੈਕਸਟ `CLAUDE.md` (Claude Code) ਅਤੇ `.github/copilot-instructions.md` (GitHub Copilot) ਵਿੱਚ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ।

## ਚੰਗੇ ਨਤੀਜਿਆਂ ਲਈ ਸੁਝਾਅ

- ਦੱਸੋ ਕਿ ਸਕ੍ਰਿਪਟ ਕਿੱਥੇ ਚੱਲਦੀ ਹੈ: "a script for Cove on iPhone", Python, Node ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ।
- ਇਸਨੂੰ Cancel (Python ਵਿੱਚ `None`, Node ਵਿੱਚ `null`) ਅਤੇ ਉਹਨਾਂ ਗਲਤੀਆਂ ਨੂੰ ਸੰਭਾਲਣ ਲਈ ਕਹੋ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਠੀਕ ਕਰ ਸਕਦੇ ਹੋ, ਜਿਵੇਂ ਕਿ `permission-denied`।
- ਐਪ ਖੋਲ੍ਹ ਕੇ Cove ਵਿੱਚ ਨਵੀਂ ਸਕ੍ਰਿਪਟ ਨੂੰ ਇੱਕ ਵਾਰ ਚਲਾਓ, ਤਾਂ ਜੋ iOS ਇਜਾਜ਼ਤਾਂ ਮੰਗ ਸਕੇ।
- ਜੇ ਕੋਈ ਨਾਮ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ ਸਕ੍ਰਿਪਟ ਗਲਤੀ ਨਾਲ ਰੁਕ ਜਾਂਦੀ ਹੈ। ਸਹਾਇਕ ਨੂੰ `INDEX.md` ਵਿੱਚ ਨਾਮ ਚੈੱਕ ਕਰਨ ਲਈ ਕਹੋ।

## ਹਰ ਫ਼ਾਈਲ

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਹੈ |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI ਟੂਲਾਂ ਲਈ Cove ਦੇ ਵੈੱਬ ਪੰਨਿਆਂ ਅਤੇ ਦਸਤਾਵੇਜ਼ੀ ਦੀ ਸੂਚੀ। |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ਸਿਰਫ਼ ਦਸਤਾਵੇਜ਼ੀ ਪੰਨਿਆਂ ਦੀ ਸੂਚੀ। |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ਪੂਰੀ ਦਸਤਾਵੇਜ਼ੀ ਇੱਕ Markdown ਫ਼ਾਈਲ ਵਿੱਚ। |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill, unzip ਕਰਨ ਲਈ ਇੱਕ ਫ਼ੋਲਡਰ ਵਜੋਂ। |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill ਦੀ ਗਾਈਡ, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ਅਤੇ `references/<namespace>.md` ਦੇ ਨਾਲ। |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ਪ੍ਰੋਜੈਕਟ ਦੀ `AGENTS.md` ਲਈ ਨੋਟ। |

ਇਸ ਦਸਤਾਵੇਜ਼ੀ ਦਾ ਹਰ ਪੰਨਾ ਸਾਦਾ Markdown ਵੀ ਹੈ, ਇਸਦੇ ਪਤੇ 'ਤੇ ਆਖਰੀ ਸਲੈਸ਼ ਦੀ ਥਾਂ `.md` ਲਗਾ ਕੇ, ਜਿਵੇਂ [docs/getting-started.md](https://coveide.app/docs/getting-started.md)। ਸ਼ੁਰੂਆਤੀ ਪੰਨਾ [docs/index.md](https://coveide.app/docs/index.md) ਹੈ।
