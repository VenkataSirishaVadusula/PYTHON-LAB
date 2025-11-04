# Functions: 7.1 - 7.4
def sum_digits(num):
    return sum(int(d) for d in str(abs(int(num))))

def first_diff(s1, s2):
    n = min(len(s1), len(s2))
    for i in range(n):
        if s1[i] != s2[i]:
            return i
    return -1 if len(s1) == len(s2) else n

def number_of_factors(n):
    n = abs(int(n))
    cnt = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            cnt += 1 if i * i == n else 2
        i += 1
    return cnt

def is_sorted(lst):
    return all(lst[i] <= lst[i+1] for i in range(len(lst)-1))

if __name__ == "__main__":
    print("Demo of functions")
    print("sum_digits(12345):", sum_digits(12345))
    print("first_diff('abc','abx'):", first_diff("abc","abx"))
    print("number_of_factors(36):", number_of_factors(36))
    print("is_sorted([1,2,2,3]):", is_sorted([1,2,2,3]))
