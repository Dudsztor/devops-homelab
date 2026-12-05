import sys
from collections import Counter

counts = Counter()

for line in sys.stdin:
    if "still alive" in line:
        counts["heartbeat"] += 1
    elif "error" in line.lower():
        counts["error"] += 1

print(dict(counts))
