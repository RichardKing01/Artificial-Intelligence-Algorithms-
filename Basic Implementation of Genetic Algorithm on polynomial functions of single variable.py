import random

## We will be trying to simulate the maximization for the equation (x^2)+1 between values (0,31)
# Pre-requisites:
# - 4 random values that are selected between (-20,20)
# - Number of Generations let us consider 250.
# Working with 5 bits.

required = 31 ## Set the value you intend to find
## If working with more than 5 bits, value = (2**x)-1 where x is number of bits

Int_list = []
for x in range(4): ## Considering only 4 values BELOW the required value
    Int_list.append(random.randint(-20, 20))


def Swap(item):
    if item == "0":
        return "1"
    elif item == "1":
        return "0"
    elif item == "-":
        return "+"   ## Sign flipping retained intentionally
    elif item == "+":
        return "-"   ## Allow reverse mutation also


def Gen_Children2(List, size=4):
    ## Produces Children and here the max is set to 4.
    ## Align it with the number of Parents taken or values initially taken.

    print(List)
    Child = set()

    bit_length = len(List[0]) ## automatic bit length
    midpoint = bit_length // 2 ## dynamic middle crossover

    for x in range(len(List)):
        for y in range(x, len(List)):
            if x == y:
                continue
            else:
                print(List[x], "----", List[y])
                string = List[x][:midpoint] + List[y][midpoint:]   ## MODIFIED
                Child.add(string)

    Child = list(Child)

    ## Sorting must respect sign manually
    Child = sorted(Child, key=lambda x: int(x.replace("+", ""), 2) if "-" not in x else -int(x.replace("-", ""), 2), reverse=True)

    return (Child[:size])


Generations = int(input("Enter the number of generations"))
Mut_Thresh = 0.5  ## Set it to 1/x where x is the number of bits you're working with

print("Current List:", Int_list)

for _ in range(Generations):

    Bin_List = [format(abs(x), '05b') if x >= 0 else "-" + format(abs(x), '05b') for x in Int_list]
    Out_List = [((x ** 2) + 1) for x in Int_list]

    sort_by_pair = sorted(zip(Int_list, Bin_List, Out_List),
                          key=lambda x: x[2],
                          reverse=True)

    Int_list, Bin_List, Out_List = map(list, zip(*sort_by_pair))
    del sort_by_pair

    print(f"Sum is: {sum(Out_List)}\nAverage is: {(sum(Out_List)) / len(Out_List)}")

    Elite = Int_list[0]        ## BEST survives
    print("Elite preserved:", Elite)

    print("Children & Selection ->")
    Bin_List = Gen_Children2(Bin_List)

    print("Mutating")
    for x in range(len(Bin_List)):
        Binary = list(Bin_List[x])
        for y in range(len(Binary)):
            probability = random.random()
            if probability > Mut_Thresh:
                Binary[y] = Swap(Binary[y])
        Bin_List[x] = "".join(Binary)

    for x in range(len(Bin_List)):
        if "-" in Bin_List[x]:
            Int_list[x] = -int(Bin_List[x].replace("-", ""), 2)
        else:
            Int_list[x] = int(Bin_List[x].replace("+", ""), 2)

    ## Reinsert Elite (Elitism enforced)
    Int_list[-1] = Elite

    print("Updated List:", Int_list)
    print("\n\n")

    if required in Int_list:
        break

print("Final value: ", max(Int_list))
