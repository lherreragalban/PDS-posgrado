import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Configuración general Ejercicio 6
# ============================================================
N = 6
n = np.arange(N)
x = np.array([3, 2, 1, 0, 1, 2])

# ============================================================
# a) Gráfico de x[n]
# ============================================================
plt.figure(figsize=(8, 4))
plt.stem(n, x, basefmt=" ")
plt.title('a) Secuencia original x[n] (N=6)')
plt.xlabel('n')
plt.ylabel('x[n]')
plt.grid(True)
plt.xticks(n)
plt.show()

# ============================================================
# b) Matriz F6
# ============================================================
W6 = np.exp(-1j * 2 * np.pi / N)
F6 = np.zeros((N, N), dtype=complex)
for k in range(N):
    for m in range(N):
        F6[k, m] = W6**(k * m)

print("\n--- EJERCICIO 6 ---")
print("\nb) Matriz F6 (redondeada a 3 decimales):")
np.set_printoptions(precision=3, suppress=True)
print(F6)

# ============================================================
# c) Cálculo de X^d[k] = F6 * x
# ============================================================
X_d = F6 @ x
print(f"\nc) X_d = F6 * x:\n{X_d}")

# ============================================================
# d) Frecuencias físicas para T=1ms
# ============================================================
T = 1e-3
frecuencias = np.arange(N) / (N * T)
print(f"\nd) Frecuencias (Hz) para T=1ms:\n{frecuencias}")

# ============================================================
# e) Coeficientes de la SDF
# ============================================================
X_sdf = X_d / N
print(f"\ne) Coeficientes SDF (X_d / N):\n{X_sdf}")

# ============================================================
# g) Autocorrelación circular y hallazgo de secuencias
# ============================================================
autocorrelacion = np.real(np.fft.ifft(np.abs(X_d)**2))
print(f"\ng) Autocorrelación circular de x[n]:\n{np.round(autocorrelacion, 3)}")

Y_d_mag = np.sqrt(np.abs(X_d))

# Secuencia 1: TDF real
y1 = np.fft.ifft(Y_d_mag)
print(f"\ny1[n] (TDF real):\n{np.round(y1, 3)}")

# Secuencia 2: TDF con fase lineal (desplazamiento m=1)
m = 1
Y2_d = Y_d_mag * np.exp(-1j * 2 * np.pi * np.arange(N) * m / N)
y2 = np.fft.ifft(Y2_d)
print(f"\ny2[n] (desplazada 1 muestra):\n{np.round(y2, 3)}")