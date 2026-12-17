# A Pythonista script in Cove: check off one of your reminders, or add one due tomorrow,
# using Pythonista's reminders, dialogs and console modules.
# Asks for: access to your reminders (the first time).

# These two lines turn Pythonista's modules on for this script. After running
# `python3 -m cove.pythonista` once in the terminal, Pythonista scripts need neither.
import cove.pythonista
cove.pythonista.activate()

import datetime

import console
import dialogs
import reminders

try:
    todo = reminders.get_reminders(completed=False)
except Exception as error:
    print(f"Cove may not use your reminders ({error}). Allow it in Settings › Apps › Cove › Reminders.")
    raise SystemExit

items = [{"title": "Add a reminder…"}] + [{"title": r.title, "reminder": r} for r in todo]
picked = dialogs.list_dialog("Check one off", items)
if picked is None:
    print("Nothing changed.")
elif "reminder" in picked:
    reminder = picked["reminder"]
    reminder.completed = True
    reminder.save()
    console.hud_alert(f"Done: {reminder.title}")
else:
    try:
        title = console.input_alert("Remind me tomorrow to…", "", "Try Cove's Pythonista modules")
    except KeyboardInterrupt:  # Cancel, as in Pythonista
        print("Nothing added.")
        raise SystemExit
    reminder = reminders.Reminder()
    reminder.title = title
    reminder.due_date = datetime.datetime.now().replace(second=0, microsecond=0) + datetime.timedelta(days=1)
    reminder.save()
    print(f"Added \"{reminder.title}\" to {reminder.calendar.title}, due {reminder.due_date:%a %H:%M}.")
