import sys
import random

secret_number = random.randint(1, 100)

while True:
    guess = int(input("Take a bash at guessing the number! Remember, it's only 1-100!: "))  
    
    if guess < secret_number:
        print("Too Low!")
        
    if guess > secret_number:
        print("Too High!")
        
    if guess == secret_number:
        print("Wow! That's Right!")
        sys.exit()
