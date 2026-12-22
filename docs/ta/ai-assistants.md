# AI உதவியாளர்களுடன் பயன்படுத்தவும்

ChatGPT, Claude, Codex, Cursor மற்றும் GitHub Copilot போன்ற AI உதவியாளர்கள் Cove SDK பற்றி அறிந்தவுடன் உங்களுக்காக Cove ஸ்கிரிப்ட்களை எழுத முடியும். அவற்றுக்குத் தேவையானவற்றை Cove வழங்குகிறது: ஒரு skill, உங்கள் திட்டத்திற்கான சிறிய குறிப்பு, மற்றும் முழு ஆவணமும் ஒரே கோப்பில்.

## விரைவான வழி: ஒரே இணைப்பு

ஒரு chat உதவியாளரில், முழு ஆவணத்திற்கான இணைப்புடன் உங்கள் கோரிக்கையைத் தொடங்குங்கள்:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

உதவியாளரால் இணைப்புகளைத் திறக்க முடியாவிட்டால், கோப்பைப் பதிவிறக்கி அதற்குப் பதிலாக chat-இல் இணைக்கவும்.

## Cove-இல்: ஒரே கட்டளை

உங்கள் திட்டத்தை Cove-இல் திறந்து, Help மெனு அல்லது Command Palette (Cove-இன் அனைத்து கட்டளைகளின் தேடக்கூடிய பட்டியல்; விசைப்பலகையில் ⇧⌘P) இலிருந்து **Cove SDK: Add Instructions for AI to This Project** என்பதை இயக்கவும். இது திட்டத்தின் `AGENTS.md` கோப்பில் ஒரு Cove SDK பகுதியையும், `.agents/skills/` மற்றும் `.claude/skills/` ஆகியவற்றில் `cove-sdk` skill-ஐயும் (இணைப்புகளாக அல்லாமல் நகல்களாக) சேர்க்கிறது.

இந்தக் கோப்புகள் iCloud Drive அல்லது Git வழியாகத் திட்டத்துடன் பயணிக்கின்றன, எனவே உங்கள் கணினியில் உள்ள AI கருவி அவற்றைக் கண்டறியும், மேலும் அது எழுதும் ஸ்கிரிப்ட்கள் Cove-இல் இயங்கும்.

உங்கள் API key உடன் கூடிய Cove-இன் சொந்த chat ஆன Cove AI, ஏற்கனவே SDK-ஐ அறிந்துள்ளது மற்றும் தேவைப்படும்போது சரியான method அளவுருக்கள் மற்றும் எடுத்துக்காட்டுகளைத் தேடிப் பார்க்க முடியும். எதையும் அமைக்கத் தேவையில்லை.

பக்கவாட்டுப் பட்டையில் திறந்த மூல **Cline** ஏஜென்ட்டின் bring-your-own-key பதிப்பையும் Cove கொண்டுள்ளது. Cline-உம் `AGENTS.md` மற்றும் `cove-sdk` skill-ஐப் படிக்கும் வகையில் உங்கள் திட்டத்தில் மேலே உள்ள கட்டளையை இயக்கவும்.

## கைமுறையாக: skill

skill என்பது ஒரு பணிக்குத் தேவைப்படும்போது AI கருவி படிக்கும் வழிமுறைகளின் கோப்புறையாகும். Cove SDK skill-இல் ஒரு சிறிய வழிகாட்டி (`SKILL.md`), ஒவ்வொரு method-இன் பட்டியல் (`INDEX.md`) மற்றும் முழு குறிப்பு (`references/`) ஆகியவை உள்ளன.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) கோப்பைப் பதிவிறக்கி unzip செய்யவும். உங்களுக்கு `cove-sdk` என்ற கோப்புறை கிடைக்கும்.
2. உங்கள் கருவி skill-களைத் தேடும் இடத்தில் அந்தக் கோப்புறையை வைக்கவும். Claude Code: உங்கள் திட்டத்தில் `.claude/skills/cove-sdk`, அல்லது ஒவ்வொரு திட்டத்திற்கும் `~/.claude/skills/cove-sdk`. Codex: உங்கள் திட்டத்தில் `.agents/skills/cove-sdk`, அல்லது `~/.agents/skills/cove-sdk`.
3. "ஒரு புகைப்படத்தில் உள்ள உரையைப் படிக்கும் Cove ஸ்கிரிப்ட்" போன்ற உங்களுக்குத் தேவையானதைக் கேளுங்கள். பணி Cove பற்றியதாக இருக்கும்போது கருவி தானாகவே skill-ஐத் திறக்கும்.

