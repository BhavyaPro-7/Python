# Concsession Stand Program

menu={
    "pizza":400,
    "burger":300,
    "popcorn":350,
    "coke":150,
    "sprite":150,
    "pepsi":150,
    "hotdog":290,
}
total=0
cart=[]
print("--------Menu--------")
for key,value in menu.items():
    print(f"{key:10} : ₹{value:.2f}")

while True:
    food=input("Select an item(q to Quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("------Your Cart--------")
print("You bought")
for item in cart:
    print(item, end=" ")
print()
print("---------Bill----------")
for food in cart:
    total+= menu.get(food)
print(f"Your total bill is ₹{total}")