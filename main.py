import os

# Entry for make.fun: One-Sentence Moon Restaurant Review.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "The Moon: stunning views, zero atmosphere, and the cheese course is just the floor. One star — would not orbit again."
# 117 characters — inside the 1–240 character gate.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
