global List
global True_List
global Find_Statements
global find

s = "P → Q, Q → R, S → ~R, P"
find = "S"

List = [x.strip() for x in s.split(",")]
print(List)

True_List = []

for x in List[:]:
    if "→" in x or "∧" in x or "∨" in x:
        pass
    else:
        True_List.append(x)
        List.remove(x)


for X in range(len(List)):
    x = List[X].split(" ")
    List[X] = x

True_List.append("~" + find)

def Change(Query, Not=False):
    if len(Query) == 1:
        return ("~" + str(Query[0])) if Not else str(Query)

    elif "→" in Query:
        parse = Query.index("→")
        left = Query[:parse]
        right = Query[parse + 1:]

        if Not:
            neg_left = Change(left, False)
            neg_right = Change(right, True)
            return [neg_left, "∧", neg_right]

        else:
            neg_left = Change(left, True)
            return [neg_left, "∨"] + right

    elif "∨" in Query or "∧" in Query:

        new_query = []
        for item in Query:
            if item.isalpha():
                new_query.append("~" + item if Not else item)

            elif item == "∨":
                new_query.append("∧" if Not else "∨")

            elif item == "∧":
                new_query.append("∨" if Not else "∧")

        return new_query

    else:
        return Query

for x in range(len(List)):
    List[x] = Change(List[x])

print("Logic Statements:", List)
print("True Facts:", True_List)


def Srinidhi(List, True_List):
    if all(item == [] for item in List):
        return False

    while not all(item == [] for item in List):
        Checker = False
        for y in range(len(List)):
            if List[y] == []:
                continue

            for fact in True_List:
                if "~" in fact:
                    Find = fact.replace("~", "")
                else:
                    Find = "~" + fact

                if Find in List[y]:
                    print(f"Trying to resolve {fact} with {Find} in {List[y]}")
                    if List[y].count('∨') == 1 and List[y].count("∧") == 0:
                        List[y].remove('∨')
                        List[y].remove(Find)
                        if type(List[y][0]) == list:
                            List.append(List[y][0])
                        else:
                            True_List.append(List[y][0])
                        List[y].pop(0)
                        Checker = True

        if Checker == False:
            print("Cannot be found")
            return False

    return True

X = Srinidhi(List, True_List)
print(True_List)
print(List)
print(X)