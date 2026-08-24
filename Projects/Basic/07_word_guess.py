word = "JACK"
i=0
k=0
display = "____"
print(display)
while True:
    guess = input("Guess a Letter you think is in the word: ").upper()
    if guess in word:
        print(f"There is a {guess}")
        for letter in word:
            i+=1
        

    else:
        print(f"{guess} was not found")
    i+=1
    if i%5 == 0:
        ans = input("Try to guess the whole word: ").upper()
        if ans == word:
            break
    