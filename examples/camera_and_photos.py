# Camera and photo library: take a photo, draw a picture with Pillow and save it to Photos,
# then find your newest screenshot.
# Asks for: the camera; adding to Photos; reading the photo library (each the first time).
# The drawing needs Pillow: `pip install pillow` (in a virtual environment) if it is missing.
import os
import tempfile

import cove

try:
    from PIL import Image, ImageDraw
except ImportError:
    Image = ImageDraw = None

# 1. Take a photo. A simulator, and some iPads, have no camera.
if cove.media.camera.is_available():
    photo = cove.media.camera.take_photo()
    print(f"Photo saved at {photo}" if photo else "You cancelled the camera.")
else:
    print("This device has no camera, so no photo this time.")

# 2. Draw a small sunset and save it to the photo library.
if Image is None:
    print("Pillow is not installed, so no picture this time (pip install pillow).")
else:
    picture = Image.new("RGB", (800, 800), "#FFB347")
    draw = ImageDraw.Draw(picture)
    draw.ellipse((220, 300, 580, 660), fill="#FF5E62")
    for y in range(520, 800, 40):
        draw.rectangle((0, y, 800, y + 20), fill="#2E6BE6")
    path = os.path.join(tempfile.gettempdir(), "cove-sunset.png")
    picture.save(path)
    try:
        if cove.media.photo_library.save(path=path):
            print("A sunset picture is now at the end of your photo library.")
    except cove.CoveError as error:
        if error.code != "permission-denied":
            raise
        print("Cove may not add photos. Allow it in Settings › Apps › Cove › Photos.")

# 3. Read the library: the newest screenshot.
if cove.media.photo_library.request_access():
    screenshots = cove.media.photo_library.get_latest(kind="screenshot", limit=1)
    print(f"Newest screenshot, copied to {screenshots[0]}" if screenshots else "No screenshots yet.")
else:
    print("Cove may not read your photos. Allow it in Settings › Apps › Cove › Photos.")
