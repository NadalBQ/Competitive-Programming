with open("./AoC2026/5in.txt", "r") as inp:
    txt = inp.readline()


def calc(actions, num=0):
    for action in actions:
        temp = num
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
        if len(str(num)) > 4:
            num = temp
    return num

answers = set([0])
actions = txt.split()
actions_set = set()
for action in actions:
    action = action[1:-1]
    actions_set.add(action)
actions = list(actions_set)

n = 0
prev = 0
length = 0
while len(answers) > prev:
    sub_actions = []
    prev = len(answers)
    for ans in list(answers):
        for but in actions:
            n += 1
            answers.add(calc([but], ans))
            # print(n, ans, sum(list(answers)))

print(sum(list(answers)))
