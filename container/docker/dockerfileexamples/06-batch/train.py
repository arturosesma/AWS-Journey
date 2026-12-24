import csv
import json
import os
import sys

with open(sys.argv[1]) as file:
    rows = [(float(r["x"]), float(r["y"])) for r in csv.DictReader(file)]

# fit the line y = a * x (the simplest possible model)
a = sum(x * y for x, y in rows) / sum(x * x for x, _ in rows)

os.makedirs("models", exist_ok=True)
with open("models/model.json", "w") as file:
    json.dump({"a": a}, file)

print(f"Model saved: y = {a:.2f} * x")
