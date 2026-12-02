from collections import defaultdict

with open("./AoC2026/1in.txt", "r") as inp:
    txt = inp.readlines()

counter = defaultdict(int)
for line in txt:
    line = line.strip()
    if counter[line]:
        counter[line] += 1
    else:
        counter[line] = 1
c = sorted(counter, key=counter.get, reverse=True)

print(int(c[-1])*int(c[-2])*int(c[-3]))