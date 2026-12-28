import os
ENTRY = "Fold meringue into lemon-ricotta batter in three additions, steam it in ring molds under a lid until it jiggles like custard, then brûlée a teaspoon of sugar on top until it shatters like glass."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(len(ENTRY))
