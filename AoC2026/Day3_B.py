with open("./AoC2026/3in.txt", "r") as inp:
    txt = inp.readlines()


coords = []
for i in range(len(txt)):
    line = txt[i].strip()
    for j in range(len(line)):
        if line[j] == "#":
            coords.append((i, j))

counter = 0
for i in range(len(coords)-1):
    x1, y1 = coords[i] # Our top-left corner
    for j in range(i+1, len(coords)):
        x2, y2 = coords[j] # The following conditionals force this to be the top-right corner
        if y2 < y1:
            continue
        # don't want to find the 3 corners and test the square, we can use only 1
        if x2 != x1:
            break
        diff = y2-y1
        
        find = [(x1 + diff, y2), (x1 + diff, y1)]
        add = True
        for item in find:
            if item not in coords:
                add = False
        if add:
            counter += 1

# New squares
for i in range(len(coords)-1):
    x1, y1 = coords[i]
    for j in range(i+1, len(coords)):
        x2, y2 = coords[j]
        if y2 < y1: continue
        diff = (x2-x1, y2-y1)
        if diff[0] == 0: continue
        if diff[1] == 0: continue

        x3, y3 = y2-y1+x1, y1-(x2-x1)
        x4, y4 = x3+diff[0], y3+diff[1]
            
        find = [(x3, y3), (x4, y4)]
        add = True
        for item in find:
            if item not in coords:
                add = False
        if add:
            counter += 1
print(counter)