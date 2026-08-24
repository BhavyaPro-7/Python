# Iterables an object/collection that can return its elements one at a time,
#              allowing it to be iterated over in a loop 

numbers= [1,2,3,4,5,6,7,8,9,10]
for num in numbers: # reversed(numbers) \\ 
    print(num, end=" ");
# Here num is the iterator
print()
my_dictionary = {
    "A":"1",
    "B":"2",
    "C":"3",
    "D":"4"
}
# for key in my_dictionary:
#     print(key)

# for value in my_dictionary.values():
#     print(value)

for key,value in my_dictionary.items():
    print(f"{key} : {value}")



# Mambership operators = in / not in