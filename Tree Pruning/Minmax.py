import math
print("Assumptions:\nEvery Even, Odd Element(s) are a pair\n")
print("Apex value is looking at maximizing solution\n")

N = int(input("Enter the number of Terminals!"))
Terminal_List = []

for x in range(N):
    A = input(f"Enter the {x+1}th Element: ")
    Terminal_List.append(A)
    print(f"{x+1}th Element: {Terminal_List[x]}")


def FindN(num):
    return math.ceil(math.log(num, 2))

def FindMinMax(Item, MinMax):
    if MinMax == 1:
        return max(Item)
    else:
        return min(Item)


#Let Max = 1, Min = 0
def Minmax(List, MinMax=1):
    print(List)
    if len(List) == 1:
        if (MinMax == 0):
            print(f"The Max value is: {List[0]}")
        else:
            print(f"The Min value is: {List[0]}")
        return

    X = List[::2]
    Y = List[1::2]
    Z = list(zip(X,Y))

    if len(X) > len(Y):
        Z.append((X[-1]))

    del X
    del Y
    del List

    for x in range(len(Z)):
        Z[x] = FindMinMax(Z[x], MinMax)

    if MinMax == 0:
        Minmax(Z, 1)
    else:
        Minmax(Z, 0)


Minmax(Terminal_List, FindN(N)%2)
