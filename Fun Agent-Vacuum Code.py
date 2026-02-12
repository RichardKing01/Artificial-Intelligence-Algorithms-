def Vacuum_Cleaner_Setting(RoomA, RoomB, Postion_Of_Cleaner):
    #RoomA and RoomB are boolean: True if Dirty, else Clean
    #Position_Of_Cleaner is a string: set to either "A" or "B" based on whether Vacuum starts in Room-A or Room-B

    Rooms = {"A": RoomA, "B": RoomB}
    POS = Postion_Of_Cleaner

    def Print_Pos(POS, Dict={}):
        print("\n")
        gap  = " "
        print("A" + gap*9 + "|" + gap*9 + "B")

        if POS == "A":
            print("Cleaner" + gap*(3) + "|")

        else:
            print(gap*(10) + "|" + gap*(2) + "Cleaner" )

        if len(Dict) != 0:
            if Dict["A"] and not(Dict["A"]) :
                print("Dirt" + gap*6 + "|")
            elif Dict["B"] and not(Dict["B"]):
                print(gap*(10) + "|" + gap*(3) + "Dirt" )
            elif Dict["A"] and Dict["B"]:
                print(" Dirt" + gap*(5) + "|" + gap*(3) + "Dirt" )
            else:
                pass


        print("\n")

    Print_Pos(POS, Rooms)

    def Clean(room):
        print(f"Room {room} is Dirty... Cleaned!")

    def NoOP(room):
        print(f"Room {room} is clean!! No operation!")

    def Left():
        POS = "A"
        print("Vacuum Cleaner in Room A!")
        if Rooms["A"]:
            Clean("A")
        else:
            NoOP("A")
        return POS

    def Right():
        POS = "B"
        print("Vacuum Cleaner in Room B!")
        if Rooms["B"]:
            Clean("B")
        else:
            NoOP("B")
        return POS


    if POS == "A":
        POS = Left()
        print("\nMoved Right!")
        POS = Right()

    else:
        POS = Right()
        print("\nMoved Left!")
        POS = Left()

    print(f"Current Position of Vacuum Cleaner is: {POS}")
    Print_Pos(POS)

##Vacuum_Cleaner_Setting(True, False, "A")
Vacuum_Cleaner_Setting(True, True, "A")