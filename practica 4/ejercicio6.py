import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
from scipy.signal import welch

data = loadmat('eeg.mat')
x = data[[k for k in data if not k.startswith('__')][0]].flatten()
N_total = len(x)

print(f"--- Carga de datos ---")
print(f"Muestras totales (N): {N_total}")

# ============================================================
# Inciso a): Determinar la frecuencia de muestreo
# ============================================================

print("\n--- Inciso a) ---")
for fs_cand in [250, 500, 1000, 2000]:
    Nf = min(N_total, 4096)
    X = np.abs(np.fft.fft(x[:Nf]))
    f = np.arange(Nf) * fs_cand / Nf
    
    mask = (f > 40) & (f < 110)
    if np.any(mask):
        f_pico = f[mask][np.argmax(X[mask])]
        print(f"  fs = {fs_cand} Hz -> pico máx en {f_pico:.2f} Hz")
        if abs(f_pico - 50) < 2 or abs(f_pico - 100) < 2:
            fs_correcto = fs_cand
            print(f"  --> fs determinado: {fs_correcto} Hz (pico de interferencia detectado)")
            break

# ============================================================
# Inciso b): Periodograma promediado
# ============================================================
def per_prom(x, fs, Nseg, ov=0.5):
    step = int(Nseg * (1 - ov))
    L = (len(x) - Nseg) // step + 1
    P = np.zeros(Nseg//2 + 1)
    for i in range(L):
        seg = x[i*step : i*step + Nseg]
        P += np.abs(np.fft.fft(seg)[:Nseg//2+1])**2 / Nseg
    P /= L
    return np.arange(Nseg//2+1) * fs / Nseg, P

N_01 = int(fs_correcto / 0.1)
N_1  = int(fs_correcto / 1)

print("\n--- Inciso b) ---")
print(f"Para Δf=0.1 Hz: N = {N_01} muestras")
print(f"Para Δf=1 Hz:   N = {N_1} muestras")

f01, P01 = per_prom(x, fs_correcto, N_01)
f1,  P1  = per_prom(x, fs_correcto, N_1)

plt.figure(figsize=(14, 5))
plt.subplot(1, 2, 1); plt.semilogy(f01, P01)
plt.title(f'Periodograma prom. Δf=0.1 Hz (N={N_01})')
plt.xlabel('Hz'); plt.ylabel('PSD'); plt.grid(True); plt.xlim(0, fs_correcto/2)

plt.subplot(1, 2, 2); plt.semilogy(f1, P1)
plt.title(f'Periodograma prom. Δf=1 Hz (N={N_1})')
plt.xlabel('Hz'); plt.ylabel('PSD'); plt.grid(True); plt.xlim(0, fs_correcto/2)
plt.tight_layout(); plt.show()

# ============================================================
# Inciso c): Periodograma de Welch con ventana de Hann
# ============================================================
print("\n--- Inciso c) ---")
print("Calculando Welch con ventana de Hann...")

fw01, Pw01 = welch(x, fs=fs_correcto, window='hann', nperseg=N_01, noverlap=N_01//2)
fw1,  Pw1  = welch(x, fs=fs_correcto, window='hann', nperseg=N_1,  noverlap=N_1//2)

plt.figure(figsize=(14, 5))
plt.subplot(1, 2, 1); plt.semilogy(fw01, Pw01)
plt.title(f'Welch Hann Δf=0.1 Hz (N={N_01})')
plt.xlabel('Hz'); plt.ylabel('PSD'); plt.grid(True); plt.xlim(0, fs_correcto/2)

plt.subplot(1, 2, 2); plt.semilogy(fw1, Pw1)
plt.title(f'Welch Hann Δf=1 Hz (N={N_1})')
plt.xlabel('Hz'); plt.ylabel('PSD'); plt.grid(True); plt.xlim(0, fs_correcto/2)
plt.tight_layout(); plt.show()

print("Gráficos generados.")