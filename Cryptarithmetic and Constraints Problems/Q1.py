Vertices = []
While_Checker=0
string = input("Enter the vertices with a space in between: ")
Vertices = string.split(" ")
global count
count = 0

print(Vertices)

Edge_Dictionary = {}

for vertex in Vertices:
    print(Vertices)
    string = input(f"Enter the neighbours of {vertex} with a space in between: ")

    if string == "":
        Edge_Dictionary[vertex] = None
    else:
        Edge_Dictionary[vertex] = string.split(" ")
    del string

print("COLOURS")
Colour_Dictionary = {vertex: None for vertex in Vertices}

string = input("Enter the colours with a space in betwen: ")
Colours = string.split(" ")
del string

def Colouring(Colour, Edges, Coloured, string, Vertices):
    if len(Vertices) == 0:
        print(string)
        print("\n\n")
        return

    node = Vertices[0]
    new_Vertices = Vertices[1:]
    Avail = Colours.copy()

    if Edges[node] is not None:
        for neighbour in Edges[node]:
            if Coloured[neighbour] is not None:
                if Coloured[neighbour] in Avail:
                    Avail.remove(Coloured[neighbour])

    if len(Avail) == 0:
        print("Failure")
        print(string)
        print("\n\n")
        return

    elif len(Avail) == 1:
        Coloured[node] = Avail[0]
        string += f"{node} -> {Avail[0]}\n"
        Colouring(Colour, Edges, Coloured, string, new_Vertices)

    elif len(Avail) > 1:
        for x in Avail:
            Coloured_copy = Coloured.copy()
            Coloured_copy[node] = x
            string2 = string + f"{node} -> {x}\n"
            Colouring(Colour, Edges, Coloured_copy, string2, new_Vertices)

Colouring(Colours, Edge_Dictionary, Colour_Dictionary, "", Vertices)