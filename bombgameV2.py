import random as r

x, counter = 0, 0
total_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
bomb_positions = []
decision = 0
roke = False
guesses = []
row = 0
row_1 = [1, 2, 3, 4]
row_2 = [5, 6, 7, 8]
row_3 = [9, 10, 11, 12]
row_4 = [13, 14, 15, 16]


def game_position():
    print(row_1)
    print(row_2)
    print(row_3)
    print(row_4)


def row_check(w):
    if w in row_1:
        row_1[row_1.index(w)] = "O"
    if w in row_2:
        row_2[row_2.index(w)] = "O"
    if w in row_3:
        row_3[row_3.index(w)] = "O"
    if w in row_4:
        row_4[row_4.index(w)] = "O"



num_bombs = int(input("How many bombs? (Less than 16, greater than or equal to 1) "))
money = int(input("How much money do you want to bet? "))

for i in range(num_bombs):
    x = total_nums[r.randint(0, len(total_nums) - 1)]
    bomb_positions.append(int(x))
    total_nums.remove(int(x))

bomb_positions.sort()

for x in range(16 - num_bombs):
    decision = input("Play? ")
    if decision.lower() != "yes":
        roke = True
        break

    option = int(input("Select Position? "))
    if option in guesses:
        print("Please Select a Different number.")
    else:
        guesses.append(option)
    if option in bomb_positions:
        print("You Lost! ")
        game_position()
        break
    else:
        print("No Bomb! ")
        row_check(option)
        game_position()

if(roke == True):
    print("You Made? ", end = " ")
    print(round(money*(len(guesses))/(16-num_bombs) + money, 2))