# Basic Programs: 1.1 and 1.2
def kg_to_pounds():
    kg = float(input("Weight in kilograms: "))
    print(f"{kg} kg = {kg * 2.2} pounds")

def total_and_average():
    a = float(input("First number: "))
    b = float(input("Second number: "))
    c = float(input("Third number: "))
    total = a + b + c
    average = total / 3
    print(f"Total = {total}, Average = {average}")

if __name__ == "__main__":
    print("1) kg->pounds  2) total & average")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        kg_to_pounds()
    else:
        total_and_average()
