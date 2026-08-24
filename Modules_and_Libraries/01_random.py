import random
# For a Comprehensive list use the help function
# help(random)


# Some Popular fuctions in Random Library


number=random.randint(1,6) # selects a random integer within the range
deciamlnum=random.random() # This will give a random float number btw 0 and 1
game=("rock","paper","scissors")
choosing=random.choice(game) # this will return a random element from the options in the list,tupple or set
mix = random.shuffle()# This shuffles the sequece of the list,tupple or set