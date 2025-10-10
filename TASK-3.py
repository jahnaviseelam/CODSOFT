#Password Generator
import random
import string
choice = input("Do you want to (1) Enter your password or (2) Generate a random password? Enter 1 or 2: ")

if choice == "1":
    password = input("Enter your password: ")
    print("Your Password is:", password)
    
elif choice == "2":
    length = int(input("Enter the desired password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    print("Generated Password:", password)
    
else:
    print("Invalid choice")
    