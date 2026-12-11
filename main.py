"""A dog leaves a Yelp-style review of living with its owner.

The complaint is pinned to one exact household habit: 14 phone
alarms, all slept through, while the owner sprawls diagonally across
the dog's side of the bed. The reason for staying is just as specific
and just as canine: the same man who cannot hear an alarm wakes at
once when the dog sighs. That contrast carries the verdict -- flawed
management, nightly renewal -- without reaching for the stock jokes
about food, walks, or squirrels.
"""

import os


def review():
    """Return the dog's one-line review of living with its owner."""
    return (
        "★★★★☆ He sets 14 alarms, sleeps through every one "
        "diagonally across my side of the bed, yet wakes the second "
        "I sigh—terrible management, but I renew nightly."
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
