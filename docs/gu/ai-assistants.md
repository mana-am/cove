# AI સહાયકો સાથે વાપરો

ChatGPT, Claude, Codex, Cursor અને GitHub Copilot જેવા AI સહાયકો એકવાર Cove SDK જાણી લે, પછી તમારા માટે Cove સ્ક્રિપ્ટ્સ લખી શકે છે. તેમને જે જોઈએ છે તે Cove પ્રકાશિત કરે છે: એક skill, તમારા પ્રોજેક્ટ માટે એક ટૂંકી નોંધ, અને એક જ ફાઇલમાં આખું દસ્તાવેજીકરણ.

## સૌથી ઝડપી રસ્તો: એક લિંક

ચેટ સહાયકમાં, તમારી વિનંતીની શરૂઆત સંપૂર્ણ દસ્તાવેજીકરણની લિંકથી કરો:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

જો સહાયક લિંક્સ ખોલી શકતો ન હોય, તો ફાઇલ ડાઉનલોડ કરો અને તેને બદલે ચેટમાં જોડો.

## Cove માં: એક કમાન્ડ

Cove માં તમારો પ્રોજેક્ટ ખોલો અને Help મેનૂ અથવા Command Palette (Cove ના બધા કમાન્ડ્સની શોધી શકાય તેવી યાદી; કીબોર્ડ પર ⇧⌘P) માંથી **Cove SDK: Add Instructions for AI to This Project** ચલાવો. તે પ્રોજેક્ટની `AGENTS.md` માં Cove SDK વિભાગ ઉમેરે છે, અને `.agents/skills/` તથા `.claude/skills/` માં `cove-sdk` skill ઉમેરે છે (લિંક તરીકે નહીં, પણ કૉપિ તરીકે).

ફાઇલો iCloud Drive અથવા Git દ્વારા પ્રોજેક્ટ સાથે રહે છે, જેથી તમારા કમ્પ્યુટર પરનું AI ટૂલ તેમને શોધી શકે છે, અને તે જે સ્ક્રિપ્ટ્સ લખે છે તે Cove માં ચાલે છે.

Cove AI, તમારી API કી સાથેની Cove ની પોતાની ચેટ, પહેલેથી જ SDK ને જાણે છે અને જરૂર પડ્યે ચોક્કસ મેથડ પેરામીટર્સ અને ઉદાહરણો જોઈ શકે છે. તેમાં કંઈ સેટઅપ કરવાની જરૂર નથી.

Cove માં સાઇડબારમાં ઓપન-સોર્સ **Cline** એજન્ટનું તમારી-પોતાની-કી-લાવો (bring-your-own-key) બિલ્ડ પણ સામેલ છે. તમારા પ્રોજેક્ટમાં ઉપરનો કમાન્ડ ચલાવો જેથી Cline પણ `AGENTS.md` અને `cove-sdk` skill વાંચે.

## જાતે કરો: skill

skill એ સૂચનાઓનું એક ફોલ્ડર છે જેને AI ટૂલ ત્યારે વાંચે છે જ્યારે કોઈ કાર્ય માટે તેની જરૂર હોય. Cove SDK skill માં એક ટૂંકી માર્ગદર્શિકા (`SKILL.md`), દરેક મેથડની યાદી (`INDEX.md`) અને સંપૂર્ણ સંદર્ભ (`references/`) છે.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ડાઉનલોડ કરો અને તેને અનઝિપ કરો. તમને `cove-sdk` નામનું ફોલ્ડર મળશે.
2. તમારું ટૂલ જ્યાં skills શોધે છે ત્યાં તે ફોલ્ડર મૂકો. Claude Code: તમારા પ્રોજેક્ટમાં `.claude/skills/cove-sdk`, અથવા દરેક પ્રોજેક્ટ માટે `~/.claude/skills/cove-sdk`. Codex: તમારા પ્રોજેક્ટમાં `.agents/skills/cove-sdk`, અથવા `~/.agents/skills/cove-sdk`.
3. તમારે જે જોઈએ છે તે પૂછો, જેમ કે "એક Cove સ્ક્રિપ્ટ જે ફોટામાંનું લખાણ વાંચે". જ્યારે કાર્ય Cove વિશે હોય ત્યારે ટૂલ જાતે જ skill ખોલે છે.

Cursor, GitHub Copilot અને અન્ય ટૂલ્સ જે skills વાંચતા નથી તે નીચેની નોંધનો ઉપયોગ કરે છે.

## કોઈપણ ટૂલ: AGENTS.md નોંધ

ઘણા AI ટૂલ્સ તમારા પ્રોજેક્ટની ટોચ પર `AGENTS.md` નામની ફાઇલ વાંચે છે. તેમાં [Cove SDK નોંધ](https://coveide.app/docs/skill/AGENTS.md) કૉપિ કરો. તે ટૂંકી છે: Python, Node અને ટર્મિનલ માટેના નિયમો, ભૂલો, પરવાનગીઓ, ફાઇલો અને દરેક મેથડ ક્યાં શોધવી તેની માહિતી.

આ જ લખાણ `CLAUDE.md` (Claude Code) અને `.github/copilot-instructions.md` (GitHub Copilot) માં પણ કામ કરે છે.

## સારા પરિણામો માટે ટિપ્સ

- સ્ક્રિપ્ટ ક્યાં ચાલે છે તે જણાવો: Python, Node કે ટર્મિનલમાં "iPhone પર Cove માટે સ્ક્રિપ્ટ".
- તેને Cancel (Python માં `None`, Node માં `null`) અને તમે સુધારી શકો તેવી ભૂલો, જેમ કે `permission-denied`, હેન્ડલ કરવાનું કહો.
- એપ ખુલ્લી રાખીને નવી સ્ક્રિપ્ટને Cove માં એકવાર ચલાવો, જેથી iOS પરવાનગીઓ માટે પૂછી શકે.
- જો કોઈ નામ અસ્તિત્વમાં ન હોય, તો સ્ક્રિપ્ટ ભૂલ સાથે બંધ થઈ જાય છે. સહાયકને `INDEX.md` માં નામ તપાસવાનું કહો.

## દરેક ફાઇલ

| ફાઇલ | તે શું છે |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI ટૂલ્સ માટે Cove ના વેબ પેજીસ અને દસ્તાવેજોની યાદી. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ફક્ત દસ્તાવેજીકરણ પેજીસની યાદી. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | એક જ Markdown ફાઇલમાં આખું દસ્તાવેજીકરણ. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill, અનઝિપ કરવા માટેના ફોલ્ડર તરીકે. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill ની માર્ગદર્શિકા, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) અને `references/<namespace>.md` સાથે. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | પ્રોજેક્ટની `AGENTS.md` માટેની નોંધ. |

આ દસ્તાવેજોનું દરેક પેજ સાદા Markdown માં પણ ઉપલબ્ધ છે, તેના સરનામાના છેલ્લા સ્લેશને બદલે `.md` મૂકીને, જેમ કે [docs/getting-started.md](https://coveide.app/docs/getting-started.md). શરૂઆતનું પેજ [docs/index.md](https://coveide.app/docs/index.md) છે.
