#Python Quiz game
questions = ("How many planets are there in the solar system? ",
             "Which is the smallest planet in the solar system? ",
             "Which is the hottest planet in the solar system? ",
             "Which planet has the most amount of moons? ",
             "Which galaxy is the closest to us?")

options = (("A) 9","B) 8","C) 7","D) 10"),
           ("A) Mars","B) Venus","C) Mercury","D) Earth"),
           ("A) Venus","B) Saturn","C) Jupiter","D) Neptune"),
           ("A) Neptune","B) Saturn","C) Jupiter","D) Uranus"),
           ("A) Milky Way","B) Andromeda","C) Triangulum","D) Sombrero "))
answers = ("B","C","A","B","B")
guesses = []
score = 0
question_num = 0   

#Iterating questions one by one
for question in questions:
    print("------------------------------------------------")
    print(question) 
    for option in options[question_num]:
        print(option)
    guess=input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score+=1
        print("Correct!")
    else:
        print("Incorrect")
        print(f"{answers[question_num].upper()} is the correct answer!")
    question_num+=1
print("------------------------------------------------")
print("Answers: ",end=" ")
for answer in answers:
    print(answer.upper(),end=" ")
print()
print("Guesses: ",end=" ")
for guess in guesses:
    print(guess.upper(),end=" ")
print()
print("------------------------------------------------")
print(f"Your Score is {score}/5")