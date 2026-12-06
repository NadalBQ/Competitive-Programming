with open("./AoC2026/4in.txt", "r") as inp:
    barcode = "".join(line.strip() for line in inp)

# Answers are too big, have to optimize search
def is_solution(candidate, barcode):
    L = len(candidate)
    for i in range(len(barcode)):
        l = barcode[i]
        if l == "?": continue
        if l != candidate[i % L]:
            return False
    return True


def find_solution(barcode):
    n = len(barcode)
    for length in range(1, n + 1):
        candidate = []
        for pos in range(length):
            letter = "?"
            for idx in range(pos, n, length):
                if barcode[idx] != "?":
                    letter = barcode[idx]
                    break
            candidate.append(letter)

        candidate_str = "".join(candidate)
        if is_solution(candidate_str, barcode):
            return candidate_str


sol = find_solution(barcode)
print(len(sol))