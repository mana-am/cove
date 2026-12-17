# Where am I: your location, its address, three coffee places nearby (Apple Maps) and the
# weather there when this build of Cove has Apple Weather. Needs the network.
# Asks for: your location while Cove is open (the first time).
import sys

import cove

if not cove.pim.location.request_permission():
    print("Cove may not use your location. Allow it in Settings › Apps › Cove › Location.")
    sys.exit(0)

try:
    here = cove.pim.location.get_current(accuracy="hundredMeters")
except cove.CoveError as error:
    if error.code not in ("needs-foreground", "capability-unavailable", "timeout", "native-error"):
        raise
    print(f"No location right now ({error.code}): {error}")
    sys.exit(0)

latitude, longitude = here["latitude"], here["longitude"]
print(f"You are at {latitude:.4f}, {longitude:.4f} (within {here['accuracy']:.0f} m).")

try:
    place = cove.pim.location.reverse_geocode(latitude=latitude, longitude=longitude)
    if place:
        print("Address:", place["address"] or place["name"])
    for cafe in cove.pim.map.search(query="coffee", latitude=latitude, longitude=longitude, limit=3):
        print(f"  ☕ {cafe['name']}, {cafe['distance']:.0f} m away")
except cove.CoveError as error:
    if error.code not in ("native-error", "timeout"):
        raise
    print(f"Apple Maps did not answer (offline?): {error}")

try:
    weather = cove.pim.weather.get_current(latitude=latitude, longitude=longitude)
    print(f"Weather: {weather['description']}, {weather['temperature']:.0f} °C ({weather['attribution']['serviceName']})")
except cove.CoveError as error:
    if error.code not in ("capability-unavailable", "native-error", "timeout"):
        raise
    print(f"No weather here ({error.code}): {error}")
