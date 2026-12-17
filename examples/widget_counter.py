# A home screen widget with a button: run this once, then add the "Cove Script" widget and
# choose "cove-example-counter". Its +1 button runs this same script without opening Cove.
# Asks for no permission.
import json
import os
from datetime import datetime

import cove

HERE = os.path.abspath(__file__)
STATE = os.path.join(os.path.dirname(HERE), "widget_counter.json")

try:
    with open(STATE) as file:
        count = json.load(file)["count"]
except (OSError, ValueError, KeyError):
    count = 0

started_by_button = cove.context.get("source") == "widget"
if started_by_button:
    count += 1
    with open(STATE, "w") as file:
        json.dump({"count": count}, file)

cove.extension.widget.set(id="cove-example-counter", spec={
    "background": ["#FFF4E0", "#FFE0B8"],
    "content": {"type": "vstack", "spacing": 6, "children": [
        {"type": "symbol", "name": "hand.tap.fill", "size": 22, "color": "orange"},
        {"type": "text", "text": str(count), "size": 40, "weight": "bold", "design": "rounded"},
        {"type": "text", "text": f"Last tap {datetime.now():%H:%M}" if count else "Tap +1", "size": 12, "color": "secondary"},
        {"type": "button", "script": HERE, "title": "+1"},
    ]},
})

if not started_by_button:
    print(f"The widget shows {count}.")
    print('Touch and hold the Home Screen › Edit › Add Widget › Cove › "Cove Script", then')
    print('touch and hold the widget › Edit Widget and choose "cove-example-counter".')
