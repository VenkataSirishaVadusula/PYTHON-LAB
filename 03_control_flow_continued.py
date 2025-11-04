# Control Flow Continued: 3.1, 3.2, 3.3
import random, math

def triangle():
    h = int(input("Height of triangle: "))
    for i in range(1, h+1):
        print("*" * i)

def guess_number():
    n = random.randint(1, 10)
    guess = int(input("Guess a number between 1 and 10: "))
    print("Correct!" if guess == n else f"Wrong — the number was {n}")

def close_check():
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print("Close" if abs(a - b) <= 0.001 else "Not close")

if __name__ == "__main__":
    print("1) Triangle 2) Guess 3) Close check")
    c = input("Choose 1/2/3: ").strip()
    if c == "1": triangle()
    elif c == "2": guess_number()
    else: close_check()
