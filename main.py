import os

LINE = "HI HONEY IT'S MOM. I FOUND CAPS LOCK. ALSO YOUR COUSIN IS PREGNANT, DON'T TELL ANYONE. WAIT, IS THIS THE FAMILY CHAT?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
