fruits=["apple","banana","pair","strawberry"]
vegetables=["tomato","cucumber","capsicum","pumpkin"]
fast_foods=["pizza","burger","hotdog","sandwhich"]

food=[fruits,vegetables,fast_foods]
# print("food")
# for list in food:
#     print(f"{list}\n")

for list in food:
    for item in list:
        print(item,end=" ")
    print()

# we can replace [] with () for 2d-tuples