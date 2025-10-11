#Rock Paper Scissor Game
import random
user_choice=int(input("Enter your choice : Type 0 for Rock,1 for Paper,2 for Scissor."))
computer_choice=random.randint(0,2)
print("Computer chose:")
print(computer_choice)
if user_choice>=3 or user_choice<0:
    print("you entered invalid number")
else:
    if computer_choice==user_choice:
        print("It's a draw")
    elif computer_choice==0 and user_choice==2:
        print("you lose")
    elif computer_choice==2 and user_choice==0:
        print("you win")
    elif computer_choice>user_choice:
        print("you lose")
    elif user_choice>computer_choice:
       print("you win")
    else:
        print("no choice")