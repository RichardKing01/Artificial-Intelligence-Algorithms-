class Symbol:
    def __init__(self, val=None):
        if type(val) == list:
            self.val = val
        else:
            self.val = [0,1] if val == None else [val]

    def __and__(self, two):
        List = []
        for x in self.val:
            for y in two.val:
                List.append(x&y)
        Ret = Symbol(List)
        del List
        return Ret

    def __or__(self, two):
        List = []
        for x in self.val:
            for y in two.val:
                List.append(x|y)
        Ret = Symbol(List)
        del List
        return Ret

    def __xor__(self, two):
        List = []
        for x in self.val:
            for y in two.val:
                List.append(x^y)
        Ret = Symbol(List)
        del List
        return Ret

    def __invert__(self):
         return Symbol([0 if x == 1 else 1 for x in self.val])

    def implies(self, two):
        X = ~self
        return X | two

    def bi_directional_implies(self,two):
        X = self.implies(two)
        Y = two.implies(self)
        X = X & Y
        return X

    def __str__(self):
        return str(self.val)

def Wrapper(*Symbols):
    count = 0
    if len(Symbols) == 3:

        for x in Symbols[0].val:
            for y in Symbols[1].val:
                print(f"{x}\t{y}\t{Symbols[2].val[count]}")
                count+=1


P = Symbol()
Q = Symbol()
R = Symbol()

Out = (~P).implies(Q)
print("P\tQ\t~P->Q")
Wrapper(P,Q,Out)

print("\n\n")

Out = (~P) & (~Q)
print("P\tQ\t~P∧~Q")
Wrapper(P,Q,Out)

print("\n\n")

Out = (~P) | (~Q)
print("P\tQ\t~P∨~Q")
Wrapper(P,Q,Out)

print("\n\n")

Out = (~P).implies(~Q)
print("P\tQ\t~P->~Q")
Wrapper(P,Q,Out)

print("\n\n")

Out = (~P).bi_directional_implies(~Q)
print("P\tQ\t~P<->~Q")
Wrapper(P,Q,Out)

print("\n\n")

X = (P|Q)
print("P\tQ\tP|Q")
Wrapper(P,Q,X)
print("\n")
print("P\tQ\t~P->Q")
Y = ((~P).implies(Q))
Wrapper(P,Q,Y)
print("\n")
Out = X & Y
print("P∨Q\t~P->Q\t(P∨Q)∧(~P->Q)")
Wrapper(X,Y,Out)

print("\n\n")

X = P|Q
print("P\tQ\tPVQ")
Wrapper(P,Q,X)
Out = X.implies(~R)
print("\n")
print("PVQ\tR\t((P∨Q)→~R)")
Wrapper(X,R,Out)

print("\n\n")

X = (P | Q).implies(~R)
Y = (~P & ~Q).implies(~R)
Out = X.bi_directional_implies(Y)

print("P∨Q)→~R || (~P∧~Q)→~R || (((P∨Q)→~R)↔((~P∧~Q)→~R))")
Wrapper(X,Y,Out)


print("\n\n")

X = P.implies(Q) & Q.implies(R)
Y = P.implies(R)
Out = X.implies(Y)

print("(P→Q)∧(Q→R)) || (P→R) || (((P→Q)∧(Q→R))→(P→R))")
Wrapper(X,Y,Out)

print("\n\n")

X = P.implies(Q | R)
Y = ~P & ~Q & ~R
Out = X.implies(Y)

print("P→(Q∨R) || (~P∧~Q∧~R) || (((P→(Q∨R))→(~P∧~Q∧~R)))")
Wrapper(X,Y,Out)
