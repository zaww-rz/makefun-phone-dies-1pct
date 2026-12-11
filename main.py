"""Phone Dies at 1%: One-Line Joke Contest — one-line entry.

The line is 90 characters, within the bounty's 140-character limit.
Setup: the phone treats 1% like a dare and outlives my patience.
Twist: it dies the second I open Maps. Stdlib only, deterministic.
"""

LINE = "My phone treats 1% like a dare: it outlives my patience, then dies the second I open Maps."


def main():
    print(LINE)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
