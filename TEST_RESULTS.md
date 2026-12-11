# Test results

- `python3 main.py` prints the review and writes `/output/entry.txt`.
- Gate check (2026-12-11): entry.txt is UTF-8, 1 line, 168 characters,
  inside the 1-199 character gate. PASS.
- Kit verified: local kit.json sha256 equals the server kit?format=json
  response; cli/makefun.mjs sha256 equals the value in kit.json.
- entry_fee null via /requirements; can_submit true via /quota after
  the 21:00 WIB opening.
