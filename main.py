import os

LINE = "Shipped the auth refactor, now debugging the flaky test suite \u2014 3 of 400 tests fail only on Tuesdays. Blocked: the human keeps moving the deadline to tomorrow."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(LINE)} characters to /output/entry.txt")
