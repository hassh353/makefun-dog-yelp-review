"""A dog reviews its owner the way a diner reviews a restaurant.

The review is pinned to one household habit: midnight fish, reheated
until the smoke alarm objects, followed by an apology to the alarm
itself. The complaint is specific, but so is the reason the dog stays:
the hallway light, left on every night for a dog who never asked.
The lease metaphor keeps the Yelp shape without turning the dog into
a person doing an impression; it is an animal weighing warmth, smell,
and light, and renewing on the evidence.
"""

import os


def review():
    """Return the dog's one-line review of living with its owner."""
    return (
        "★★★★☆ He reheats fish at midnight, then apologizes to the "
        "smoke alarm like it pays rent. Docked one star, but he leaves "
        "the hallway light on for me, so I renew nightly."
    )


def main():
    # Write the gate file first, then echo the line for a human runner.
    line = review()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
