import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Nan's dal tastes of home because she tempers cumin in hot ghee until it spits like an angry cat, "
    "then pours it over the lentils and slams the lid on before the smell escapes."
)

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE, len(LINE))
