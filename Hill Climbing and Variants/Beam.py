import random

# Generate list and starting position
List = [random.randint(1, 100) for _ in range(100)]
print(List)
starter = random.randint(0, 99)
print("Starting position:", starter)

# Initialization
Focus = [starter]
k = 3
Closed = []

while True:
    Values = [List[x] for x in Focus]  # Update Values on each iteration

    if max(List) in Values:  # Stop when the max value is reached
        break

    if len(Focus) == 0:  # Stop if we have nowhere to go
        break

    if len(Focus) == k:
        New = []
        for x in range(k):
            a = Focus[x] - 1 if (Focus[x] - 1) > -1 else None
            b = Focus[x] + 1 if Focus[x] + 1 < 100 else None
            Max = None

            if a is None and b is not None:
                Max = b
            elif b is None and a is not None:
                Max = a
            elif b is not None and a is not None:
                Max = a if List[a] > List[b] else b

            if Max is not None and Max not in Closed and Max not in Focus:
                Closed.append(Focus[x])
                New.append(Max)
            else:
                Closed.append(Focus[x])
        Focus = New

    else:
        x = 0  # Start from the first index
        while len(Focus) < k and x < len(Focus):
            a = Focus[x] - 1 if Focus[x] - 1 > -1 else None
            b = Focus[x] + 1 if Focus[x] + 1 < 100 else None
            Max = None

            if a is None and b is not None:
                Focus.append(b)
            elif b is None and a is not None:
                Focus.append(a)
            elif b is not None and a is not None:
                Max = a if List[a] > List[b] else b
                Focus.append(Max)
                if len(Focus) < k and Max != b:
                    Focus.append(b)

            x += 1

            if len(Focus) >= k:
                break

if max(List) not in [List[x] for x in Focus]:
    print("Stuck at local maxima!")
    print(max(List))
    print(Closed)
else:
    print("Global Maxima!")
    print(Closed)

