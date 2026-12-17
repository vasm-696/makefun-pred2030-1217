"""Write one funny, realistic prediction about ordinary life in 2030.

Chosen over robot-barista, meeting-note-taker, office-robot and
thermostat variants for its warm, specific, believable smart-fridge
setup and the visual cake-in-the-fridge-light punchline.
"""

import os

LINE = (
    "In 2030, my fridge will order the milk, track the leftovers, "
    "and still pretend not to see me eating cake in its light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
