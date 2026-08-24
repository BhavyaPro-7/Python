columns=int(input("Number of Columns: "))
rows=int(input("Number of Rows: "))
symbol=(input("Enter the symbol to use"))
for x in range(rows):
    for y in range(columns):
        print(symbol,end=" ")
    print()