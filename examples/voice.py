# Your voice: speech to text (say a sentence, Cove writes it down), or record five seconds
# from the microphone and play them back.
# Asks for: the microphone; speech recognition (the first time each).
import sys
import time

import cove

choice = cove.ui.pick_from_list(title="Try your voice", items=[
    {"title": "Speech to text", "subtitle": "Say a sentence and see it written", "image": "waveform"},
    {"title": "Record and play back", "subtitle": "Five seconds from the microphone", "image": "mic.fill"},
])
if choice is None:
    sys.exit(0)

try:
    if choice == 0:
        if not cove.media.speech.request_permission():
            print("Speech recognition is off for Cove. Allow it in Settings › Apps › Cove.")
        elif not cove.media.speech.is_available():
            print("Speech recognition is not available right now (no network for this language?).")
        else:
            print("Listening… say something.")
            heard = cove.media.speech.listen(duration=10)
            print("You said:", heard or "(nothing)")
    else:
        print("Recording for five seconds…")
        recording = cove.media.audio.record(duration=5)
        print("Playing it back.")
        cove.media.player.play(path=recording)
        started = time.time()
        while cove.media.player.get_state()["playing"] and time.time() - started < 15:
            time.sleep(0.5)
        print("Saved at", recording)
except cove.CoveError as error:
    if error.code not in ("capability-unavailable", "permission-denied"):
        raise
    print(f"Not available here ({error.code}): {error}")
