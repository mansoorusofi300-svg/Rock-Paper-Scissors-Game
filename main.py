from pickle import TRUE
import random

# steps
# 1) liste option => s:sang, k:kaqaz, q:qeichi
# 2) entekhabe karbar
# 3) entekhab pc -> random
# 4) moqayese => ki baranda
# 5) Tekrar

user_score = 0
pc_score = 0
run = TRUE

options = ["s", "k", "q"]

while run:

    # step 2
    print("s: sang, k: kaqaz, q: qeichi")
    user_choice = input("lotfan az beine mavarede robero yaki intakhab kon:")

    # step 3

    pc_choice = random.choice(options)
    print(f"pc choice: {pc_choice}")

    # step
    if user_choice == pc_choice:
        print("mosavi., yek bare daga test kon!")
    elif user_choice == "s":
        if pc_choice == "k":
            pc_score += 1
        else:
            user_score += 1
    elif user_choice == "k":
        if pc_choice == "q":
            pc_score += 1
        else:
            user_score += 1
    elif user_choice == "q":
        if pc_choice == "s":
            pc_score += 1
        else:
            user_score += 1
        print(f"user: {user_score} - pc: {pc_score} => berim daste badi")

    if user_score == 3 or pc_score == 3:
        if user_score == 3:
            print("USER bord")
        else:
            print("PC bord")

        run = False
    else:
        print(f"user: {user_score} - pc: {pc_score} => berim daste badi")
