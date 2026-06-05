import numpy as np

A = np.array([
    [2., 1., -1., 8.],
    [-3., -1., 2., -11.],
    [-2., 1., 2., -3.]
])

n = len(A)

# Eliminasi Maju
for i in range(n):
    for j in range(i + 1, n):
        ratio = A[j][i] / A[i][i]
        for k in range(n + 1):
            A[j][k] = A[j][k] - ratio * A[i][k]

# Substitusi Balik
x = np.zeros(n)

x[n-1] = A[n-1][n] / A[n-1][n-1]

for i in range(n-2, -1, -1):
    x[i] = A[i][n]
    for j in range(i+1, n):
        x[i] = x[i] - A[i][j] * x[j]
    x[i] = x[i] / A[i][i]

print("Hasil Penyelesaian:")
print("x =", round(x[0], 2))
print("y =", round(x[1], 2))
print("z =", round(x[2], 2))