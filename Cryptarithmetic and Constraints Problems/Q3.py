Avail = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

S1 = "TWO"
S2 = "TWO"
OUT = "FOUR"

S1_List = list(reversed(S1))
S2_List = list(reversed(S2))
OUT_List = list(reversed(OUT))

Total = set(S1_List + S2_List + OUT_List)
Dict_Vals = {char: None for char in Total}

Q_len = max(len(S1), len(S2))
if len(OUT) > Q_len:
    Dict_Vals[OUT[0]] = 1
    if 1 in Avail:
        Avail.remove(1)

def Func(S1, S2, OUT, Avail, Dict_Vals, carry=0):
    if len(S1) == 0:
        if carry == 0:
            print("Solution Found:\n")
            print("Final Mapping:", Dict_Vals)
        return

    I1 = S1[0]
    I2 = S2[0]
    O = OUT[0]

    remaining_S1 = S1[1:]
    remaining_S2 = S2[1:]
    remaining_OUT = OUT[1:]

    for d1 in Avail if Dict_Vals[I1] is None else [Dict_Vals[I1]]:
        if Dict_Vals[I1] is None:
            Dict_Vals[I1] = d1
            try:
                Avail.remove(d1)
            except:
                pass

        for d2 in Avail if Dict_Vals[I2] is None else [Dict_Vals[I2]]:
            if Dict_Vals[I2] is None:
                Dict_Vals[I2] = d2
                try:
                    Avail.remove(ds)
                except:
                    pass

            total = d1 + d2 + carry
            result_digit = total % 10
            next_carry = total // 10

            if Dict_Vals[O] is None:
                if result_digit in Avail:
                    Dict_Vals[O] = result_digit
                    Avail.remove(result_digit)
                    Func(remaining_S1, remaining_S2, remaining_OUT, Avail[:], Dict_Vals.copy(), next_carry)
                    Avail.append(result_digit)
                    Dict_Vals[O] = None
            elif Dict_Vals[O] == result_digit:
                Func(remaining_S1, remaining_S2, remaining_OUT, Avail[:], Dict_Vals.copy(), next_carry)

            if Dict_Vals[I2] == d2:
                Dict_Vals[I2] = None
                Avail.append(d2)

        if Dict_Vals[I1] == d1:
            Dict_Vals[I1] = None
            Avail.append(d1)

# Start solving
Func(S1_List, S2_List, OUT_List, Avail[:], Dict_Vals.copy(), 0)