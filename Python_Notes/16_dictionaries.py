# dictionary = a collection of {key:value} pairs
#               ordered and changeable. No duplicates

capitals = {"USA":"Washington DC",
            "India":"New Delhi",
            "China":"Beijing",
            "Russia":"Moscow"}

# dir(capitals)
# help(capitals)
# print(capitals.get("USA")) # Gives the value after key
if capitals.get("India"):
    # print("Yes")
    pass
else:
    # print("No")
    pass

capitals.update({"Germany":"Berlin"})#This updates the dictionary, but you can also use to change existing things.

capitals.pop("China") #Removes the key value pair 
capitals.popitem() #Removes the last key-value pair in the dictionary

# capitals.clear() this will clear the dictionary
keys=capitals.keys #printing keys will return all the keys in the dictionary

# also you can use a for loop to get to every key in a dictionary
for key in capitals.keys():
    # print(key)
    pass

value=capitals.values()#Similarly this will give you all the values 

items=capitals.items() # this gives an 2D list of tuples items = [(key:value),(),()]
# print(items)

for key,value in capitals.items():
    print(f"{key}:{value}")