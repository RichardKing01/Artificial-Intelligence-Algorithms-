import random

def ModBinary(List, Highest, vision, Lower, Upper):
    """Modified Binary Search to check if a higher value exists within vision range."""
    print("Attempting to find the Better using Goggles.")
    print(List[Lower: Upper+1])
    if Lower == Upper:
        return Lower if List[Lower] > Highest else None


    Middle = (Lower + Upper)//2
    if List[Middle] > Highest:
        return Middle
    else:
        x = ModBinary(List, Highest, vision, Lower, Middle)
        y = ModBinary(List, Highest, vision, Middle+1, Upper)

        if x is not None and y is not None:
            return x if List[x] > List[y] else y
        elif x is not None:
            return x
        elif y is not None:
            return y
        else:
            return None

# Hill Climbing Algorithm
vision = 4
List = [random.randint(1, 100) for _ in range(100)]  # Generate random values

print("List:", List)

starter = random.randint(0, 99)  # Ensure a valid index
print("Starting position:", starter, "value:", List[starter])

while True:
    y = max(0, starter - 1)
    z = min(len(List) - 1, starter + 1)

    if List[y] > List[z]:
        Max = y
        a = ModBinary(List, List[y], vision, z, min(z+vision-1, len(List)))
        if a is not None:
            Max = a
    else:
        Max = z
        a = ModBinary(List, List[z], vision, max(0,y-vision+1), y)
        if a is not None:
            Max = a

    if List[Max] > List[starter]:
        print(f"Moving forward to position: {Max}")
        starter = Max
    else:
        print("No better near... Break...")
        break

if max(List) != List[starter]:
    print("Stuck at local maxima!")
    print(f"Global max: {max(List)}, Reached max: {List[starter]}, at position: {starter}")
else:
    print("Global Maxima!")
