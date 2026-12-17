# Notifications: a reminder in one minute with two buttons. Tapping the notification or a
# button runs this same script again, which finds out what was tapped in cove.context.
# Asks for: permission to show notifications (the first time).
import os
import sys

import cove

HERE = os.path.abspath(__file__)

if cove.context.get("source") == "notification":
    # Started by a tap: cove.context says which notification and which button.
    tapped = cove.context["notification"]["action"]
    if tapped == "later":
        cove.notify(title="Stretch your legs", body="Here it is again, five minutes later.", delay=300,
                    id="cove-example-stretch", run={"script": HERE})
        print("Asked again in five minutes.")
    else:
        print("You tapped:", "Done" if tapped == "done" else "the notification")
        cove.speak(text="Well done!")
    sys.exit(0)

status = cove.extension.notification.get_status()
if status == "denied":
    print("Notifications are off for Cove. Turn them on in Settings › Apps › Cove › Notifications.")
    sys.exit(0)

cove.notify(
    title="Stretch your legs",
    body="A reminder from a Cove example. Touch and hold for the buttons.",
    delay=60,
    id="cove-example-stretch",
    actions=[
        {"id": "done", "title": "Done", "foreground": True},
        {"id": "later", "title": "In 5 minutes", "foreground": True},
    ],
    run={"script": HERE},
)
pending = cove.extension.notification.get_pending()
print(f"The notification comes in one minute ({len(pending)} waiting from your scripts).")
print("Lock the screen or switch apps to see it, then tap it or one of its buttons.")
