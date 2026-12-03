seq = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
pos = 0

with open("./AoC2026/2in.txt", "r") as inp:
    txt = inp.readline()

c  = 0
for l in txt:
    c += 1
    if c == 1:
        res = seq[l]
    else:
        res = -((pos % 6) - seq[l])%6
        if res == 0:
            res = 6
    pos += res

print(pos)