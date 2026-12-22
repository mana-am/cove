# Cove SDK

በጥቂት የኮድ መስመሮች iPhone ወይም iPadዎ ነገሮችን እንዲያደርግ ያድርጉ፦ በየቀኑ ጠዋት አስታዋሽ፣ አዝራር ያለው ዊጀት፣ በፎቶ ውስጥ ያለ ጽሑፍ። Cove SDK በCove ውስጥ የተካተተ ነው። የሚጫን ምንም ነገር የለም፣ ከመስመር ውጭ ይሰራል፣ እና በPython፣ በNode እና በተርሚናል ውስጥ ተመሳሳይ ነው።

## ምን መስራት ይችላሉ

እያንዳንዳቸው እነዚህ ለመቅዳት ዝግጁ የሆነ ሙሉ ስክሪፕት ያለው አጭር መመሪያ ነው።

- **[አዝራር ያለው ዊጀት](guides/water-widget.md)**፦ Coveን ሳይከፍቱ ከመነሻ ማያ ገጽዎ ላይ የውሃ ብርጭቆዎችን ይቁጠሩ።
- **[ቀንዎ በአንድ ማሳወቂያ](guides/morning-agenda.md)**፦ የዛሬው የቀን መቁጠሪያ ክስተቶች፣ በየቀኑ ጠዋት።
- **[ከፎቶ ጽሑፍ ማውጣት](guides/photo-ocr.md)**፦ ፎቶ ይምረጡ እና በውስጡ ያለውን ጽሑፍ ይቅዱ።
- **[የቀዱትን ማጠቃለል](guides/summarize-clipboard.md)**፦ የApple በመሣሪያ ላይ ያለ AI፣ ነጻ እና ግላዊ።
- **[ድረ-ገጽን ማስቀመጥ](guides/save-web-page.md)**፦ ማንኛውንም ጽሑፍ እንደ ንጹህ Markdown ያስቀምጡ።
- **[Safari እና የማጋሪያ ገጽ](guides/safari-and-share.md)**፦ በSafari ውስጥ የተጠቃሚ ስክሪፕቶችን ያሂዱ እና ገጾችን፣ ጽሑፍን ወይም ፎቶዎችን ወደ Cove ይላኩ።
- **[ከShortcuts ወይም Siri ማስኬድ](guides/shortcuts.md)**፦ ግብዓት ያስገቡ እና ውጤት መልሰው ያግኙ።
- **[የት ነኝ፣ እና የአየር ሁኔታ](guides/location-weather.md)**፦ አድራሻዎ፣ ትንበያው እና በአቅራቢያ ያለ ቡና።
- **[ዝግጁ የሆኑ ምሳሌዎች](examples.md)**፦ አስቀድመው በመሣሪያዎ ላይ አሉ። አንዱን ይክፈቱ እና Runን ይጫኑ።

## የመጀመሪያው ስክሪፕትዎ

ይህ ከአንድ ደቂቃ ያነሰ ጊዜ ይወስዳል። Coveን ይክፈቱ፣ `hello.py` (ወይም ለNode `hello.mjs`) የሚባል አዲስ ፋይል ይፍጠሩ እና ይህን ይለጥፉ፦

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

በአርታዒው በላይኛው ቀኝ በኩል ▶ (Run)ን ይጫኑ። ለመጀመሪያ ጊዜ፣ iOS Cove ማሳወቂያዎችን መላክ ይችል እንደሆነ ይጠይቃል፦ Allowን መታ ያድርጉ። ማሳወቂያ ይታያል፣ እና መሣሪያዎ ሰላም ይላል።

የSDK ጥሪ ማለት ይህ ብቻ ነው፦ ስም፣ ለምሳሌ `notify`፣ እና ጥቂት እሴቶች፣ ለምሳሌ ርዕሱ። [መጀመር](getting-started.md) አንድ እርምጃ ወደፊት ይሄዳል፣ ከጥያቄ እና መልስ ጋር።

## ምን ማድረግ ይችላል

- ማሳወቂያዎች፣ የመነሻ ማያ ገጽ ዊጀቶች፣ Live Activities እና የSpotlight ፍለጋ።
- የቀን መቁጠሪያዎችዎ፣ አስታዋሾችዎ እና እውቂያዎችዎ፣ አካባቢዎ፣ ካርታዎች፣ ማንቂያዎች እና ሰዓት ቆጣሪዎች፣ የአየር ሁኔታ እና Health።
- ፎቶዎች እና ካሜራው፣ ጽሑፍ እና QR ኮዶችን ማንበብ፣ መናገር እና ማዳመጥ፣ ድምጽ ማጫወት እና መቅዳት።
- ክሊፕቦርዱ፣ ለይለፍ ቃላት እና ቁልፎች Keychain፣ የፋይል መምረጫው እና iCloud Drive።
- ማንቂያዎች፣ ዝርዝሮች፣ የቀን መምረጫዎች፣ የፋይል ቅድመ-ዕይታዎች እና ድረ-ገጾች፣ በማያ ገጽ ላይ።
- Shortcuts እና Siri፣ ስክሪፕቶችዎን የሚያሄዱ አገናኞች፣ እና የApple በመሣሪያ ላይ ያለ AI እና ትርጉም።

