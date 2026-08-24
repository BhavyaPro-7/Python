# Typecasting = the process of converting a variable form from one data type to another data type
#               str(), int(), float(), bool(); 
name="Bhavya"
age=17
gpa=3.2
is_student=True

# print(type(name))

#float to int
gpa = int(gpa)
print(gpa)
print(type(age))
print("-----------------------------------------------------------------------")

#int to float
# age=float(age)
# print(age) 
# print(type(age))
# print("-----------------------------------------------------------------------")

#int to string
age=str(age)
age+="1"
print(age)
print(type(age))
print("-----------------------------------------------------------------------")

#str to boolean
name=bool(name)
print(name)
print(type(name))
print("-----------------------------------------------------------------------")
# if string is empty then bool gives false, if anything else is in the string then bool gives true