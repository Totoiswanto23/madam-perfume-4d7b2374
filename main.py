# How to Make Madam Moiselle Perfume — make.fun entry
# Writes one short DIY perfume recipe (1-280 chars) to /output/entry.txt

import os

ENTRY = (
    "Madam Moiselle at home: 12ml perfumer's alcohol, 1.2ml orange, mandarin, "
    "bergamot, orange blossom; 1ml Turkish rose, jasmine, ylang ylang, mimosa; "
    "0.8ml patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4 weeks, shake daily, filter. Patch-test first."
)

# --- Gate checks (mirror the bounty gate: 1-280 chars, not blank) ---
if len(ENTRY) < 1 or len(ENTRY) > 280:
    raise SystemExit(f"ENTRY must be 1-280 characters, got {len(ENTRY)}")
if "\n" in ENTRY or "\r" in ENTRY:
    raise SystemExit("ENTRY must be a single line (no newline characters)")
if ENTRY.strip() == "":
    raise SystemExit("ENTRY must not be only whitespace")
if ENTRY != ENTRY.strip():
    raise SystemExit("ENTRY must not start or end with whitespace")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)  # no trailing newline
