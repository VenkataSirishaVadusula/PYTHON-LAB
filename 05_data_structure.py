# Data structure: 5.1 - 5.3
import random

def random_list_stats():
    lst = [random.randint(1, 100) for _ in range(20)]
    print("List:", lst)
    avg = sum(lst) / len(lst)
    print("Average:", avg)
    s = sorted(lst)
    print("Min:", s[0], "Max:", s[-1])
    if len(s) >= 2:
        print("2nd Min:", s[1], "2nd Max:", s[-2])
    evens = sum(1 for x in lst if x % 2 == 0)
    print("Even count:", evens)

def factors():
    n = int(input("Integer: "))
    facs = [i for i in range(1, n+1) if n % i == 0]
    print("Factors:", facs)

def longest_zero_run():
    arr = [random.randint(0,1) for _ in range(100)]
    maxrun = run = 0
    for v in arr:
        if v == 0:
            run += 1
            if run > maxrun: maxrun = run
        else:
            run = 0
    print("Array sample (first 30):", arr[:30])
    print("Longest run of zeros:", maxrun)

if __name__ == "__main__":
    print("1)Random list stats 2)Factors 3)Longest zero run")
    c = input("Choose 1-3: ").strip()
    if c == "1": random_list_stats()
    elif c == "2": factors()
    else: longest_zero_run()
