# OOP Continued: 11.1 - 11.2
class Pow:
    def __init__(self, x, n):
        self.x = x; self.n = n
    def compute(self):
        return self.x ** self.n

class ReverseWords:
    def __init__(self, s):
        self.s = s
    def reverse(self):
        return " ".join(self.s.split()[::-1])

if __name__ == "__main__":
    p = Pow(2,10); print("2^10 =", p.compute())
    rw = ReverseWords("This is a test"); print("Reversed words:", rw.reverse())
