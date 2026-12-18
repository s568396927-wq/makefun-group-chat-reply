# One-line entry: writes the line to /output/entry.txt
import os
TEXT = 'You are both right, which is exactly why we are ordering pizza instead.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
