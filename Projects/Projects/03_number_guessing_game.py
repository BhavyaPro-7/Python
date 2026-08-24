import random

lowest_range=1
highest_range=100

answer= random.randint(lowest_range,highest_range)
guesses=0

print("Welcome to python's number guessing game!🎯")
print(f"Select a number between {lowest_range} and {highest_range}")

while True:
    try:
        users_guess=int(input("Enter your guess: "))
    except ValueError:
        print("Invalid input!!")
        print(f"Please, select a number between {lowest_range} and {highest_range}")
        continue
    if users_guess<lowest_range or users_guess>highest_range:
        print(f"Please, select a number between {lowest_range} and {highest_range}")
        continue   

    guesses+=1

    if users_guess>answer:
        print("Go Lower⬇⬇")
        
    elif users_guess<answer:
        print("Go higher⬆⬆")
    
    else:
        print("Correct Guess!😊😎🔥")
        break
print("-"*50)
print(f"Congragulations!!🎊🎊🎉🎊🎊\nYou guessed in {guesses} attempts")