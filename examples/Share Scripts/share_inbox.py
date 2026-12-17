# Collect what you share from other apps in one place, from Cove's share extension.
# Move this "Share Scripts" folder to the top of Cove's folder. In any app, tap Share, choose Cove (under More the
# first time), pick this script, then open Cove: it adds the text, links, pictures and files to
# "Share Inbox/Share Inbox.md". Asks for no permission. Run by hand, it says how to use it.
import os
import shutil
from datetime import datetime

import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share something to Cove and pick share_inbox.py.")
    print("This file must be in a folder named \"Share Scripts\" at the top of Cove's folder.")
    raise SystemExit(0)

# Cove's folder is the one above "Share Scripts".
documents = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
inbox = os.path.join(documents, "Share Inbox")
os.makedirs(inbox, exist_ok=True)

lines = [f"## {datetime.now():%Y-%m-%d %H:%M}", ""]
for item in items:
    if item["type"] == "text":
        lines += ["> " + line for line in item["text"].splitlines()] + [""]
        print("text:", item["text"][:60])
    elif item["type"] == "url":
        lines.append(f"- [{item.get('title') or item['url']}]({item['url']})")
        print("link:", item["url"])
    else:
        # Pictures and files arrive in ~/Cove SDK/Shared; keep a copy next to the notes.
        target = os.path.join(inbox, os.path.basename(item["path"]))
        shutil.copy(item["path"], target)
        size = os.path.getsize(target)
        mark = "!" if item["type"] == "image" else ""
        lines.append(f"- {mark}[{item['name']}](<{os.path.basename(target)}>)")
        print(f"{item['type']}: {item['name']} ({size / 1024:.0f} KB)")
lines.append("")

with open(os.path.join(inbox, "Share Inbox.md"), "a") as file:
    file.write("\n".join(lines) + "\n")
print(f"Added {len(items)} item(s) to Share Inbox/Share Inbox.md")
cove.ui.toast(text=f"Added {len(items)} to Share Inbox", style="success")
