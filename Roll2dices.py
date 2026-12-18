import random

while True:
    choice = input("ENter the (y,n) :").lower()
    

    if(choice =='y'):
        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)
        print(f"the dice number is ({dice1},{dice2})")

    elif (choice == 'n'):
     print("Thanks for playing ")
     break

    else:
     print("Envaild enter :")

    

