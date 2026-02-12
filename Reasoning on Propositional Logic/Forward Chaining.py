## Program tuned for &, ∨, → and now ~ (negation)

s = "P → Q, Q → R, S → ~R, P"  # input symbols
find = "S"

List = [x.strip() for x in s.split(",")]
print(List)

True_List = []


# NEW: helper to safely add truths (prevents R and ~R together)
def add_truth(symbol):
    neg = "~" + symbol if not symbol.startswith("~") else symbol[1:]

    if neg in True_List:
        True_List.remove(neg)

    if symbol not in True_List:
        True_List.append(symbol)


for x in List[:]:
    if "→" in x or "∧" in x or "∨" in x:
        pass
    else:
        add_truth(x)  # CHANGED
        List.remove(x)

for X in range(len(List)):
    x = List[X].split(" ")
    List[X] = x

print("Logic Statements:", List)
print("True Facts:", True_List)

## Forward Chaining
while (len(List) != 0):

    if all(item == [] for item in List):
        break

    change_made = False

    for Q in range(len(List)):
        Logic = List[Q]

        # NEW: Replace negated truths properly
        for item in Logic[:]:
            if item.startswith("~"):
                if item[1:] in True_List:
                    Logic[Logic.index(item)] = "False"
                elif item not in True_List:
                    continue

        # Replace known truths
        for item in Logic[:]:
            if item in True_List:
                index = Logic.index(item)
                Logic.pop(index)
                Logic.insert(index, "True")

        for parse in range(1, len(Logic) - 1):

            if "∨" == Logic[parse]:
                if Logic[parse - 1] == "True" or Logic[parse + 1] == "True":
                    del Logic[parse - 1:parse + 2]
                    Logic.insert(parse - 1, "True")
                    change_made = True
                    break

            elif Logic[parse] == "∧":
                if Logic[parse - 1] == "True" and Logic[parse + 1] == "True":
                    del Logic[parse - 1:parse + 2]
                    Logic.insert(parse - 1, "True")
                    change_made = True
                    break

            elif Logic[parse] == "→":
                left_side = Logic[:parse]

                if "∧" in left_side or "∨" in left_side:
                    continue

                if Logic[parse - 1] == "True":
                    right_symbol = Logic[parse + 1]

                    if right_symbol.startswith("~"):
                        add_truth(right_symbol)  # NEW
                    else:
                        add_truth(right_symbol)  # CHANGED

                    change_made = True
                    del Logic[parse - 1:parse + 2]
                    break

    List = [x for x in List if x]

    if not change_made:
        print("No new conclusions can be made.")
        break


print("True Facts After Processing:", True_List)

if find in True_List:
    print(f"{find} is True!")
elif "~" + find in True_List:
    print(f"{find} is False!")
else:
    print(f"{find} cannot be determined.")
## Program tuned for &, ∨, → and now ~ (negation)

s = "P → Q, Q → R, S → ~R, P"  # input symbols
find = "S"

List = [x.strip() for x in s.split(",")]
print(List)

True_List = []


# NEW: helper to safely add truths (prevents R and ~R together)
def add_truth(symbol):
    neg = "~" + symbol if not symbol.startswith("~") else symbol[1:]

    if neg in True_List:
        True_List.remove(neg)

    if symbol not in True_List:
        True_List.append(symbol)


for x in List[:]:
    if "→" in x or "∧" in x or "∨" in x:
        pass
    else:
        add_truth(x)  # CHANGED
        List.remove(x)

for X in range(len(List)):
    x = List[X].split(" ")
    List[X] = x

print("Logic Statements:", List)
print("True Facts:", True_List)

## Forward Chaining
while (len(List) != 0):

    if all(item == [] for item in List):
        break

    change_made = False

    for Q in range(len(List)):
        Logic = List[Q]

        # NEW: Replace negated truths properly
        for item in Logic[:]:
            if item.startswith("~"):
                if item[1:] in True_List:
                    Logic[Logic.index(item)] = "False"
                elif item not in True_List:
                    continue

        # Replace known truths
        for item in Logic[:]:
            if item in True_List:
                index = Logic.index(item)
                Logic.pop(index)
                Logic.insert(index, "True")

        for parse in range(1, len(Logic) - 1):

            if "∨" == Logic[parse]:
                if Logic[parse - 1] == "True" or Logic[parse + 1] == "True":
                    del Logic[parse - 1:parse + 2]
                    Logic.insert(parse - 1, "True")
                    change_made = True
                    break

            elif Logic[parse] == "∧":
                if Logic[parse - 1] == "True" and Logic[parse + 1] == "True":
                    del Logic[parse - 1:parse + 2]
                    Logic.insert(parse - 1, "True")
                    change_made = True
                    break

            elif Logic[parse] == "→":
                left_side = Logic[:parse]

                if "∧" in left_side or "∨" in left_side:
                    continue

                if Logic[parse - 1] == "True":
                    right_symbol = Logic[parse + 1]

                    if right_symbol.startswith("~"):
                        add_truth(right_symbol)  # NEW
                    else:
                        add_truth(right_symbol)  # CHANGED

                    change_made = True
                    del Logic[parse - 1:parse + 2]
                    break

    List = [x for x in List if x]

    if not change_made:
        print("No new conclusions can be made.")
        break


print("True Facts After Processing:", True_List)

if find in True_List:
    print(f"{find} is True!")
elif "~" + find in True_List:
    print(f"{find} is False!")
else:
    print(f"{find} cannot be determined.")
