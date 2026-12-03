import os
TEXT = "$54,200 at the Dec 6 close. Today's -11% flush to $50,855 washed out leveraged longs, and $52,800 is holding above that low; crowded shorts fuel a relief bounce toward the $55,000 breakdown zone. Wrong if $50,800 breaks — then $48,000 opens."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as f:
    f.write(TEXT)
