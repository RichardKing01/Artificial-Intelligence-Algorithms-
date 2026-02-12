import random
import math

List = [random.randint(1, 100) for _ in range(100)]

print(List)
starter = random.randint(0, 99)  # Ensure it's within index range
print("Starting position:", starter)

T = 15
alpha = 0.9

while T > 0.1:

    y = (starter - 1) if (starter - 1) > -1 else starter
    z = (starter + 1) if (starter + 1) < 100 else starter

    Max = y if List[y] > List[z] else z

    E = List[Max] - List[starter]

    if E > 0:
        print("Moving forward!")
        starter = Max
    else:
        prob = math.exp(E / T)
        if random.random() < prob:
            starter = Max

    T = T * alpha

if max(List) != List[starter]:
    print("Stuck at local maxima!")
    print(max(List), List[starter], "pos: ", starter)
else:
    print("Global Maxima!")