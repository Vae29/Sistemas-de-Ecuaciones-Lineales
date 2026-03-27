#Metodo Jacobi

import numpy as np

def jacobi(A, b, x0, tol=1e-10, max_iter=1000):
    n = len(b)
    x = x0
    for k in range(max_iter):
        x_new = np.zeros_like(x)
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if i != j)
            x_new[i] = (b[i] - s) / A[i][i]
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new, k+1
        x = x_new
    return x, max_iter

# Matriz
A = np.array([[3.0, -0.1, -0.2],
              [0.1, 0.7, -0.3],
              [0.3, -0.2, 10.0]])

# Vector
b = np.array([7.85, -19.3, 71.4])

x0 = np.zeros_like(b)

solucion, it = jacobi(A, b, x0)

print("Pesos ajustados usando Jacobi:")
print(solucion)
print("Iteraciones:", it)