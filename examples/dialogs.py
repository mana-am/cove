# Dialogs: ask for text, let the user pick from a list and pick a date, then show an alert
# and a short banner (toast). Cancelling any of them gives None, which is not an error.
# Asks for no permission.
import sys
from datetime import date

import cove

name = cove.ui.prompt(title="What's your name?", fields=[{"placeholder": "Your name"}])
if not name:
    print("No name, no problem. Bye!")
    sys.exit(0)

drinks = [
    {"title": "Tea", "subtitle": "Green, black or herbal", "image": "cup.and.saucer.fill"},
    {"title": "Coffee", "subtitle": "Any kind", "image": "mug.fill"},
    {"title": "Water", "subtitle": "Still or sparkling", "image": "drop.fill"},
]
choice = cove.ui.pick_from_list(title=f"What do you drink, {name}?", items=drinks)
drink = drinks[choice]["title"].lower() if choice is not None else "something"

day_off = cove.ui.pick_date(mode="date", title="Your next day off", minimum_date=date.today().isoformat())

message = f"You like {drink}."
if day_off:
    days = (date.fromisoformat(day_off) - date.today()).days
    message += f" Your next day off is in {days} days." if days else " Your day off is today!"

answer = cove.ui.alert(title=f"Hi {name}", message=message, actions=["Nice", {"title": "Close", "style": "cancel"}])
if answer == 0:
    cove.ui.toast(text="Enjoy your day!", style="success")
print(message)
