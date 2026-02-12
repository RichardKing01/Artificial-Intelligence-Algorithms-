variables = ['A', 'B', 'C']
domains = {
    'A': [1, 2, 3],
    'B': [2, 3, 4],
    'C': [3, 4, 5],
    'D': [1, 3, 5],
    'E': [2, 4, 6]
}

Constraints = ["A < B", "B != C", "C = D + 2", "D < E", "A + E = 6"]
Queue = []
Queries = ["=", "!=", "<", ">", "<=", ">="]
## Numeric_Queries = 0 <- ADD RHS, 1 <- SUB RHS, 2 <- ADD ITEMS, 3 <- SUB ITEMS
Numeric_Queries = ["+", "-"]

print("Domains before cleanup!")
print(domains)

def Code_Problem(Constraints, Queries, Numeric_Queries, Problem_Coded = []):
    for x in range(len(Constraints)):
        print(Constraints[x])
        ##Obj1, Obj2, Constant, Comparison Operation, Numeric Operation
        Addition = [None, None, None, None, None]
        List = Constraints[x].split(" ")
        for y in range(len(List)):
            if List[y] in Queries:
                Addition[3] = Queries.index(List[y])
            elif List[y] in Numeric_Queries:
                if (List[y-1].isalpha() and List[y+1].isalpha()):
                    Addition[4] = Numeric_Queries.index(List[y]) + 2

                elif (List[y-1].isdigit()):
                    Addition[4] = Numeric_Queries.index(List[y])

                elif (List[y+1].isdigit()):
                    Addition[4] = Numeric_Queries.index(List[y])
            elif List[y].isalpha():
                if Addition[0] is None:
                    Addition[0] = List[y]
                else:
                    Addition[1] = List[y]

            elif List[y].isdigit():
                Addition[2] = int(List[y])

        Problem_Coded.append(Addition)
    return Problem_Coded

Problem_Coded = Code_Problem(Constraints, Queries, Numeric_Queries)
print(Problem_Coded)

def Reverse_Addition(Problem_Coded):
    Extend = []
    for Problem in Problem_Coded:
        A, B, val, op, arith_type = Problem

        reverse_op_map = {0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4}
        reverse_op = reverse_op_map.get(op, None)

        reverse_arith = None
        if arith_type == 0:
            reverse_arith = 1
        elif arith_type == 1:
            reverse_arith = 0
        elif arith_type == None:
            pass
        elif arith_type > 1:
            reverse_arith = arith_type

        reversed_constraint = [B, A, val, reverse_op, reverse_arith]
        Extend.append(reversed_constraint)

    Problem_Coded.extend(Extend)
    return Problem_Coded

Problem_Coded = Reverse_Addition(Problem_Coded)
print(Problem_Coded)
Queue = Problem_Coded.copy()
Queue.reverse()
Queue_copy = Queue.copy()

def Revise(A, B, Value, Constraint, Num_Constraint, Domains):
    print(A, "vs", B)
    revised = False
    Remove = []

    ops = [
        lambda a, b: a == b,
        lambda a, b: a != b,
        lambda a, b: a < b,
        lambda a, b: a > b,
        lambda a, b: a <= b,
        lambda a, b: a >= b
    ]

    for x in Domains[A]:
        All_Any = []
        for y in Domains[B]:
            if Num_Constraint is None:
                print(x, Queries[Constraint], y)
                All_Any.append(ops[Constraint](x, y))
                print("Satisfied? ", All_Any[-1])

            elif Num_Constraint == 0:
                print(x, Queries[Constraint], y, "+", Value)
                All_Any.append(ops[Constraint](x, y + Value))
                print("Satisfied? ", All_Any[-1])

            elif Num_Constraint == 1:
                print(x, Queries[Constraint], y, "-", Value)
                All_Any.append(ops[Constraint](x, y - Value))
                print("Satisfied? ", All_Any[-1])

            elif Num_Constraint == 2:
                print(x, "+", y, Queries[Constraint], Value)
                All_Any.append(ops[Constraint](x + y, Value))
                print("Satisfied? ", All_Any[-1])

            elif Num_Constraint == 3:
                print(x, "-", y, Queries[Constraint], Value)
                All_Any.append(ops[Constraint](x - y, Value))
                print("Satisfied? ", All_Any[-1])

        if not any(All_Any):
            Remove.append(x)
            print("Item", x, "to be Removed: ", True, "\n")
        else:
            print("Item", x, "not to be removed\n")

    if Remove:
        revised = True
        for x in Remove:
            Domains[A].remove(x)
            print(Remove)
            print(x, "removed!")

    return revised

