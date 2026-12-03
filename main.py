import os

# 266 chars: definite call, flush-to-bounce chain, $50,800 invalidation.
TEXT = (
    "$54,200 at the Dec 6 close (±$900). Today's -11% Binance flush to $50,855 "
    "washed out leveraged longs; $52,800 holding above that low means crowded "
    "shorts fuel a relief bounce into $55,000 resistance. A close below $50,800 "
    "kills the bounce thesis; $48,000 then opens."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
