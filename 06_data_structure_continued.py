# Data Structure Continued: 6.1 - 6.3
def remove_duplicates():
    lst = eval(input("Enter list (e.g. [1,1,2,3,4,3,0,0]): "))
    seen = set()
    res = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            res.append(x)
    print(res)

def unit_converter():
    feet = float(input("Length in feet: "))
    choices = ["inches","yards","miles","millimeters","centimeters","meters","kilometers"]
    factors = [12, 1/3, 1/5280, 304.8, 30.48, 0.3048, 0.0003048]
    print("\n".join(f"{i+1}) {name}" for i,name in enumerate(choices)))
    idx = int(input("Choose target unit (1-7): ")) - 1
    print(f"{feet} ft -> {feet * factors[idx]} {choices[idx]}")

def matrix_ops():
    r = int(input("rows: ")); c = int(input("cols: "))
    print("Enter first matrix row by row (space separated):")
    A = [list(map(float, input().split())) for _ in range(r)]
    print("Enter second matrix:")
    B = [list(map(float, input().split())) for _ in range(r)]
    # addition
    C = [[A[i][j] + B[i][j] for j in range(c)] for i in range(r)]
    print("Sum:")
    for row in C: print(row)
    # multiplication (if square or conformable)
    if len(A[0]) == len(B):
        m = len(B)
        P = [[sum(A[i][k]*B[k][j] for k in range(m)) for j in range(len(B[0]))] for i in range(r)]
        print("Product:")
        for row in P: print(row)
    else:
        print("Cannot multiply: incompatible dimensions")

if __name__ == "__main__":
    print("1)Remove duplicates 2)Unit converter 3)Matrix ops")
    c = input("Choose 1-3: ").strip()
    if c == "1": remove_duplicates()
    elif c == "2": unit_converter()
    else: matrix_ops()
