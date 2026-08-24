# logical operators = evaluate multiple condition(or,and,not)
#                     or = aleast one condition must be True
#                     and = both condition must be True
#                     not = inverts the conditions (not false,not True)


#Conditional Statements = A one-line shortcut for the if-else statement(ternerat operator)
#                               Print or assign one of two values based on a condition
#                                X if condition else Y ---- Formula/Syntax

num = 5
print("Positive" if num>0 else"Negative")
result = "Even" if num%2==0 else "Odd"
print(result)