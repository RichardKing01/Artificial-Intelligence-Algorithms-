#Let Max = 1, Min = 0
import math
print("Assumptions:\nEvery Even, Odd Element(s) are a pair\n")
print("Apex value is looking at maximizing solution\n")

Alpha =  float("-inf")
Beta  =  float("inf")

N = int(input("Enter the number of Terminals!"))
global Terminal_List
Terminal_List = []

for x in range(N):
    A = int(input(f"Enter the {x+1}th Element: "))
    Terminal_List.append(A)
    print(f"{x+1}th Element: {Terminal_List[x]}")


def FindN(num):
    return math.ceil(math.log(num, 2))

def FindMinMax(Item, MinMax):
    if MinMax == 1:
        return max(Item)
    else:
        return min(Item)

def Print_Ignored(List):
    print(f"Ignored Items: {List}")

def Pruning(List, Alpha = float("-inf"), Beta = float("inf"), MinMax=1):
    if len(List) == 1:
        return List[0], Alpha, Beta

    mid = len(List) // 2
    Value, Alpha, Beta  = Pruning(List[:mid], Alpha, Beta, 1 - MinMax)

    ##Rule of thumb: If we're looking for maximizing, if Beta doesn't agree with it, it's all the more important to go with it.
    ##Similar if minimizing, if Alpha doesn't agree with it, more than important to go with it.
    ##This is the Logic of Pruning

    if MinMax == 1: ## Maximizing
        if Value >= Beta: #Minimizer (Beta) is fighting against our value, minimizer (Beta) doesn't want values bigger than him to prevail (minimizer  wants to minimize value)
            Print_Ignored(List[mid:])
            return Value, Alpha, Beta
        Alpha = max(Alpha, Value)
    else: ## Minimizing
        if Value <= Alpha: #Maximizer (Alpha) is fighting against our value, maximizer (Alpha) doesn't want values lesser than him to prevail (maximizer wants to maximize value)
            Print_Ignored(List[mid:])
            return Value, Alpha, Beta
        Beta = min(Beta, Value)

    Value2, Alpha, Beta = Pruning(List[mid:], Alpha, Beta, 1 - MinMax)

    ##Now we compare with the Right Branch. We initially compared with Alpha & Beta since Neighbouring Node Data was unavailable (attmpeted to see if we can leave it)
    if MinMax == 1:
        if (Value > Value2):
            Print_Ignored(List[mid:]) #RHS Ignored
        else:
            Print_Ignored(List[:mid]) #LHS Ignored
        return max(Value, Value2), Alpha, Beta

    else:
        if (Value < Value2):
            Print_Ignored(List[mid:]) #RHS Ignored
        else:
            Print_Ignored(List[:mid]) #LHS Ignored
        return min(Value, Value2), Alpha, Beta

Value, Alpha, Beta = Pruning(Terminal_List, MinMax = FindN(N)%2)
print("Maximized Outcome is:", Value)