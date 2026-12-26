import os

line = "Butter sourdough outside, layer sharp cheddar and mozzarella with a smear of Dijon, griddle low until crisp and molten, rest one minute, slice diagonal."
assert 1 <= len(line) <= 200, len(line)
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(len(line), line)  # verified