skill-களைப் படிக்காத Cursor, GitHub Copilot மற்றும் பிற கருவிகள் கீழே உள்ள குறிப்பைப் பயன்படுத்துகின்றன.

## எந்தக் கருவிக்கும்: AGENTS.md குறிப்பு

பல AI கருவிகள் உங்கள் திட்டத்தின் மேல் நிலையில் உள்ள `AGENTS.md` என்ற கோப்பைப் படிக்கின்றன. அதில் [Cove SDK குறிப்பை](https://coveide.app/docs/skill/AGENTS.md) நகலெடுக்கவும். இது சுருக்கமானது: Python, Node மற்றும் terminal-க்கான விதிகள், பிழைகள், அனுமதிகள், கோப்புகள் மற்றும் ஒவ்வொரு method-ஐயும் எங்கே காண்பது என்பது இதில் உள்ளது.

அதே உரை `CLAUDE.md` (Claude Code) மற்றும் `.github/copilot-instructions.md` (GitHub Copilot) ஆகியவற்றிலும் வேலை செய்கிறது.

## நல்ல முடிவுகளுக்கான உதவிக்குறிப்புகள்

- ஸ்கிரிப்ட் எங்கே இயங்குகிறது என்பதைச் சொல்லுங்கள்: Python, Node அல்லது terminal-இல் "iPhone-இல் Cove-க்கான ஸ்கிரிப்ட்".
- Cancel (Python-இல் `None`, Node-இல் `null`) மற்றும் `permission-denied` போன்ற நீங்கள் சரிசெய்யக்கூடிய பிழைகளைக் கையாளச் சொல்லுங்கள்.
- iOS அனுமதிகளைக் கேட்கும் வகையில், ஆப் திறந்திருக்கும்போது புதிய ஸ்கிரிப்டை Cove-இல் ஒருமுறை இயக்கவும்.
- ஒரு பெயர் இல்லையென்றால், ஸ்கிரிப்ட் பிழையுடன் நின்றுவிடும். `INDEX.md`-இல் பெயரைச் சரிபார்க்குமாறு உதவியாளரிடம் கேளுங்கள்.

## ஒவ்வொரு கோப்பும்

| கோப்பு | அது என்ன |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI கருவிகளுக்கான Cove-இன் வலைப்பக்கங்கள் மற்றும் ஆவணங்களின் பட்டியல். |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ஆவணப் பக்கங்களின் பட்டியல் மட்டும். |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | முழு ஆவணமும் ஒரே Markdown கோப்பில். |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | unzip செய்ய வேண்டிய கோப்புறையாக skill. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) மற்றும் `references/<namespace>.md` உடன் கூடிய skill-இன் வழிகாட்டி. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ஒரு திட்டத்தின் `AGENTS.md`-க்கான குறிப்பு. |

இந்த ஆவணங்களின் ஒவ்வொரு பக்கமும் அதன் முகவரியில் கடைசி சாய்வுக்கோட்டிற்குப் பதிலாக `.md` உடன் சாதாரண Markdown ஆகவும் உள்ளது, எடுத்துக்காட்டாக [docs/getting-started.md](https://coveide.app/docs/getting-started.md). தொடக்கப் பக்கம் [docs/index.md](https://coveide.app/docs/index.md).
