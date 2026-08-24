name=input("Enter Your full name: ")
phone_number=input("Enter your phone number")
# Indexing --- 0 1 2 3 4 5 6 7 8 9 
lenght=len(name)
location=name.find("K")
reverse_location=name.rfind("a")
cap=name.capitalize() # capitalizes the first letter of the string
up=name.upper() # capitalizes all the characters in the string
down=name.lower() # lowercases all the characters in the string
num=name.isdigit() # checks the string for any letters and return false if any 
alpha=name.isalpha()# checks the string for any digits and returns false if any 
count=phone_number.count("-")
phone_number=phone_number.replace("-"," ") # very usefull in strings  
print(phone_number)
# print(cap)
# print(location)
# print(lenght)
