# SIMD - Vectorized Matrix Addition
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

C = A + B   # satu instruksi untuk semua elemen

print("SIMD Result:\n", C)