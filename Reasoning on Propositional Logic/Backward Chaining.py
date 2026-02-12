global List
global True_List
global Find_Statements
global find

s = "P → Q, Q → R, S → ~R, P"
find = "S"

List = [x.strip() for x in s.split(",")]

True_List = []

for x in List[:]:
    if "→" in x or "∧" in x or "∨" in x:
        pass
    else:
        True_List.append(x)
        List.remove(x)

for X in range(len(List)):
    List[X] = List[X].split(" ")

Find_Statements = []
for Query in List:
    if Query[-1] == find:
        Find_Statements.append(Query)


# NEW: helper to safely add truths
def add_truth(symbol):
    neg = "~" + symbol if not symbol.startswith("~") else symbol[1:]

    if neg in True_List:
        True_List.remove(neg)   # remove contradiction

    if symbol not in True_List:
        True_List.append(symbol)


def Go_Back(List, True_List, Query, Check=None):

    # NEW: Handle negation FIRST
    if isinstance(Query, str) and Query.startswith("~"):
        inner = Query[1:]
        result = not Go_Back(List, True_List, inner)
        if result:
            add_truth(Query)
        return result


    if Query in True_List:
        return True

    elif Query not in True_List and isinstance(Query, str) and Query.isalpha():

        for Query2 in List:
            if Query in Query2 and (Check != Query2):

                if Query == find:
                    X = Go_Back(List, True_List, Query2[:Query2.index("→")], Query2)
                    return X
                else:
                    X = Go_Back(List, True_List, Query2)
                    return X


    elif isinstance(Query, list) and ("→" in Query or "∨" in Query or "∧" in Query):

        if "→" in Query:
            parse = Query.index("→")
            left_part = Query[:parse]
            right_part = Query[parse + 1:]

            if Go_Back(List, True_List, left_part[0]):
                add_truth(right_part[0])   # NEW
                return True
            return False

        elif "∨" in Query:
            parse = Query.index("∨")
            left_part = Query[parse - 1]
            right_part = Query[parse + 1]

            if Go_Back(List, True_List, left_part) or Go_Back(List, True_List, right_part):
                add_truth(right_part)
                return True

        elif "∧" in Query:
            parse = Query.index("∧")
            left_part = Query[parse - 1]
            right_part = Query[parse + 1]

            if Go_Back(List, True_List, left_part) and Go_Back(List, True_List, right_part):
                return True

    return False


Output = []
Output.append(Go_Back(List, True_List, find))

print("Output:", Output)
print("Processed List:", List)
print("True List:", True_List)
print("Find Statements:", Find_Statements)
