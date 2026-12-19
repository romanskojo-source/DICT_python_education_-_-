def parse_num(s):
    return float(s) if "." in s else int(s)

def read_matrix(label="", size_prompt=None):
    prompt = size_prompt or (f"Enter size of {label}matrix: > " if label else "Enter size of matrix: > ")
    n, m = map(int, input(prompt).split())
    print(f"Enter {label}matrix:" if label else "Enter matrix:")
    rows = [list(map(parse_num, input("> ").split())) for _ in range(n)]
    return rows, n, m

def print_matrix(mat):
    print("The result is:")
    for row in mat:
        print(" ".join(str(x) for x in row))

def transpose_matrix(mat, n, m, mode):
    if mode == "1":
        return [[mat[i][j] for i in range(n)] for j in range(m)]
    if mode == "2":
        return [[mat[n - 1 - i][m - 1 - j] for i in range(n)] for j in range(m)]
    if mode == "3":
        return [row[::-1] for row in mat]
    return mat[::-1]

def minor(mat, row, col):
    return [r[:col] + r[col + 1:] for idx, r in enumerate(mat) if idx != row]

def determinant(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    return sum(((-1) ** c) * mat[0][c] * determinant(minor(mat, 0, c)) for c in range(n))

def format_inv_val(val):
    if abs(val) < 1e-12:
        return "0"
    truncated = int(val * 100) / 100
    if truncated == 0:
        return "0"
    return str(truncated)

def inverse_matrix(mat):
    n = len(mat)
    det = determinant(mat)
    if det == 0:
        return None
    if n == 1:
        return [[format_inv_val(1 / det)]]
    cofactors = [
        [((-1) ** (r + c)) * determinant(minor(mat, r, c)) for c in range(n)]
        for r in range(n)
    ]
    adjugate = transpose_matrix(cofactors, n, n, "1")
    return [[format_inv_val(adjugate[r][c] / det) for c in range(n)] for r in range(n)]

while True:
    print("1. Add matrices")
    print("2. Multiply matrix by a constant")
    print("3. Multiply matrices")
    print("4. Transpose matrix")
    print("5. Calculate a determinant")
    print("6. Inverse matrix")
    print("0. Exit")
    choice = input("Your choice: > ")
    if choice == "0":
        break
    elif choice == "1":
        a, n1, m1 = read_matrix("first ")
        b, n2, m2 = read_matrix("second ")
        if n1 != n2 or m1 != m2:
            print("The operation cannot be performed.")
        else:
            print_matrix([[a[i][j] + b[i][j] for j in range(m1)] for i in range(n1)])
    elif choice == "2":
        a, n, m = read_matrix()
        c = parse_num(input("Enter constant: > "))
        print_matrix([[a[i][j] * c for j in range(m)] for i in range(n)])
    elif choice == "3":
        a, n1, m1 = read_matrix("first ")
        b, n2, m2 = read_matrix("second ")
        if m1 != n2:
            print("The operation cannot be performed.")
        else:
            res = [
                [sum(a[i][k] * b[k][j] for k in range(m1)) for j in range(m2)]
                for i in range(n1)
            ]
            print_matrix(res)
    elif choice == "4":
        print("\n1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        mode = input("Your choice: > ")
        a, n, m = read_matrix(size_prompt="Enter matrix size: > ")
        print_matrix(transpose_matrix(a, n, m, mode))
    elif choice == "5":
        a, n, m = read_matrix(size_prompt="Enter matrix size: > ")
        if n != m:
            print("The operation cannot be performed.")
        else:
            print("The result is:")
            print(determinant(a))
    elif choice == "6":
        a, n, m = read_matrix(size_prompt="Enter matrix size: > ")
        inv = inverse_matrix(a) if n == m else None
        if inv is None:
            print("This matrix doesn't have an inverse.")
        else:
            print_matrix(inv)
    print()