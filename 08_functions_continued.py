# Functions Continued: 8.1 - 8.4
import math

def root(x, n=2):
    return x ** (1.0 / n)

def primes(n=100):
    res = []
    candidate = 2
    while len(res) < n:
        isprime = all(candidate % p for p in res if p * p <= candidate)
        if isprime:
            res.append(candidate)
        candidate += 1
    return res

def merge_sorted(a, b):               # (a) using sort
    return sorted(a + b)

def merge_sorted_no_sort(a, b):      # (b) two-pointer merge
    i = j = 0
    res = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i]); i += 1
        else:
            res.append(b[j]); j += 1
    res.extend(a[i:]); res.extend(b[j:])
    return res

def can_form_from(word, candidate):
    from collections import Counter
    w = Counter(word)
    c = Counter(candidate)
    return all(c[ch] <= w.get(ch,0) for ch in c)

if __name__ == "__main__":
    print("root(27,3):", root(27,3))
    print("first 10 primes:", primes(10))
    print("merge sort:", merge_sorted([1,3,5],[2,4]))
    print("merge no sort:", merge_sorted_no_sort([1,3,5],[2,4,6]))
    w = input("Enter a word to form smaller words from: ")
    candidates = input("Enter candidate words (comma separated): ").split(",")
    candidates = [c.strip() for c in candidates if c.strip()]
    print([c for c in candidates if can_form_from(w, c)])
