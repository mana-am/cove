# Text from a photo: pick a photo with the system picker, read its text on the device (OCR)
# and copy the text to the clipboard.
# Asks for no permission: the picker shares only the photo you pick.
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    print("No photo chosen.")
    sys.exit(0)

result = cove.media.scan.text(path=photo["path"])
lines = [line["text"] for line in result["lines"] if line["confidence"] > 0.3]
if not lines:
    print("No text found in that photo.")
    sys.exit(0)

print(f"Found {len(lines)} lines:\n")
print("\n".join(lines))
cove.copy(text="\n".join(lines))
cove.ui.toast(text="Text copied", style="success")
