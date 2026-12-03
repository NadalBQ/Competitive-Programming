seq = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
pos = 0

with open("./AoC2026/2in.txt", "r") as inp:
    txt = inp.readline()

for l in seq.keys():
    seq[l] = txt.count(l)

c = 6
for k, v in seq.items():
    
    if c == 6:
        if v:
            res = v*6
        c -= 1
        continue

    add = True
    if not v:
        add = False
        c -= 1

    if add:
        res += c
        res -= 6
        res += v*6
        c = 5

print(res)