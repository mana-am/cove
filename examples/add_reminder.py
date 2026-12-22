# Add a reminder: asks what to remember and adds it to the Reminders app, due in one hour
# (the Reminders app alerts you then).
# Asks for: access to your reminders (the first time).
import sys
from datetime import datetime, timedelta

import cove

if not cove.pim.reminders.request_access():
    print("Cove may not use your reminders. Allow it in Settings › Apps › Cove › Reminders.")
    sys.exit(0)

title = cove.ui.prompt(title="Remind me to…", fields=[{"placeholder": "Call Mum", "text": "Try the Cove SDK"}])
if not title:
    print("Nothing added.")
    sys.exit(0)

due = (datetime.now() + timedelta(hours=1)).isoformat(timespec="minutes")
reminder = cove.pim.reminders.create_reminder(title=title, due_date=due, notes="Added by a Cove example")
when = datetime.fromisoformat(reminder["dueDate"]).astimezone()  # Cove answers in UTC; show local time
print(f"Added \"{reminder['title']}\" to {reminder['list']}, due {when:%H:%M}.")
