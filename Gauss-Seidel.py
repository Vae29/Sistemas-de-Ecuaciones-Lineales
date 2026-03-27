#Codigo Método Gauss-Seidel

import numpy as np

def gauss_seidel(A, b, x0, tol=1e-10, max_iter=1000):
    n = len(b)
    x = x0
    for k in range(max_iter):
        x_new = np.copy(x)
        for i in range(n):
            s1 = sum(A[i][j] * x_new[j] for j in range(i))
            s2 = sum(A[i][j] * x[j]     for j in range(i+1, n))
            x_new[i] = (b[i] - s1 - s2) / A[i][i]
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new, k
        x = x_new
    return x, max_iter

# Matriz de coeficientes
A = np.array([[10, -1,  2],
              [-1, 11, -1],
              [ 2, -1, 10]], dtype=float)

# Vector de términos independientes
b  = np.array([5, 6, 7], dtype=float)
x0 = np.zeros_like(b)

sol, iteraciones = gauss_seidel(A, b, x0)

print("Solución del sistema:")
print(sol)
print(f"Número de iteraciones: {iteraciones}")