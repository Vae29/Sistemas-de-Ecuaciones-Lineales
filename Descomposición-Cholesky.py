#Codigo Descomposición de Cholesky

import numpy as np
from scipy.linalg import cholesky

# Matriz simétrica definida positiva
A = np.array([[ 25, 15, -5],
              [ 15, 18, 0],
              [ -5, 0, 11]], dtype=float)

b = np.array([350, 400, 200], dtype=float)

# Descomposición de Cholesky: A = L * L^T
L = cholesky(A, lower=True)

# Resolver L·y = b  (sustitución directa)
y = np.linalg.solve(L, b)

# Resolver L^T·x = y  (sustitución regresiva)
x = np.linalg.solve(L.T, y)

print("Pesos ajustados usando Cholesky:")
print(x)