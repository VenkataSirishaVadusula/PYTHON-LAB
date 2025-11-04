# Strings: 4.1 - 4.4
import re

def has_vowel():
    w = input("Enter a word: ").lower()
    print("Contains vowel" if any(ch in "aeiou" for ch in w) else "No vowels")

def alternate_chars():
    s1 = input("First string: ")
    s2 = input("Second string: ")
    if len(s1) != len(s2):
        print("Strings are not the same length")
        return
    res = "".join(a + b for a, b in zip(s1, s2))
    print(res)

def insert_commas():
    n = int(input("Enter integer: "))
    print(f"{n:,}")

def insert_mult_symbols():
    expr = input("Enter algebraic expression: ")
    # Insert '*' between digit and letter or digit and '(' or letter and '('
    expr = re.sub(r'(?<=\d)(?=[A-Za-z(])', '*', expr)
    expr = re.sub(r'(?<=[A-Za-z])(?=\()', '*', expr)
    print("Transformed:", expr)

if __name__ == "__main__":
    print("1)Has vowel 2)Alternate 3)Commas 4)Insert *")
    choice = input("Choose 1-4: ").strip()
    if choice == "1": has_vowel()
    elif choice == "2": alternate_chars()
    elif choice == "3": insert_commas()
    else: insert_mult_symbols()
