def parse_num(x):
    return float(x) if "." in x else int(x)


def read_matrix(prompt_size, prompt_matrix):
    rows, cols = map(int, input(prompt_size).split())
    print(prompt_matrix)
    matrix = [list(map(parse_num, input().split())) for _ in range(rows)]
    return rows, cols, matrix


def print_matrix(matrix):
    print("The result is:")
    for row in matrix:
        print(" ".join(str(val) for val in row))


def transpose_matrix(matrix, mode):
    r, c = len(matrix), len(matrix[0])
    if mode == "1":
        return [[matrix[j][i] for j in range(r)] for i in range(c)]
    elif mode == "2":
        return [[matrix[r - 1 - j][c - 1 - i] for j in range(r)] for i in range(c)]
    elif mode == "3":
        return [row[::-1] for row in matrix]
    elif mode == "4":
        return matrix[::-1]


def get_minor(matrix, row, col):
    return [r[:col] + r[col + 1:] for i, r in enumerate(matrix) if i != row]


def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    det = 0
    for c in range(n):
        det += ((-1) ** c) * matrix[0][c] * determinant(get_minor(matrix, 0, c))
    return det


def inverse_matrix(matrix):
    det = determinant(matrix)
    if det == 0:
        return None
    n = len(matrix)
    if n == 1:
        return [[1 / det]]
    cofactors = [
        [((-1) ** (r + c)) * determinant(get_minor(matrix, r, c)) for c in range(n)]
        for r in range(n)
    ]
    adjugate = transpose_matrix(cofactors, "1")
    return [[round(val / det, 2) for val in row] for row in adjugate]


while True:
    print("1. Add matrices")
    print("2. Multiply matrix by a constant")
    print("3. Multiply matrices")
    print("4. Transpose matrix")
    print("5. Calculate a determinant")
    print("6. Inverse matrix")
    print("0. Exit")
    choice = input("Your choice: ")

    if choice == "0":
        break
    elif choice == "1":
        r1, c1, m1 = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        r2, c2, m2 = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if r1 != r2 or c1 != c2:
            print("The operation cannot be performed.\n")
        else:
            res = [[m1[i][j] + m2[i][j] for j in range(c1)] for i in range(r1)]
            print_matrix(res)
            print()
    elif choice == "2":
        r, c, m = read_matrix("Enter size of matrix: ", "Enter matrix:")
        const = parse_num(input("Enter constant: "))
        res = [[val * const for val in row] for row in m]
        print_matrix(res)
        print()
    elif choice == "3":
        r1, c1, m1 = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        r2, c2, m2 = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if c1 != r2:
            print("The operation cannot be performed.\n")
        else:
            res = [
                [sum(m1[i][k] * m2[k][j] for k in range(c1)) for j in range(c2)]
                for i in range(r1)
            ]
            print_matrix(res)
            print()
    elif choice == "4":
        print("1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        mode = input("Your choice: ")
        r, c, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        print_matrix(transpose_matrix(m, mode))
        print()
    elif choice == "5":
        r, c, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        if r != c:
            print("The operation cannot be performed.\n")
        else:
            print("The result is:")
            print(determinant(m))
            print()
    elif choice == "6":
        r, c, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        if r != c:
            print("The operation cannot be performed.\n")
        else:
            inv = inverse_matrix(m)
            if inv is None:
                print("This matrix doesn't have an inverse.\n")
            else:
                print_matrix(inv)
                print()