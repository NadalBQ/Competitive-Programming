with open("./AoC2026/5in.txt", "r") as inp:
    txt = inp.readline()


def calc(actions):
    num = 0

    for action in actions:
        if action[0] == "*":
            num *= int(action[1])
        elif action[0] == "/":
            num //= int(action[1])
        elif action == "bksp":
            if len(str(num)) > 1:
                num = int(str(num)[:-1])
            else:
                num = 0
        elif action == "oct":
            num = int(oct(num)[2:])
        elif len(action) > 1:
            num = int(str(num).replace(action[0], action[-1]))
        else:
            if num:
                num = int(str(num) + action)
            else:
                num = int(action)
    return num

answers = set([0])
actions = txt.split()
actions_set = set()
for action in actions:
    action = action[1:-1]
    actions_set.add(action)
actions = list(actions_set)
for b1 in actions:
    for b2 in actions:
        for b3 in actions:
            num = calc([b1, b2, b3])
            answers.add(num)
            
print(sum(answers))