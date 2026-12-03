import pathlib
import collections
import math

lines = pathlib.Path("data.txt").read_text().split("\n")

counter = collections.Counter(int(line) for line in lines)
common = [c[0] for c in counter.most_common()]

print(math.prod(common[:3]), math.prod(common[-3:]))