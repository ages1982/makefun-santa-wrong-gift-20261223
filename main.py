import os
ENTRY = "Ho ho—sorry, the elves sorted by handwriting, and your 'pony' looked exactly like 'socks, but make them beige.'"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (one funny line English <=200 chars, Santa excuse for wrong gift, sounds like Santa, twist in last words); 111 characters, within the 200-character gate.
