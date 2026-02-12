Facts = "Loves(John,Mary), Loves(Mary,John), Kind(John)"
Rules = "∀x∀y (Loves(x,y) → Happy(x)), ∀x (Happy(x) → Smiles(x)), ∀x (Smiles(x) → Friendly(x)) , ∀x (Friendly(x) → ¬Sad(x)),  ∀x (Sad(x) → ¬Happy(x))"
#Facts = "Mammal(Tom), Mammal(Jerry), Animal(Tom), Animal(Jerry)"
#Rules = "∀x (Mammal(x) → HasFur(x)), ∀x (Animal(x) → Alive(x))]"
find = "Happy"

List_Facts = [x.strip() for x in Facts.split(", ")]
del Facts

List_Rules = [x.strip() for x in Rules.split(", ")]
del Rules

Entity_Dictionary = dict()

print(List_Facts)
print(List_Rules)

#Cleanup and whatnot------------------------------------------------------------

def Cleanup_for_Facts(x, Dict=None):
    if "," not in x[x.index("("):x.index(")") + 1]:
        entity = str(x[x.index("(")+1:x.index(")")])

        if entity in Entity_Dictionary.keys():
            Entity_Dictionary[entity].append(x[:x.index("(")])
        else:
            Entity_Dictionary[entity] = [x[:x.index("(")]]

    else:
        Entity_List = (x[x.index("(")+1:x.index(")")]).split(",")
        if Entity_List[0] in Entity_Dictionary.keys():
            Entity_Dictionary[Entity_List[0]].append(str(x[:x.index("(") +1] + Entity_List[1] + ")"))
        else:
            Entity_Dictionary[Entity_List[0]] = [str(x[:x.index("(") +1] + Entity_List[1] + ")")]

def Cleanup_for_Rules(x):
    Prune = x

    if Prune.count("∀") == 1:
        variable = Prune[1]
        string = f"({variable})"

        Prune = Prune[4:-1]
        Prune = Prune.split(" ")

        for y in range(len(Prune)):
            if variable in Prune[y]:
                Prune[y] = Prune[y].replace(f"({variable})", "")

        return Prune

    elif Prune.count("∀") == 2:
        Prune = Prune[6:-1].split(" ")
        return Prune

#Contradicton------------------------------------------------------------------
def Change(Query, Not=False):
    if len(Query) == 1:
        if "¬" in Query[0]:
            if Not is False:
                return str(Query)
            elif Not == True:
                return Query[0][1:]
        else:
            return ("¬" + str(Query[0])) if Not else str(Query)


    elif "→" in Query:
        parse = Query.index("→")
        left = Query[:parse]
        right = Query[parse + 1:]
        neg_left = Change(left, True)
        return [neg_left, "∨"] + right


def Contradiction(Entity_List, Rules):
    if all(item == [] for item in Rules):
        return False

    while not all(item == [] for item in Rules):
        Checker = False
        for y in range(len(Rules)):
            if Rules[y] == []:
                continue

            print("Rule:", Rules[y])
            if len(Rules[y]) == 1:
                if Rules[y][0] not in Entity_List and "(" not in Rules[y][0]:
                    Entity_List.append(Rules[y][0])

                elif "(" in Rules[y][0] and Rules[y][0] not in Entity_List:
                    Entity_List.append(Rules[y][0][:Rules[y][0].index("(")])

                Rules[y].pop(0)
                continue

            for fact in Entity_List:

                if "¬" in fact:
                    Find = fact.replace("¬", "")
                else:
                    Find = "¬" + fact

                if "(" in Find:
                    Find = Find[:Find.index("(")]

                for x in range(len(Rules[y])):
                    try:
                        if Rules[y][x][:len(Find)] == Find:
                            print(f"Trying to resolve {fact} with {Find} in {Rules[y]}\n")
                            if Rules[y].count('∨') == 1:
                                Rules[y].pop(x)
                                Rules[y].remove('∨')
                                if ("(" not in Rules[y][0]) and (Rules[y][0] not in Entity_List):
                                    Entity_List.append(Rules[y][0])
                                    Rules[y].pop(0)
                                else:
                                    if Rules[y][0][:Rules[y][0].index("(")] not in Entity_List:
                                        Entity_List.append(Rules[y][0][:Rules[y][0].index("(")])
                                        Rules[y].pop(0)

                                Checker == True
                            break
                    except:
                        pass

    if Checker == False:
            return False

    return True
#main---------------------------------------------------------------------------

for x in List_Facts:
    Cleanup_for_Facts(x, Entity_Dictionary)

for x in range(len(List_Rules)):
    List_Rules[x] = Cleanup_for_Rules(List_Rules[x])

for x in range(len(List_Rules)):
    List_Rules[x] = Change(List_Rules[x])


print("Rules: ", List_Rules)
Entity_Dictionary["John"].append(Change([find]))
print("Entities:", Entity_Dictionary)
print("\n\n")

X = Contradiction(Entity_Dictionary["John"], List_Rules)
print(Entity_Dictionary["John"])
X = all(item == [] for item in List_Rules)

if X is True:
    print("The Assumption is wrong.", find, "is correct")
else:
    print("Assumption is Right", find, " is incorrect")
