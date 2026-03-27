#Metodo Matriz Inversa

import numpy as np

# Coeficientes Ejercicio 1
A = np.array([[3.0, -0.1, -0.2],
              [0.1, 0.7, -0.3],
              [0.3, -0.2, 10.0]], dtype=float)

# Vector 
b = np.array([7.85, -19.3, 71.4], dtype=float)


A_inv = np.linalg.inv(A)


solucion = np.dot(A_inv, b)

print("Pesos ajustados:")
print(f"w1 = {solucion[0]:.4f},  w2 = {solucion[1]:.4f},  w3 = {solucion[2]:.4f}")