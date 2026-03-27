#Codigo Eliminacion Gauss Jordan

import numpy as np

# Ejercicio 1
print("Ejercicio 1:")
print("Sistema de ecuaciones:")
print("2g₁ + 3g₂ + 1g₃ = 0.5")
print("4g₁ + 1g₂ + 2g₃ = −1.0")
print("3g₁ + 4g₂ + 2g₃ = 1.5")

A1 = np.array([
    [2.0, 3.0, 1.0],
    [4.0, 1.0, 2.0],
    [3.0, 4.0, 2.0]
])

b1 = np.array([0.5, -1.0, 1.5])

solucion1 = np.linalg.solve(A1, b1)

print("Solución:")
print(f"g1 = {solucion1[0]:.4f}")
print(f"g2 = {solucion1[1]:.4f}")
print(f"g3 = {solucion1[2]:.4f}")
print()

# Ejercicio 2
print("Ejercicio 2:")
print("Sistema de ecuaciones:")
print("3.0g₁ - 0.1g₂ - 0.2g₃ = 7.85")
print("0.1g₁ + 0.7g₂ - 0.3g₃ = -19.3")
print("0.3g₁ - 0.2g₂ + 10.0g₃ = 71.4")

A2 = np.array([
    [3.0, -0.1, -0.2],
    [0.1, 0.7, -0.3],
    [0.3, -0.2, 10.0]
])

b2 = np.array([7.85, -19.3, 71.4])

solucion2 = np.linalg.solve(A2, b2)

print("Solución:")
print(f"g1 = {solucion2[0]:.4f}")
print(f"g2 = {solucion2[1]:.4f}")
print(f"g3 = {solucion2[2]:.4f}")