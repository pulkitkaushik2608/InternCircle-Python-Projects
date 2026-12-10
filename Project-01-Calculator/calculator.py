def calculator():
    try:
        a = float(input("First number: "))
        op = input("Operation (+, -, *, /): ").strip()
        b = float(input("Second number: "))
        if op == "+": result = a + b
        elif op == "-": result = a - b
        elif op == "*": result = a * b
        elif op == "/" and b != 0: result = a / b
        elif op == "/" and b == 0:
            print("Cannot divide by zero."); return
        else:
            print("Invalid operation."); return
        print("Result:", result)
    except ValueError:
        print("Please enter valid numbers.")

def converter():
    print("1 km to miles | 2 miles to km | 3 C to F | 4 F to C | 5 kg to lb | 6 lb to kg")
    try:
        choice = input("Choose conversion: ").strip()
        x = float(input("Value: "))
        formulas = {
            "1": (x * 0.621371, "miles"), "2": (x / 0.621371, "km"),
            "3": (x * 9 / 5 + 32, "F"), "4": ((x - 32) * 5 / 9, "C"),
            "5": (x * 2.20462, "lb"), "6": (x / 2.20462, "kg")
        }
        if choice in formulas:
            value, unit = formulas[choice]
            print(f"{value:.2f} {unit}")
        else: print("Invalid choice.")
    except ValueError: print("Enter a valid number.")

while True:
    print("\n1 Calculator  2 Unit converter  3 Exit")
    option = input("Choose: ").strip()
    if option == "1": calculator()
    elif option == "2": converter()
    elif option == "3": break
    else: print("Invalid choice.")
