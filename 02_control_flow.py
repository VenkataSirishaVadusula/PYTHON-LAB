# Control Flow: 2.1 and 2.2
def print_sequence():
    for x in range(8, 90, 3):
        print(x, end=" ")
    print()

def repeat_name():
    name = input("Your name: ")
    times = int(input("How many times to print it: "))
    for _ in range(times):
        print(name)

if __name__ == "__main__":
    print("1) Print sequence  2) Repeat name")
    if input("Choose 1 or 2: ").strip() == "1":
        print_sequence()
    else:
        repeat_name()
