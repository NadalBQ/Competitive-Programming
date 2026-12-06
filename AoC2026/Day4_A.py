# Having done day 5, I don't care anymore
# Lets bring up the big guns

with open("./AoC2026/4in.txt", "r") as inp:
    txt = [line.strip() for line in inp]


def is_solution(candidate, barcode):
    candidate = candidate * len(barcode)
    for i in range(len(barcode)):
        l = barcode[i]
        if l == "?": continue
        if l != candidate[i]:
            return False
    return True


def find_solution(barcode):
    letters = [l for l in set(barcode) if l != "?"]
    if not letters:
        return "?"
    print(barcode, letters)
    current_level = [""]
    first = True
    while current_level or first:
        first = False
        next_level = []
        for combo in current_level:
            
            for letter in letters:
                new_combo = combo + letter
                
                if is_solution(new_combo, barcode):
                    return new_combo
                next_level.append(new_combo)
        current_level = next_level

answer = 0
for barcode in txt:
    sol = len(find_solution(barcode))
    answer += sol

print(answer)
