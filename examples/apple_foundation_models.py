# Apple's own Python package for the on-device model, apple_fm_sdk, the same code as on a Mac:
# a question, a streamed answer, a typed answer (@fm.generable), a tool the model calls, and a
# conversation saved to chat.json and continued on the next run.
# Needs iOS 26 on a device with Apple Intelligence turned on (Settings › Apple Intelligence & Siri).
# Asks for no permission. Runs with python3 (Apple's package) and python3-linux (Cove's copy).
import asyncio
import json
import os

import apple_fm_sdk as fm


@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    """A tool: the model asks this program for something it cannot know."""

    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30", "new york": "07:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


async def main():
    available, reason = fm.SystemLanguageModel().is_available()
    if not available:
        print(f"The on-device model is not available here ({reason.name if reason else 'unknown'}).")
        print("It needs iOS 26 on a device with Apple Intelligence turned on.")
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print("Q: What is a haiku?")
    print("A:", await session.respond("What is a haiku?"))

    print("\nA haiku about the sea, as it is written:")
    shown = ""
    async for text in session.stream_response("Write a haiku about the sea."):
        print(text[len(shown):], end="", flush=True)  # each snapshot is the whole answer so far
        shown = text
    print()

    cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
    print(f"\n{cat.name}, {cat.age} years old: {cat.profile}")

    with_tool = fm.LanguageModelSession(tools=[LocalTime()])
    print("\n" + await with_tool.respond("What time is it in Tokyo right now?"))

    # Save the conversation and continue it next time (also works with a transcript from a Mac).
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chat.json")
    if os.path.exists(path):
        with open(path) as file:
            saved = await fm.Transcript.from_dict(json.load(file))
        earlier = fm.LanguageModelSession.from_transcript(saved)
        print("\nFrom last time:", await earlier.respond("What was the cat called?"))
    with open(path, "w") as file:
        json.dump(await session.transcript.to_dict(), file)
    print(f"\nSaved this conversation in {os.path.basename(path)}; run again to continue it.")


asyncio.run(main())
