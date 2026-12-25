import os
os.makedirs("/output", exist_ok=True)
text = "3:00pm. It's me, your mug. Empty since 11:40. You've watered the plant twice. I am also a plant now, apparently. Refill me."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
