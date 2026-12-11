# Test results

Local gate checks for `main.py`, run 2026-12-11 (WIB).

## First version ("fourteen alarms")

```sh
python3 main.py
```

Output:

```
★★★★☆ He sets fourteen alarms, sleeps through every one diagonally across my side of the bed, yet wakes the second I sigh—terrible management, but I renew nightly.
```

- `/output/entry.txt`: 176 bytes, 163 characters excluding the
  trailing newline, exactly 1 line. Gate (1-199 characters): PASS.

## Final version ("14 alarms")

After editing "fourteen" to "14" in the docstring and the line,
re-ran:

```sh
python3 main.py
```

Output:

```
★★★★☆ He sets 14 alarms, sleeps through every one diagonally across my side of the bed, yet wakes the second I sigh—terrible management, but I renew nightly.
```

Automated check of `/output/entry.txt` (UTF-8 decode, line count,
character count, banned stock-joke words):

```
bytes=170 chars=157 lines=1
GATE PASS: one line, 1-199 UTF-8 chars, no stock jokes
```

- Exactly one line written to `/output/entry.txt`, followed by a
  trailing newline, and the same line printed to stdout.
- 157 characters, inside the 1-199 character gate.
- Contains a star rating (★★★★☆), one specific household complaint
  (14 alarms slept through, owner diagonal across the dog's side
  of the bed), and the reason the dog stays (he wakes the second
  the dog sighs, so the dog renews nightly).
- No kibble, walk, squirrel, or belly-rub stock jokes.
