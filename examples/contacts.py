# Contacts: counts your contacts, finds one by name and offers to write them a message.
# Asks for: access to your contacts (the first time). Nothing is changed or sent without you.
import sys

import cove

if not cove.pim.contacts.request_access():
    print("Cove may not use your contacts. Allow it in Settings › Apps › Cove › Contacts.")
    sys.exit(0)

everyone = cove.pim.contacts.get_contacts()
print(f"You have {len(everyone)} contacts.")

name = cove.ui.prompt(title="Find a contact", fields=[{"placeholder": "Name, email or phone"}])
if not name:
    sys.exit(0)
found = cove.pim.contacts.get_contacts(query=name, limit=5)
if not found:
    print(f"No contact matches \"{name}\".")
    sys.exit(0)

for contact in found:
    phones = ", ".join(phone["value"] for phone in contact["phones"]) or "no phone"
    print(f"{contact['name']}: {phones}")

first = found[0]
if first["phones"]:
    choice = cove.ui.alert(title=first["name"], message="Write them a message?", actions=["Write", {"title": "Not now", "style": "cancel"}])
    if choice == 0:
        try:
            outcome = cove.communication.sms.compose(to=[first["phones"][0]["value"]], body="Hi! Sent from a Cove script.")
            print("Message:", outcome)
        except cove.CoveError as error:
            if error.code != "capability-unavailable":
                raise
            print("This device cannot send messages.")
