import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
from scipy.signal import windows, czt, find_peaks

data = loadmat('sinusoides.mat')
x = data[[k for k in data if not k.startswith('__')][0]].flatten()
N = len(x)
fs = 1.0
Df = fs / N
f = np.arange(N) * Df

print(f"N = {N}, fs = {fs} Hz, Δf = {Df:.5f} Hz")

# ============================================================
# Inciso a): Estimación con distintas ventanas
# ============================================================
def espectro(x, ventana, beta=None):
    if ventana == 'rect':      w = np.ones(N)
    elif ventana == 'hamming': w = windows.hamming(N)
    elif ventana == 'blackman':w = windows.blackman(N)
    elif ventana == 'kaiser':  w = windows.kaiser(N, beta)
    return np.abs(np.fft.fft(x * w)) / (N/2)

plt.figure(figsize=(12, 5))
for v, b in [('rect', None), ('hamming', None), ('blackman', None), ('kaiser', 10)]:
    X = espectro(x, v, b)
    plt.plot(f, 20*np.log10(X+1e-12), label=v + (f' β={b}' if b else ''))
plt.title('Inciso a): Espectro con distintas ventanas')
plt.xlabel('Hz'); plt.ylabel('dB'); plt.legend(); plt.grid(True)
plt.xlim(0, 0.1); plt.ylim(-100, 20)
plt.tight_layout(); plt.show()

print("\n--- Inciso a) ---")
print("Con ventana Blackman se distinguen 3 componentes (2 fuertes y 1 débil).")
print("La FFT normal no resuelve bien las frecuencias por la cercanía entre ellas.")

# ============================================================
# Inciso b): Chirp-Z para mejorar la estimación
# ============================================================
X_blackman = espectro(x, 'blackman')
idx_max = np.argmax(X_blackman[:N//2])
f_centro = f[idx_max]
f_min, f_max = max(0, f_centro - 3*Df), f_centro + 3*Df

M = 4096
f_czt = np.linspace(f_min, f_max, M)
W = np.exp(-1j * 2*np.pi * (f_max - f_min) / (M * fs))
A = np.exp(1j * 2*np.pi * f_min / fs)
X_czt = np.abs(czt(x, M, W, A)) / (N/2)

plt.figure(figsize=(12, 4))
plt.plot(f_czt, 20*np.log10(X_czt+1e-12))
plt.title('Inciso b): Transformada Chirp-Z (zoom)')
plt.xlabel('Hz'); plt.ylabel('dB'); plt.grid(True)
plt.tight_layout(); plt.show()

peaks, _ = find_peaks(X_czt, height=np.max(X_czt)*0.1)
idx = peaks[np.argsort(X_czt[peaks])[-3:]]
freq_est = np.sort(f_czt[idx])
amp_est = X_czt[idx][np.argsort(f_czt[idx])]

print("\n--- Inciso b) ---")
for i in range(3):
    print(f"Sinusoide {i+1}: f = {freq_est[i]:.4f} Hz, Amplitud = {amp_est[i]:.4f}")

# ============================================================
# Inciso c): Largo necesario y ventana propuesta
# ============================================================
df_sep = np.min(np.diff(freq_est))
ventana_propuesta = "Kaiser β=8"
ALP_factor = 8
N_nec = int(np.ceil(ALP_factor * fs / df_sep))

print("\n--- Inciso c) ---")
print(f"Separación mínima: {df_sep:.6f} Hz")
print(f"Ventana propuesta: {ventana_propuesta}")
print(f"Largo necesario: N > {N_nec} muestras")
print(f"Largo actual: N = {N} muestras -> {'Alcanza' if N >= N_nec else 'No alcanza'}")