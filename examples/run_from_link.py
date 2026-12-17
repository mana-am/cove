# Run from a link or from Spotlight: run it by hand to get a cove:// link to this script (copied)
# and a Spotlight entry that opens it. Started that way, it shows how in cove.context.
# Asks for no permission. Cove asks once whether a link may run this script.
import json
import os
import sys
from urllib.parse import quote

import cove

if cove.context:
    # Started by a link, a notification, a widget...: cove.context says which, and what came along.
    print("Started from:", cove.context.get("source"))
    print(json.dumps(cove.context, indent=2))
    print("Arguments:", sys.argv[1:])
    sys.exit(0)

# Links name scripts relative to Cove's folder (Documents), or with a full path.
script = os.path.abspath(__file__).split("/Documents/", 1)[-1]
link = f"cove://run?script={quote(script)}&arg=hello&input={quote('Sent by a link')}"

try:
    cove.extension.spotlight.index_item(
        id="cove-example-link",
        title="Cove example: run from a link",
        description="Runs run_from_link.py in Cove",
        keywords=["cove", "script", "example"],
        url=link,
    )
except cove.CoveError as error:
    print(f"Spotlight did not take the item ({error}); the link still works.")
cove.copy(text=link)
print("Link (copied):", link)
print("Paste it in Safari or Notes and tap it, or swipe down on the Home Screen and")
print("search for \"Cove example\". Either way this script runs again and shows cove.context.")
