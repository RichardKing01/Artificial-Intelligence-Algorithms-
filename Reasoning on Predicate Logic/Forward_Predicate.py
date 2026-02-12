## We are going by few constrains. If a attribute consists of two entites as arguements, Then we consider the first item to be carrier of attribute and second item to be acted upon

Facts = "Mammal(Tom), Mammal(Jerry), Animal(Tom), Animal(Jerry)"
Rules = "∀x (Mammal(x) → HasFur(x)), ∀x (Animal(x) → Alive(x))]"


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


#Forward Function---------------------------------------------------------------

def Forward(Rules, Entity_Dictionary, Character):
    while True:
        While_Checker = False

        for Rule in Rules:
            print(Rule)

            if "(x,y)" in Rule[0]:
                print("Multiple Entity")
                check = Rule[0][:Rule[0].index("(")]
                print("The Check is:", check)

                if "(x)" in Rule[-1]:
                    inferred_fact = Rule[-1][:Rule[-1].index("(")]


                    if f"¬{inferred_fact}" in Entity_Dictionary.get(Character, []):
                        print(f"Contradiction detected: {inferred_fact} and ¬{inferred_fact} exist.")
                        continue

                    if inferred_fact not in Entity_Dictionary.get(Character, []):
                        print("Appending...")
                        Entity_Dictionary[Character].append(inferred_fact)
                        print("Updated Entity:", Entity_Dictionary[Character], "\n\n")
                        While_Checker = True

            else:
                print("Singular Entity")
                print("The Check is:", Rule[0])

                if f"¬{Rule[-1]}" in Entity_Dictionary.get(Character, []) or \
                   (Rule[-1].startswith("¬") and Rule[-1][1:] in Entity_Dictionary.get(Character, [])):
                    print(f"Contradiction detected: {Rule[-1]} and its opposite exist.")
                    continue

                if Rule[-1] not in Entity_Dictionary.get(Character, []):
                    print("Appending...")
                    Entity_Dictionary[Character].append(Rule[-1])
                    print("Updated Entity:", Entity_Dictionary[Character], "\n\n")
                    While_Checker = True

        if not While_Checker:
            break

#Main---------------------------------------------------------------------------

for x in List_Facts:
    Cleanup_for_Facts(x, Entity_Dictionary)

for x in range(len(List_Rules)):
    List_Rules[x] = Cleanup_for_Rules(List_Rules[x])

print("Rules: ", List_Rules)
print("Entities:", Entity_Dictionary)
print("\n\n")
Forward(List_Rules, Entity_Dictionary, "Tom")
print("Output of Tom: ",Entity_Dictionary["Tom"])
