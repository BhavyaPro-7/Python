while True:
    unit = input("Enter unit (K or C ): ").lower()
    try:
        temp = float(input("Enter temperature: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    if unit == "k":
        if temp < 0:
            print("Invalid temperature in Kelvin")
        else:
            output = temp - 273.15
            print(f"Converted temperature: {output} °C")
    elif unit == "c":
        output = temp + 273.15
        print(f"Converted temperature: {output} K")
    else:
        print("Invalid unit")
    ask = input("Continue? (y/n): ").lower()
    if ask == "n":
        break