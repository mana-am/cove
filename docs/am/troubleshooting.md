# የሆነ ችግር ሲፈጠር

ያዩትን መልእክት ከታች ያግኙ። እያንዳንዱ ክፍል በቀላል ቃላት ምን ማለት እንደሆነ እና ስለእሱ ምን ማድረግ እንዳለበት ይናገራል።

## ስህተቶች በአጭሩ

አንድ ጥሪ ሳይሰራ ሲቀር፣ ስክሪፕትዎ አጭር ኮድ ባለው ስህተት ይቆማል። Python እና Node `CoveError` ያሳያሉ፣ እና ተርሚናሉ `cove: <code>: <message>` ያትማል።

| ኮድ | ምን ማለት ነው | ምን ማድረግ አለብዎት |
| --- | --- | --- |
| `permission-denied` | እርስዎ (ወይም ስክሪፕቱን የሚጠቀመው ሰው) ለፈቃድ አይ ብለዋል። | በSettings › Apps › Cove ውስጥ ያብሩት። [ተጨማሪ](#permission-denied) |
| `needs-foreground` | ዘዴው በስክሪኑ ላይ የሆነ ነገር ያሳያል፣ ነገር ግን Cove ክፍት አይደለም። | Coveን ይክፈቱ እና እዚያ ያሂዱት። [ተጨማሪ](#needs-foreground) |
| `capability-unavailable` | ይህ መሣሪያ ወይም የiOS ስሪት ሊያደርገው አይችልም። | በ`cove methods` ያረጋግጡ። [ተጨማሪ](#capability-unavailable) |
| `timeout` | በጣም ረጅም ጊዜ ወስዷል፣ ስለዚህ Cove አቁሞታል። | እንደገና ይሞክሩ፣ ወይም ተጨማሪ ጊዜ ይስጡት። [ተጨማሪ](#timeout) |
| `invalid-input` | የሰጡት እሴት ጠፍቷል፣ በስህተት ተጽፏል ወይም የተሳሳተ ዓይነት ነው። | በማጣቀሻው ውስጥ ካለው የዘዴው ገጽ ጋር ያወዳድሩ። [ተጨማሪ](#invalid-input) |
| `busy` | አሁን ሌላ ነገር እየተጠቀመበት ነው። | ትንሽ ይጠብቁ እና እንደገና ይሞክሩ። |
| `cancelled` | ፕሮግራሙ ጥሪውን አቁሟል፡ Ctrl+C፣ ወይም መጀመሪያ አልቋል። | በNode ውስጥ እያንዳንዱን ጥሪ `await` ያድርጉ። |
| `unknown-method` | ይህ Cove ያ ዘዴ የለውም። | አጻጻፉን ያረጋግጡ፣ ወይም Coveን ያዘምኑ። |
| `native-error` | iOS ችግር ሪፖርት አድርጓል። | መልእክቱን ያንብቡ፡ iOS ምን እንዳለ ይናገራል። |
| `needs-app` | ስክሪፕቱ ከCove ውጭ ይሰራል። | በCove ውስጥ ያሂዱት። [ተጨማሪ](#needs-app) |

በመገናኛ ሳጥን ወይም በመራጭ ውስጥ Cancelን መንካት ስህተት አይደለም። ጥሪው በPython ውስጥ `None` እና በNode ውስጥ `null` ይመልሳል፣ ስለዚህ ያረጋግጡ።

<a id="permission-denied"></a>

## `permission-denied`፡ አይ ብለዋል

Cove የግል ነገሮችን (የእርስዎን የቀን መቁጠሪያዎች፣ አስታዋሾች፣ እውቂያዎች፣ ፎቶዎች፣ አካባቢ፣ ካሜራ፣ ማይክሮፎን እና የመሳሰሉትን) ከመጠቀሙ በፊት iOS አንድ ጊዜ ይጠይቃል። Don't Allowን ከነኩ፣ እያንዳንዱ ቀጣይ ጥሪ በ`permission-denied` ይከሽፋል፣ እና iOS እንደገና አይጠይቅም።

ለመፍታት፣ የSettings መተግበሪያን ይክፈቱ፣ ወደ **Apps › Cove** ይሂዱ እና ፈቃዱን ያብሩ። ከዚያ ስክሪፕቱን እንደገና ያሂዱ።

> ፈቃድ የሚጠየቀው Cove በስክሪኑ ላይ ክፍት እያለ ብቻ ነው። አዲስ ስክሪፕት ከዊጀት ወይም ከShortcuts ከማስጀመርዎ በፊት በCove ውስጥ አንድ ጊዜ ያሂዱት እና ጥያቄዎቹን ይመልሱ።

<a id="terminal-approval"></a>

## ተርሚናሉ "Allow terminal programs to use …?" ብሎ ይጠይቃል

እርስዎ የጫኗቸውን ፕሮግራሞች ጨምሮ ማንኛውም የLinux ፕሮግራም በCove ተርሚናል ውስጥ መስራት ይችላል። ስለዚህ የሆነ የተርሚናል ፕሮግራም ለመጀመሪያ ጊዜ አንድ ዓይነት የግል ውሂብ (ለምሳሌ የቀን መቁጠሪያዎን) በ`cove call` ሲያነብ Cove አንድ ጊዜ ይጠይቅዎታል። መልስዎ ለዚያ የውሂብ ዓይነት ይቀመጣል።

- በCove ውስጥ ያሉ የPython እና የNode ስክሪፕቶች (`python3`፣ `node`፣ የRun አዝራር) አይጠይቁም። ሌሎች የተርሚናል ፕሮግራሞች ብቻ ናቸው የሚጠይቁት።
- መልሶችዎን ይመልከቱ፡ `cove call app.terminalAccess.list`።
- ሃሳብዎን ይቀይሩ፡ `cove call app.terminalAccess.reset` እያንዳንዱን መልስ ይረሳል፣ ስለዚህ በሚቀጥለው ጊዜ እንደገና ይጠየቃሉ። `cove call app.terminalAccess.reset '{"kind":"calendar"}'` አንዱን ብቻ ይረሳል።

አይ ካሉ፣ ጥሪው በ`permission-denied` ይከሽፋል።

<a id="needs-foreground"></a>

## `needs-foreground`፡ Cove በስክሪኑ ላይ አይደለም

አንዳንድ ዘዴዎች የሆነ ነገር ያሳያሉ፡ ማንቂያዎች፣ ዝርዝሮች፣ መራጮች፣ ካሜራ፣ የማጋሪያ ሉህ። አንዳንዶች በሌሎች ምክንያቶች Coveን በስክሪኑ ላይ ይፈልጋሉ፣ ለምሳሌ የአሁኑን አካባቢዎን ወይም ክሊፕቦርዱን ማንበብ። የሚሰሩት Cove ክፍት እያለ ብቻ ነው።

ከዊጀት አዝራር፣ ከዊጀት ማደሻ ስክሪፕት ወይም Coveን ከማይከፍት የShortcuts እርምጃ የተጀመሩ ስክሪፕቶች ያለ መስኮት ይሰራሉ። እዚያ እነዚህ ዘዴዎች በ`needs-foreground` ይከሽፋሉ።

- በምትኩ ስክሪፕቱን በCove ውስጥ በ▶ ወይም በተርሚናሉ ውስጥ ያሂዱት።
- በShortcuts ውስጥ **Run Command in Cove**ን ይጠቀሙ፡ መጀመሪያ Coveን ይከፍታል።
- ወይም መጀመሪያ ያረጋግጡ እና እንደ ማሳወቂያ ያለ ጸጥ ያለ ነገር ያድርጉ። `app.capabilities.get` አሁን ምን እንደሚሰራ ይነግርዎታል። [ፊት ለፊት እና ዳራ](concepts.md#foreground-and-background)ን ይመልከቱ።

<a id="capability-unavailable"></a>

## `capability-unavailable`፡ ይህ መሣሪያ ሊያደርገው አይችልም

ዘዴው አለ፣ ነገር ግን ይህ መሣሪያ ወይም ይህ የiOS ስሪት ሊያደርገው አይችልም። የተለመዱ ምክንያቶች፡

- መሣሪያው ሃርድዌሩ የለውም፡ iPad የNFC መለያዎችን ማንበብ ወይም የሃፕቲክ ቅጦችን ማጫወት አይችልም፣ እና ሲሙሌተሩ ካሜራ የለውም።
- iOS በጣም የቆየ ነው፡ በመሣሪያ ላይ AI (`ai.local`)፣ ትርጉም (`ai.translate`) እና ማንቂያዎች (`pim.alarm`) iOS 26 ወይም ከዚያ በላይ ያስፈልጋቸዋል።
- ቅንብር ጠፍቷል፡ በመሣሪያ ላይ AI በSettings ውስጥ Apple Intelligence እንዲበራ ይፈልጋል።
- ኢንተርኔት የለም፡ የአየር ሁኔታ እና ካርታዎች ያስፈልጋቸዋል።

እያንዳንዱን ዘዴ እና አሁን በዚህ መሣሪያ ላይ ይሰራ እንደሆነ ለማየት በተርሚናሉ ውስጥ `cove methods` ብለው ይተይቡ። በስክሪፕት ውስጥ `app.capabilities.get` ተመሳሳይ ዝርዝር ከምክንያቱ ጋር ይሰጣል። [ምሳሌዎቹ](examples.md) የጎደለውን ባህሪ በአጭር መልእክት ይዘሉታል፣ ስለዚህ እንዴት እንደሚያደርጉት መቅዳት ይችላሉ።

<a id="timeout"></a>

## `timeout`፡ በጣም ረጅም ጊዜ ወስዷል

አንድ ስክሪፕት ለዘላለም እንዳይጠብቅ እያንዳንዱ ዘዴ የጊዜ ገደብ አለው። ማንቂያዎች እና መራጮች እስከ አስር ደቂቃዎች ይጠብቁዎታል፤ አብዛኛዎቹ ሌሎች ጥሪዎች 30 ሰከንዶች። በማጣቀሻው ውስጥ ያለው የእያንዳንዱ ዘዴ ገጽ ገደቡን ይናገራል።

- እንደገና ይሞክሩ፡ ቀርፋፋ አውታረ መረብ ወይም ስራ የበዛበት መሣሪያ ብዙ ጊዜ ምክንያቱ ነው።
- ድረ-ገጾች (`web.getHTML`፣ `web.evaluate`፣ `web.screenshot`)፣ `shortcuts.run` እና የiCloud ውርዶች `timeout` መለኪያ ይወስዳሉ፡ ተጨማሪ ሰከንዶች ይስጧቸው።

<a id="invalid-input"></a>

## `invalid-input`፡ እሴቱ የተሳሳተ ነው

አንድ መለኪያ ጠፍቷል፣ በስህተት ተጽፏል ወይም የተሳሳተ ዓይነት ነው (ቁጥር መሆን በሚገባው ቦታ ጽሑፍ)። መጀመሪያ እነዚህን ያረጋግጡ፡

- ስሞች፡ Python የግርጌ ሰረዞችን (`start_date`) ይጠቀማል፣ Node በአንድ ነገር ውስጥ camelCase (`{ startDate }`) ይጠቀማል፣ እና ተርሚናሉ ከNode ጋር ተመሳሳይ ስሞችን በJSON ውስጥ ይጠቀማል።
- ቀኖች እንደ `2026-12-15` ወይም `2026-12-15T09:30` ያሉ ጽሑፎች ናቸው።
- በተርሚናሉ ውስጥ JSONን በነጠላ ትምህርተ ጥቅስ ውስጥ ያስቀምጡ፡ `cove call ui.toast '{"text":"Hi"}'`።

የስህተት መልእክቱ መለኪያውን ይሰይማል። በ[ማጣቀሻው](reference/index.md) ውስጥ ያለው የእያንዳንዱ ዘዴ ገጽ መለኪያዎቹን ይዘረዝራል።

## ማሳወቂያዎች አይታዩም

- ማሳወቂያዎች ለCove ጠፍተው ሊሆኑ ይችላሉ። Settings › Apps › Cove › Notificationsን ያረጋግጡ፣ ወይም `cove call extension.notification.getStatus`ን ያሂዱ።
- እንደ Do Not Disturb ወይም Sleep ያለ Focus ሊደብቃቸው ይችላል።
- `delay` ወይም `date` ያለው ማሳወቂያ በኋላ ይመጣል። `extension.notification.getPending` ገና የሚጠብቁትን ይዘረዝራል።
- በተመሳሳይ `id` እንደገና መላክ ሌላ ከመጨመር ይልቅ ቀደም ያለውን ይተካል።

<a id="files"></a>

## ፋይሎቼ የት ናቸው?

SDK ለእርስዎ የሚሠራቸው ፋይሎች፣ ለምሳሌ የመረጧቸው ፎቶዎች፣ ስካኖች፣ ቀረጻዎች እና የድረ-ገጾች ቅጽበታዊ ገጽ እይታዎች፣ በተርሚናሉ መነሻ አቃፊ ውስጥ `Cove SDK` ወደሚባል አቃፊ ይሄዳሉ፡ `~/Cove SDK/Photos`፣ `~/Cove SDK/Scans` እና የመሳሰሉት። ዘዴዎች የእያንዳንዱን ፋይል ሙሉ ዱካ ይመልሳሉ፣ እና ያ ዱካ በPython፣ Node እና ተርሚናል ውስጥ ይሰራል።

የFiles መተግበሪያ ይህንን አቃፊ አያሳይም። ፋይል ለማስቀመጥ፣ ወደ Cove አቃፊ ወይም ወደ አንድ ፕሮጀክት ይውሰዱት፣ ወይም ሰውየው በ`data.fileExport.save` እንዲያስቀምጠው ያድርጉ። ከአሁን በኋላ የማያስፈልጉዎትን ፋይሎች ይሰርዙ።

ለአንድ ዘዴ የፋይል ዱካ ሲሰጡ፣ ሙሉ ዱካ በጣም አስተማማኝ ነው። አንጻራዊ ዱካዎች በ[ፋይሎች እና ዱካዎች](concepts.md#files-and-paths) ውስጥ ተብራርተዋል።

<a id="needs-app"></a>

## `needs-app`፣ ወይም "No module named cove"

የ`cove` ሞጁል የሚሰራው በiPhone እና iPad ላይ በCove ውስጥ ብቻ ነው።

- በኮምፒውተር ላይ ሊሰራ አይችልም፡ የሚያነጋግረው መሣሪያ የለም። ስክሪፕቱን በኮምፒውተሩ ላይ ይጻፉ፣ ከዚያ በCove ውስጥ ያሂዱት።
- `pip install cove` ወይም `npm install cove` አያድርጉ። እነዚያ ተመሳሳይ ስም ያላቸው የሌሎች ሰዎች ፓኬጆች ናቸው። የCove የራሱ ሞጁል ቀድሞውኑ እዚያ አለ።
- በCove ተርሚናል ውስጥ፣ የLinux `node-linux` የለውም (`python3-linux` አለው)። የCoveን `python3` ወይም `node`፣ ወይም ከማንኛውም ሌላ የLinux ፕሮግራም `cove call`ን ይጠቀሙ።

## አሁንም ተቸግረዋል?

- `cove methods` እና `cove call app.capabilities.get`ን ያሂዱ እና ስለዘዴው ምን እንደሚሉ ይመልከቱ።
- የሚዛመደውን [ምሳሌ](examples.md) ይሞክሩ። የሚሰራ ከሆነ፣ ከስክሪፕትዎ ጋር ያወዳድሩት።
- ይጠይቁን፡ [ድጋፍ](https://coveide.app/support/)።
