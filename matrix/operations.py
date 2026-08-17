def check(A, B):
    if len(A) != len(B) or any(len(A[i]) != len(B[i]) for i in range(len(A))):
        raise ValueError("Matrices must have the same dimensions.")


def add(A, B):
    check(A, B)
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def sub(A, B):
    check(A, B)
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scalar(A, k):
    return [[A[i][j] * k for j in range(len(A[0]))] for i in range(len(A))]


def transpose(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def determinant(A):
    n = len(A)
    if any(len(row) != n for row in A):
        raise ValueError("Determinant requires a square matrix.")
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    det = 0
    for col in range(n):
        minor = [row[:col] + row[col + 1:] for row in A[1:]]
        det += ((-1) ** col) * A[0][col] * determinant(minor)
    return det


def mult(A, B):
    if(len(A[0]) != len(B)):
        raise ValueError("Number of columns in A must be equal to number of rows in B.")
    resultant = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                resultant[i][j] += A[i][k] * B[k][j]
    return resultant

