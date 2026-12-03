import random
'''
Snake = 1
Water = -1
Gun = 0
'''

computer = random.choice([1 , -1 , 0])
youstr = input("Enter your choice : ")
youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1 : "Snake" , -1 : "Water" , 0 : "Gun"}
you = youdict[youstr]

print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}")

if(computer == you):
    print("It's a draw!")

else:
    if(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 1 and you == 0):
        print("You win!")

    elif(computer == -1 and you == 1):
        print("You win!")

    elif(computer == -1 and you == 0):
        print("You lose!")

    elif(computer == 0 and you == -1):
        print("You win!")

    elif(computer == 0 and you == 1):
        print("You lose!")

    else:
        print("Something went wrong")    

        