def AC3(Queue, domains):
    while Queue:
        Xi, Xj, Value, Constraint, Num_Constraint = Queue.pop()
        print((Xi, Xj, Value, Constraint, Num_Constraint))
        print("\nInitial!!")
        print(f"Domain of {Xi} is {domains[Xi]}")
        print(f"Domain of {Xj} is {domains[Xj]}\n")

        if (Revise(Xi, Xj, Value, Constraint, Num_Constraint, domains)):
            print("\nDomain Updated!!")
            print(f"Domain of {Xi} is {domains[Xi]}")
            print(f"Domain of {Xj} is {domains[Xj]}\n")
            if len(domains[Xi]) == 0:
                return False

            for neighbour in list(domains.keys()):
                if neighbour not in [Xi, Xj]:
                    for Query in Queue_copy:
                        if ((Query[0] == neighbour) and (Query[1] == Xi)):
                            Queue.append(Query)
    return True

def Check(variable, Statements, value, Values):
    ops = [
        lambda a, b: a == b,
        lambda a, b: a != b,
        lambda a, b: a < b,
        lambda a, b: a > b,
        lambda a, b: a <= b,
        lambda a, b: a >= b
    ]

    for Statement in Statements:
        if Statement[0] == variable or Statement[1] == variable:

            if Statement[0] == variable:
                x = value
                y = Values.get(Statement[1])
            else:
                x = Values.get(Statement[0])
                y = value

            if x is None or y is None:
                continue

            op = Statement[3]
            modifier = Statement[4]
            val = Statement[2]

            if modifier is None:
                if not ops[op](x, y):
                    return False
            elif modifier == 0:
                if not ops[op](x, y + val):
                    return False
            elif modifier == 1:
                if not ops[op](x, y - val):
                    return False
            elif modifier == 2:
                if not ops[op](x + y, val):
                    return False
            elif modifier == 3:
                if not ops[op](x - y, val):
                    return False

    return True



def Assign(domains, Values, Variables, Statements, string = ""):
    if len(Variables) == 0:
        print(string)
        return

    variable = Variables[0]
    new_Variables = Variables[1:]

    if (len(domains[variable]) == 0):
        Assign(domains, Values, new_Variables, Statements, string)


    if len(domains[variable]) == 1 and Values[variable] is None:
        Values[variable] = domains[variable].pop()
        string += f"{variable} -> {Values[variable]}\t"
        Assign(domains, Values, new_Variables, Statements, string)

    elif len(domains[variable]) > 1:
        for value in domains[variable]:
            if Check(variable, Statements, value, Values):
                Values_copy = Values.copy()
                domains_copy = {k: v.copy() for k, v in domains.items()}
                Values_copy[variable] = value
                domains_copy[variable].remove(value)
                string_new = string + f"{variable} -> {value}\t"
                Assign(domains_copy, Values_copy, new_Variables, Statements, string_new)


if (AC3(Queue, domains)):
    print("\nNew Updated Domains!")
    print(domains, "\n\n")
    Values = {key: None for key in domains.keys()}
    string = ""

    print(domains)
    Assign(domains, Values, list(domains.keys()), Problem_Coded)
    print(string)
