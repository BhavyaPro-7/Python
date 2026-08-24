# for loops = execute a block of code a fixed number of times.
#               you can iterate over a range, string, sqequence,ect.


#Range function👇👇👇
for x in range(1,11,2):
    print(x)

#Reversed range function👇👇👇
for counter in reversed(range(1,11)):
    print(counter)

# Using it for going throught every string index👇👇👇
credit_card_number="1234-5678-91011"
for x in credit_card_number:
    print(x)

#Skipping one number 👇👇👇
for x in range(1,21):
    if x == 13:
        continue #this will skip this iteration
    else:
        print(x) 
