import sys

path = sys.argv[1]
needle = sys.argv[2]
data = open(path, encoding="utf-8", errors="ignore").read()
index = data.find(needle)
seen = 0
while index >= 0 and seen < 4:
    start = max(0, index - 700)
    chunk = data[start:index + 700]
    print(chunk.replace("\n", " "))
    print("-----")
    index = data.find(needle, index + 700)
    seen += 1
