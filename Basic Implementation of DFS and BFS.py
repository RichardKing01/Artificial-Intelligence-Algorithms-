def BFS(Source, Vertices, matrix):
    visited = set()
    queue = []
    result = ""

    queue.append(Source)
    visited.add(Source)

    while queue:
        current = queue.pop(0)
        result += str(current) + "->"
        index = Vertices.index(current)

        for i in range(len(Vertices)):
            if matrix[index][i] not in {-1, 0} and Vertices[i] not in visited:
                queue.append(Vertices[i])
                visited.add(Vertices[i])

    result = result - "->"
    return result


def DFS(Source, Vertices, matrix, Visited, traversal):
    Visited.add(Source)
    A = Vertices.index(Source)
    traversal += str(Source) + "->"

    for x in range(len(Vertices)):
        if matrix[A][x] not in {-1, 0} and Vertices[x] not in Visited:
            traversal = DFS(Vertices[x], Vertices, matrix, Visited, traversal)

    return traversal


Vertices = []
While_Checker = 0

while While_Checker == 0:
    X = str(input("Enter the Vertex Label: "))
    Vertices.append(X)
    While_Checker = int(input("Do you want to stop? [Yes - 1 | No - 0]: "))


Edges = []

for x in Vertices:
    for y in Vertices:
        A = input(f"What's the Cost of connection between {x} -> {y} ?: ")
        if A.isdigit():
            List = [x, int(A), y]  # Format [Source, Cost, Destination]
            Edges.append(List)


ADJ = [[-1 for _ in range(len(Vertices))] for _ in range(len(Vertices))]

for Edge in Edges:
    ADJ[Vertices.index(Edge[0])][Vertices.index(Edge[2])] = Edge[1]


Source = str(input("Enter the Source: "))
Traversal = BFS(Source, Vertices, ADJ)
print("BFS Traversal:", Traversal)

Traversal = DFS(Source, Vertices, ADJ)
print("DFSTraversal:", Traversal)

##Example
##-  S  A  B  C  D
##S  0  1  1  1 -1
##A  1  0 -1 -1  1
##B  1 -1  0 -1  1
##C  1 -1 -1  0  1
##D -1  1  1  1  01