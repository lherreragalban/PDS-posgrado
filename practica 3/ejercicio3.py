import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Configuración general Ejercicio 3
# ============================================================
N = 8
n = np.arange(N)

senales = {
    "a) Impulso": np.array([1, 0, 0, 0, 0, 0, 0, 0]),
    "b) Todos unos": np.ones(N),
    "c) Impulso corrido": np.array([0, 0, 0, 1, 0, 0, 0, 0]),
    "d) Rectángulo": np.array([1, 1, 1, 0, 0, 0, 0, 0]),
    "e) Rectángulo simétrico": np.array([1, 1, 0, 0, 0, 0, 0, 1])
}

# ============================================================
# Incisos a) al e): Cálculo de TDF y gráficos
# ============================================================
fig, axes = plt.subplots(len(senales), 3, figsize=(15, 15))
fig.suptitle('Ejercicio 3: TDF de señales (N=8)', fontsize=16)

for i, (nombre, x) in enumerate(senales.items()):
    X = np.fft.fft(x)
    
    # Tiempo
    axes[i, 0].stem(n, x, basefmt=" ")
    axes[i, 0].set_title(f'{nombre} (Tiempo)')
    axes[i, 0].grid(True)
    
    # Parte Real e Imaginaria
    axes[i, 1].stem(n, np.real(X), linefmt='b-', markerfmt='bo', basefmt=" ", label='Re{X}')
    axes[i, 1].stem(n, np.imag(X), linefmt='r--', markerfmt='rx', basefmt=" ", label='Im{X}')
    axes[i, 1].set_title('Re{X} (azul) e Im{X} (rojo)')
    axes[i, 1].legend()
    axes[i, 1].grid(True)
    
    # Módulo
    axes[i, 2].stem(n, np.abs(X), linefmt='g-', markerfmt='go', basefmt=" ")
    axes[i, 2].set_title('Módulo |X[k]|')
    axes[i, 2].grid(True)

plt.tight_layout()
plt.show()

# ============================================================
# Impresión de resultados numéricos para validación (a al e)
# ============================================================
print("--- VALIDACIÓN NUMÉRICA EJERCICIO 3 (a al e) ---")
for nombre, x in senales.items():
    X = np.fft.fft(x)
    X_limpio = np.round(X, 4) + 0j 
    print(f"\n{nombre}:\nTDF: {X_limpio}")

# ============================================================
# f) Obtener la señal x[n] a partir de X^d[k] = e^(j5kπ/8)
# ============================================================
k = np.arange(N)
X_f = np.exp(1j * 5 * k * np.pi / 8)
x_f = np.fft.ifft(X_f) # Aplicamos la TDF Inversa

print("\n--- INCISO F ---")
print(f"Secuencia x[n] (compleja):\n{np.round(x_f, 4)}")

# Gráfico del inciso f
plt.figure(figsize=(10, 4))
plt.stem(n, np.real(x_f), linefmt='b-', markerfmt='bo', basefmt=" ", label='Re{x}')
plt.stem(n, np.imag(x_f), linefmt='r--', markerfmt='rx', basefmt=" ", label='Im{x}')
plt.title('f) Secuencia compleja x[n] a partir de X^d[k] = e^(j5kπ/8)')
plt.xlabel('n')
plt.ylabel('Amplitud')
plt.xticks(n)
plt.legend()
plt.grid(True)
plt.show()