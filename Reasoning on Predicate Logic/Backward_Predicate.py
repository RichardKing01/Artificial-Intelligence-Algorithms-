Facts = "Loves(John,Mary), Loves(Mary,John), Kind(John)"
Rules = "∀x∀y (Loves(x,y) → Happy(x)), ∀x (Happy(x) → Smiles(x)), ∀x (Smiles(x) → Friendly(x)) , ∀x (Friendly(x) → ¬Sad(x)),  ∀x (Sad(x) → ¬Happy(x))"
Facts = "Human(Socrates)"
Rules = "∀x (Human(x) → Mortal(x))"
find = "Mortal"
Character = "Socrates"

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

#Bakward Function---------------------------------------------------------------

def Backward(Rules, Dictionary, Character, find):
    for x in (Dictionary[Character]):
        if find == x[:len(find)]:
            return True

    if find not in Dictionary[Character]:
        for Rule in Rules:
            if find == Rule[2]:
                return Backward(Rules, Dictionary, Character, Rule[0])

#Main---------------------------------------------------------------------------

for x in List_Facts:
    Cleanup_for_Facts(x, Entity_Dictionary)

for x in range(len(List_Rules)):
    List_Rules[x] = Cleanup_for_Rules(List_Rules[x])

print("Rules: ", List_Rules)
print("Entities:", Entity_Dictionary)
print("\n\n")
X = Backward(List_Rules, Entity_Dictionary, Character, find)
print(X)