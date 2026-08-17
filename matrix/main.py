from operations import *

A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
B = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
C = [[1, 2], [3, 4]]
D = [[5, 6], [7, 8]]

E = add(A, B)
F = sub(A, B)
G = scalar(A, 2)
H = transpose(A)
det = determinant(A)
I = mult(C, D)

print("A + B:", E)
print("A - B:", F)
print("A * 2:", G)
print("Transpose(A):", H)
print("det(A):", det)
print("C × D:", I)
