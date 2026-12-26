import os

ENTRY = "Simmer 700ml dashi, garlic, ginger 5 min, whisk in 2 tbsp miso+1 tbsp tahini, cook 100g noodles 2:30, season 1 tbsp soy, chili oil, top 6-min egg, scallions, corn, ice-shock noodles 10s for bounce."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
