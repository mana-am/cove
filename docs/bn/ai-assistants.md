# AI অ্যাসিস্ট্যান্টের সাথে ব্যবহার

ChatGPT, Claude, Codex, Cursor এবং GitHub Copilot-এর মতো AI অ্যাসিস্ট্যান্টগুলো Cove SDK সম্পর্কে জানলে আপনার জন্য Cove স্ক্রিপ্ট লিখে দিতে পারে। তাদের যা প্রয়োজন Cove তা প্রকাশ করে: একটি স্কিল, আপনার প্রজেক্টের জন্য একটি সংক্ষিপ্ত নোট এবং এক ফাইলে পুরো ডকুমেন্টেশন।

## সবচেয়ে দ্রুত উপায়: একটি লিংক

যেকোনো চ্যাট অ্যাসিস্ট্যান্টে, পুরো ডকুমেন্টেশনের লিংক দিয়ে আপনার অনুরোধ শুরু করুন:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

অ্যাসিস্ট্যান্ট যদি লিংক খুলতে না পারে, তবে ফাইলটি ডাউনলোড করে চ্যাটে অ্যাটাচ করে দিন।

## Cove-এর ভেতরে: একটি কমান্ড

Cove-এ আপনার প্রজেক্টটি খুলুন এবং Help মেনু বা Command Palette (Cove-এর সব কমান্ডের সার্চযোগ্য তালিকা; কীবোর্ডে ⇧⌘P) থেকে **Cove SDK: Add Instructions for AI to This Project** চালান। এটি প্রজেক্টের `AGENTS.md`-তে একটি Cove SDK সেকশন যোগ করে এবং `.agents/skills/` ও `.claude/skills/`-এ `cove-sdk` স্কিলটি (লিংক হিসেবে নয়, কপি হিসেবে) যোগ করে।

ফাইলগুলো iCloud Drive বা Git-এর মাধ্যমে প্রজেক্টের সাথেই থাকে, তাই আপনার কম্পিউটারের AI টুল সেগুলো খুঁজে পায় এবং এর লেখা স্ক্রিপ্টগুলো Cove-এ চলে।

Cove AI, অর্থাৎ আপনার API key ব্যবহার করা Cove-এর নিজস্ব চ্যাট আগে থেকেই SDK সম্পর্কে জানে এবং প্রয়োজন অনুযায়ী সঠিক মেথড প্যারামিটার ও উদাহরণ দেখে নিতে পারে। এর জন্য আলাদা কিছু সেট আপ করার দরকার নেই।

Cove-এর সাইডবারে ওপেন-সোর্স **Cline** এজেন্টের একটি নিজস্ব API key ব্যবহারের বিল্ডও রয়েছে। আপনার প্রজেক্টে ওপরের কমান্ডটি চালান যাতে Cline-ও `AGENTS.md` এবং `cove-sdk` স্কিলটি পড়তে পারে।

## নিজে হাতে: স্কিল

স্কিল হলো নির্দেশাবলীর একটি ফোল্ডার, কোনো কাজের প্রয়োজন হলে AI টুল যা পড়ে নেয়। Cove SDK স্কিলে একটি সংক্ষিপ্ত গাইড (`SKILL.md`), প্রতিটি মেথডের তালিকা (`INDEX.md`) এবং সম্পূর্ণ রেফারেন্স (`references/`) রয়েছে।

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ডাউনলোড করে আনজিপ করুন। আপনি `cove-sdk` নামে একটি ফোল্ডার পাবেন।
2. আপনার টুল যেখানে স্কিল খোঁজে সেখানে ফোল্ডারটি রাখুন। Claude Code: আপনার প্রজেক্টে `.claude/skills/cove-sdk`, অথবা সব প্রজেক্টের জন্য `~/.claude/skills/cove-sdk`। Codex: আপনার প্রজেক্টে `.agents/skills/cove-sdk`, অথবা `~/.agents/skills/cove-sdk`।
3. আপনি কী চান তা বলুন, যেমন "ছবি থেকে লেখা পড়ার জন্য একটি Cove স্ক্রিপ্ট"। কাজটি Cove নিয়ে হলে টুল নিজে থেকেই স্কিলটি খুলে নেবে।

Cursor, GitHub Copilot এবং যেসব টুল স্কিল পড়ে না, সেগুলো নিচের নোটটি ব্যবহার করে।

## যেকোনো টুল: AGENTS.md নোট

অনেক AI টুল আপনার প্রজেক্টের একদম ওপরে থাকা `AGENTS.md` নামের একটি ফাইল পড়ে। এতে [Cove SDK নোট](https://coveide.app/docs/skill/AGENTS.md) কপি করে রাখুন। এটি সংক্ষিপ্ত: Python, Node এবং টার্মিনালের নিয়ম, এরর, পারমিশন, ফাইল এবং প্রতিটি মেথড কোথায় পাওয়া যাবে তার বিবরণ।

একই লেখা `CLAUDE.md` (Claude Code) এবং `.github/copilot-instructions.md` (GitHub Copilot)-এও কাজ করে।

## ভালো ফলাফলের জন্য টিপস

- স্ক্রিপ্টটি কোথায় চলবে তা উল্লেখ করুন: "iPhone-এ Cove-এর জন্য একটি স্ক্রিপ্ট", Python, Node বা টার্মিনালে।
- Cancel (Python-এ `None`, Node-এ `null`) এবং ঠিক করা যায় এমন এরর, যেমন `permission-denied`, হ্যান্ডেল করতে বলুন।
- অ্যাপটি খোলা রেখে Cove-এ নতুন স্ক্রিপ্টটি একবার চালান, যাতে iOS পারমিশন চাইতে পারে।
- কোনো নাম না থাকলে, স্ক্রিপ্টটি এরর দিয়ে থেমে যায়। অ্যাসিস্ট্যান্টকে `INDEX.md`-তে নামটি যাচাই করতে বলুন।

## প্রতিটি ফাইল

| ফাইল | এটি কী |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI টুলের জন্য Cove-এর ওয়েব পেজ ও ডকসের তালিকা। |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | শুধুমাত্র ডকুমেন্টেশন পেজগুলোর তালিকা। |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | এক Markdown ফাইলে পুরো ডকুমেন্টেশন। |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | আনজিপ করার জন্য ফোল্ডার হিসেবে স্কিল। |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | স্কিলের গাইড, সাথে [INDEX.md](https://coveide.app/docs/skill/INDEX.md) এবং `references/<namespace>.md`। |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | প্রজেক্টের `AGENTS.md`-এর জন্য নোট। |

এই ডকসের প্রতিটি পেজই সাধারণ Markdown আকারে পাওয়া যায়, ঠিকানার শেষ স্ল্যাশের জায়গায় `.md` বসালে, যেমন [docs/getting-started.md](https://coveide.app/docs/getting-started.md)। শুরুর পেজটি হলো [docs/index.md](https://coveide.app/docs/index.md)।
