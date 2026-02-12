variables = ['A', 'B', 'C'] # Variable names
domains = { #What colours can they utilise
    'A': ['Red', 'Green', 'Blue'],
    'B': ['Red', 'Green', 'Blue'],
    'C': ['Red', 'Green', 'Blue']
}

neighbours = { # Neighbours
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B']
}

Constraints = ["A != B", "B != C", "A != C"] # The constraints, probably you can automate  this if you can get the neughbours set up
Queue = []
Queries = ["!="]

print("Domains before cleanup!")
print(domains)

for x in range(len(Constraints)):
    List = Constraints[x].split(" ")
    for y in range(len(List)):
        if List[y] in Queries:
            List[y] = Queries.index(List[y])
    Queue.append(tuple(List))

for x in range(len(Queue)):
    Queue.append(Queue[x][::-1])

print(Queue)
Queue = Queue[::-1]
Queue_Copy = Queue.copy()

def Revise(A, Action, B, Domains, Neighbours):
    revised = False
    Remove = []
    for x in Domains[A]:
        if (Action == 0):
            if all(x == y for y in Domains[B]):
                Remove.append(x)

    if Remove:
        revised = True
        for x in Remove:
            Domains[A].remove(x)
    return revised

def AC3(domains, neighbours, Queue):
    while Queue:
        if len(Queue[0]) == 3:
            (Xi, Action, Xj) = Queue.pop()
            Value = 0
        else:
            (Xi, Action, Xj, Value) = Queue.pop()

        if Revise(Xi, Action, Xj, domains, neighbours):
            if len(domains[Xi]) == 0:
                return False
            for neighbour in [x for x in neighbours[Xi] if x != Xj]:
                for Query in Queue_Copy:
                    if Query[0] == neighbour and Query[2] == Xi:
                        Queue.append(Query)
    return True

Colour_Dictionary = {vertex: None for vertex in list(domains.keys())}

def Colouring(domains, neighbours, Colour_Dictionary, assignment_str="", Vertices=[]):
    if len(Vertices) == 0:
        print("Solution:")
        print(assignment_str)
        print("\n")
        return

    node = Vertices[0]
    new_Vertices = Vertices[1:]
    Avail = domains[node].copy()  # Use a copy to avoid modifying original domains

    if neighbours[node] is not None:
        for neighbour in neighbours[node]:
            if Colour_Dictionary[neighbour] is not None:
                if Colour_Dictionary[neighbour] in Avail:
                    Avail.remove(Colour_Dictionary[neighbour])

    if not Avail:
        print("Failure:")
        print(assignment_str)
        print("\n")
        return

    elif len(Avail) == 1:
        Colour_Dictionary[node] = Avail[0]
        assignment_str += f"{node} -> {Avail[0]}\n"
        Colouring(domains, neighbours, Colour_Dictionary, assignment_str, new_Vertices)

    else:
        for color in Avail:
            Colour_Dictionary_copy = Colour_Dictionary.copy()
            Colour_Dictionary_copy[node] = color
            string2 = assignment_str + f"{node} -> {color}\n"
            Colouring(domains, neighbours, Colour_Dictionary_copy, string2, new_Vertices)


if AC3(domains, neighbours, Queue):
    print("\n\nDomains after cleanup!")
    print(domains)
    Colouring(domains, neighbours, Colour_Dictionary, "", list(domains.keys()))
