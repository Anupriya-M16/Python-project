#creating a python code on a dice rolling game. 
----------------------------------------------------------------
#This project is a Python dice rolling game that uses the random module to generate numbers between 1 and 6, allowing users to roll the dice multiple times interactively.
----------------------------------------------------------------
import random 
while True: 
    choice= input("Roll the dice? (y/n): ").lower()
    if choice == 'y': 
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f"({die1}, {die2})")
    elif choice == 'n': 
         print("Thanks for Playing!")
         break 
    else: 
        print("Invalid choice!")
