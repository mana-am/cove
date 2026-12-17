# Save the Safari page you are on as a Markdown file, from Cove's Safari extension.
# Move this "Safari Scripts" folder to the top of Cove's folder. In Safari, open the page menu (aA or the
# puzzle piece), tap Cove and pick this script: Cove opens, saves the page in "Web Clips" and sends a note back
# that Safari shows when you return. Asks for no permission. Run by hand, it says how to use it.
import os
import re
from datetime import datetime

import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Run me from Safari: page menu › Cove › page_to_markdown.py.")
    print("This file must be in a folder named \"Safari Scripts\" at the top of Cove's folder.")
    raise SystemExit(0)

# Cove's folder is the one above "Safari Scripts".
documents = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
clips = os.path.join(documents, "Web Clips")
os.makedirs(clips, exist_ok=True)

title = page["title"].strip() or page["url"]
name = re.sub(r"[^\w\- ]+", "", title)[:60].strip() or "page"
path = os.path.join(clips, f"{name} {datetime.now():%Y-%m-%d %H.%M}.md")

lines = [f"# {title}", "", f"<{page['url']}>", ""]
if page["selection"]:
    # What you selected, as a quote, above the page's text.
    lines += ["> " + line for line in page["selection"].splitlines()] + [""]
lines += [line.strip() for line in page["text"].splitlines() if line.strip()]
if page["truncated"]:
    lines += ["", "(The page was longer; Cove got its first megabyte.)"]
with open(path, "w") as file:
    file.write("\n".join(lines) + "\n")

note = f"Saved in Web Clips: {os.path.basename(path)}"
print(note)
print(f"{len(page['text'].split())} words from {page['url']}")
# Back in Safari, the page shows this for five seconds; the extension's menu keeps it under "Last result".
cove.extension.safari.set_result(value=note, js="""
const note = document.createElement('div');
note.textContent = '✓ ' + result;
note.style.cssText = 'position:fixed;left:12px;right:12px;bottom:16px;z-index:2147483647;padding:12px 16px;' +
  'border-radius:14px;background:rgba(28,28,30,.92);color:#fff;font:15px -apple-system,sans-serif';
document.body.append(note);
setTimeout(() => note.remove(), 5000);
""")