ሁሉም ነገር በመሣሪያዎ ላይ ይሰራል። Cove በመካከል ምንም አገልጋይ የለውም፦ የራስዎ ስክሪፕት ወደሆነ ቦታ ካልላካቸው በስተቀር የቀን መቁጠሪያዎ፣ ፎቶዎችዎ እና አካባቢዎ ከiPhone ወይም iPadዎ አይወጡም።

## የሚያዩዋቸው ቃላት

- **Method**፦ SDKው ሊያደርገው የሚችለው አንድ ነገር፣ ለምሳሌ `pim.calendar.getEvents` (የቀን መቁጠሪያ ክስተቶችን ማንበብ)። ከመጨረሻው ነጥብ በፊት ያለው ክፍል ቡድኑ ነው፦ `pim` ለግል ውሂብ፣ `media` ለፎቶዎች እና ድምጽ፣ ወዘተ።
- **Parameter**፦ ለአንድ method የሚሰጡት እሴት፣ ለምሳሌ የማሳወቂያ `title`።
- **Permission**፦ Cove የቀን መቁጠሪያዎን፣ ፎቶዎችዎን፣ አካባቢዎን እና ሌሎች የግል ነገሮችን ከመጠቀሙ በፊት iOS አንድ ጊዜ ይጠይቅዎታል። መልስዎን በኋላ በSettings › Apps › Cove ውስጥ መቀየር ይችላሉ።
- **JSON**፦ ውሂብን እንደ ጽሑፍ ለመጻፍ ቀላል መንገድ፣ ለምሳሌ `{"title": "Hi"}`። ተርሚናሉ ለparameters እና ለውጤቶች ይጠቀምበታል።
- **Promise እና await**፦ በNode ውስጥ፣ ጥሪ Promiseን ይመልሳል፣ ይህም "መልሱ ትንሽ ቆይቶ ይመጣል" ማለት ነው። እሱን ለመጠበቅ ከጥሪው ፊት `await` ይጻፉ።

## ቀጥሎ ወዴት መሄድ አለብዎት

- [መጀመር](getting-started.md)፦ በPython፣ በNode እና በተርሚናል ውስጥ የመጀመሪያ ስክሪፕቶችዎ፣ ደረጃ በደረጃ።
- [ምሳሌዎች](examples.md)፦ ዝግጁ የሆኑ ስክሪፕቶች፣ እያንዳንዱ ምን እንደሚያደርግ እና እንዴት እንደሚከፈት።
- [የሆነ ነገር ሲበላሽ](troubleshooting.md)፦ እያንዳንዱ ስህተት በቀላል ቃላት፣ እና ምን ማድረግ እንዳለበት።
- [ከAI ረዳቶች ጋር መጠቀም](ai-assistants.md)፦ ChatGPT፣ Claude፣ Codex ወይም Cursor የCove ስክሪፕቶችን እንዲጽፉልዎ ያድርጉ።
- [ጽንሰ-ሐሳቦች](concepts.md)፦ ጥሪዎች፣ ፈቃዶች፣ ዳራው እና ፋይሎች እንዴት እንደሚሰሩ።
- [ከScriptable መምጣት](from-scriptable.md)፦ እያንዳንዱ የScriptable API እና በምትኩ በCove ውስጥ ምን መጠቀም እንዳለበት።
- [ከPythonista መምጣት](from-pythonista.md)፦ የPythonista ሞጁሎች በCove ውስጥ፣ ምን እንደሚሰራ እና ምን እንደማይሰራ።
- [የApple የPython ጥቅል (apple_fm_sdk)](apple-foundation-models.md)፦ በመሣሪያ ላይ ላለው ሞዴሉ የApple ኦፊሴላዊ ጥቅል፣ በCove ውስጥ የተካተተ፦ ውይይቶች፣ streaming እና መሳሪያዎች፣ ልክ በMac ላይ ካለው ተመሳሳይ ኮድ ጋር።
- [ማጣቀሻ](reference/index.md)፦ እያንዳንዱ method፣ ከPython፣ Node እና ተርሚናል አጠቃቀም እና ምሳሌ ጋር።

እነዚህን ሰነዶች ከCove ለመክፈት፣ ከHelp ምናሌ **Cove SDK: Open Documentation**ን ያሂዱ፣ ወይም ከCommand Palette (የሁሉም የCove ትዕዛዞች መፈለጊያ ዝርዝር፤ በቁልፍ ሰሌዳ ላይ ⇧⌘P)። በዚህ ድረ-ገጽ ላይ በቋንቋዎ ይከፍታቸዋል። ከመስመር ውጭ ሲሆኑ የእንግሊዝኛ ቅጂ በCove ውስጥ ተካትቷል።
