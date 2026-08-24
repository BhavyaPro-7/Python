# Rock,Paper's and Scissors
import random

options=["rock","paper","scissors"]
player_wins = 0
ties = 0
losses = 0
while True:
    computer = random.choice(options)
    player = None
    while player not in options:
        player = input("Rock🤘, Paper🧻 or Scissors ✂: ").lower()

    print(f"Player:{player}")
    print(f"Computer:{computer}")

    if player == computer:
        print("Tie!")
        ties +=1
    elif (
        (player == "rock" and computer == "paper") or
        (player == "paper" and computer == "scissors") or 
        (player == "scissors" and computer == "rock")):
        print("You Lose!")
        losses +=1
    else:
        player_wins +=1
        print("You Win!")
    
    if input("---------Enter Q to quit , or anything else to Continue------").lower() == "q":
        break
    else:
        continue
print("-------------Thanks For playing!------------")
print(f"Wins   : {player_wins}")
print(f"Losses : {losses}")
print(f"Ties   : {ties}")
print("---------------------------------------------")