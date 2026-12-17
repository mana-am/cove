# A Pythonista script in Cove: a tip calculator with a form, a list, an alert and the clipboard,
# using Pythonista's console, dialogs and clipboard modules.
# Asks for no permission.

# These two lines turn Pythonista's modules on for this script. After running
# `python3 -m cove.pythonista` once in the terminal, Pythonista scripts need neither.
import cove.pythonista
cove.pythonista.activate()

from cove.pythonista import clipboard
import console
import dialogs

form = dialogs.form_dialog("Tip calculator", [
    {"type": "number", "key": "bill", "title": "Bill", "value": "42.50"},
    {"type": "switch", "key": "split", "title": "Split between two", "value": False},
])
if form is None:
    print("Cancelled.")
    raise SystemExit

try:
    bill = float(form["bill"].replace(",", "."))
except ValueError:
    console.hud_alert("That is not a number", "error")
    raise SystemExit

tip = dialogs.list_dialog("Tip", ["10%", "15%", "20%"])
if tip is None:
    print("No tip chosen.")
    raise SystemExit

total = bill * (1 + int(tip.rstrip("%")) / 100)
if form["split"]:
    total /= 2
text = f"{total:.2f}" + (" each" if form["split"] else "")
print(f"Bill {bill:.2f} with a {tip} tip: {text}")

# Pythonista's alerts stop the script when you tap Cancel; this one has no Cancel button.
if console.alert("Total", text, "Copy", "Done", hide_cancel_button=True) == 1:
    clipboard.set(f"{total:.2f}")
    console.hud_alert("Copied")
