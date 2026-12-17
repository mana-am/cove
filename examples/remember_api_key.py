# Remember my API key: keeps a secret in the Keychain instead of in your code, and counts
# your runs in iCloud key-value storage, which syncs to your other devices.
# Asks for no permission (iCloud uses the account in Settings, if any).
import cove

KEY = "cove-example-api-key"

saved = cove.data.keychain.get(key=KEY)
if saved:
    choice = cove.ui.alert(title="You saved an API key", message=f"It ends in …{saved[-4:]}.",
                           actions=["Keep it", {"title": "Forget it", "style": "destructive"}])
    if choice == 1:
        cove.data.keychain.remove(key=KEY)
        print("Forgotten. Run me again to save a new one.")
    else:
        print(f"Using the saved key …{saved[-4:]}")
else:
    key = cove.ui.prompt(title="Your API key", message="It goes into the Keychain, not into your code.",
                         fields=[{"placeholder": "sk-…", "secure": True}])
    if key:
        cove.data.keychain.set(key=KEY, value=key)
        print("Saved in the Keychain. Read it in any script with cove.data.keychain.get(key=...).")

# iCloud key-value storage keeps small values in step on all your devices.
try:
    runs = (cove.data.icloud.kv.get(key="cove-example-runs") or 0) + 1
    cove.data.icloud.kv.set(key="cove-example-runs", value=runs)
    print(f"You have run this example {runs} times, counted on all your devices.")
except cove.CoveError as error:
    if error.code != "capability-unavailable":
        raise
    print(f"iCloud key-value storage is not available here: {error}")
