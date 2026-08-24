# Collection = single 'Variable' used to store multiple values
# List = [] ordered and changables, duplicates allowed
#Set = {} unordered and immutable, duplicates not allowed, Add/remove is ok
#Tuple = () ordered and unchangeable, duplicates ok, + faster

#LISTS - 👇👇👇👇👇😀😀

fruits= ["apple","banana","orange","coconut"]
print(fruits[3]) # prints the third index
print(fruits[0:3]) # prints till 3rd index
print(fruits[::-1]) #prints everthing backwards

for fruit in fruits:
    print(fruit)
dir(fruits) # To display all the attributes of the collection
help(fruits) # To know more about the collection and it's methods
len(fruits) # To find out the length of the collection
"apple" in fruits # Returns a printable boolean value -- in fuction
fruits[0] = "pineapple" # this will change the values to the index(mutable)

#methods for list  --- 
fruits.append("pineapple") #to place an element at the last of the list use the append method 
fruits.remove("banana") # Removes the element
fruits.insert(0, "apple") # inserts an element on a given index
fruits.sort() # sorts in alphabetical order 
fruits.reverse() # not alphabetical order, reversed in the context of list you typed, 
#for alphabetical order you need to sort() it first and then reverse()
fruits.index("coconut") # returns the index value of that string if present in the list, if not then valueerror will show
fruits.count("banana") # counts the number of items present in the list with the same string


# SETS ---👇👇👇👇👇😀😀 # No duplicates are allowed

cars = {"Bmw","buggati","jaguar","rolls royas"}
# when we print this we will find that it is unordered and will print in random combination
dir(cars) # shows the attributes of the collection
cars.add("F1") # adds an element 
cars.remove("Bmw") # Removes a specitic element
cars.pop() # Removes a random element
cars.clear() # Clears the whole set


# Tupples --- 👇👇👇👇👇😀😀 # faster than lists
books=("Atomic Habits","Can't beat me","Bhagwat Geeta")
dir()
books.count("Bhagwat Geeta")
books.index("Atomic Habits")
books.len()
books.help()
# we can also use 'in' operator and for loops