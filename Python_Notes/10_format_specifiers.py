# format specifiers = {value:flags} format a value based on what
#                     flags are insterted 

#.(number)f = round to that many decimal places (fixed point)
#:(number) = allocate that many spaces
#:03 = allocate and zero pad that many spaces
#:< = left justify
#:> = right justify 
#:^ = Centre allign
#:+ = use a plus sign to indicate positive value
#:= = place to sign the leftmost position
#: = insert space before positive numbers
#:, = comma seperator

Price1=3.14159
Price2=987.65
Price3=12.45
print(f"Price 1 is ${Price1:+,.2f}")
print(f"Price 2 is ${Price2:+,.2f}")
print(f"Price 3 is ${Price3:+,.2f}")
