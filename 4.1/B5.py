with open("demo_file2.txt", "w", encoding="utf-8") as f:
    f.write("Dem so luong tu xuat hien abc abc abc 12 12 it it enaut")
from collections import Counter

with open("demo_file2.txt", "r", encoding="utf-8") as f:
    text = f.read()

words = text.split()
count = Counter(words)

print(dict(count))