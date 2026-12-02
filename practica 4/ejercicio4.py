import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import windows

fs = 1000
N = 1024
t = np.arange(N) / fs
Df = fs / N
f2 = 16 * fs / N
A1, A2 = 1.0, 0.01

casos = {
    "a) f1=10fs/N, Rect": (10*fs/N, 'rect', None),
    "b) f1=10.5fs/N, Rect": (10.5*fs/N, 'rect', None),
    "c) f1=10.25fs/N, Rect": (10.25*fs/N, 'rect', None),
    "d) f1=10.5fs/N, Triang": (10.5*fs/N, 'triang', None),
    "e) f1=10.5fs/N, Hamming": (10.5*fs/N, 'hamming', None),
    "f) f1=10.5fs/N, Blackman": (10.5*fs/N, 'blackman', None),
    "g) f1=10.5fs/N, Kaiser β=8": (10.5*fs/N, 'kaiser', 8)
}

fig, axes = plt.subplots(len(casos), 1, figsize=(12, 20))
fig.suptitle('Ejercicio 4: Detección de señal débil (Normalizado a f1 = 0 dB)', fontsize=16)

for i, (nombre, (f1, ventana, beta)) in enumerate(casos.items()):
    s = A1 * np.sin(2*np.pi*f1*t) + A2 * np.sin(2*np.pi*f2*t)
    
    if ventana == 'rect':      w = np.ones(N)
    elif ventana == 'triang':  w = windows.bartlett(N)
    elif ventana == 'hamming': w = windows.hamming(N)
    elif ventana == 'blackman':w = windows.blackman(N)
    elif ventana == 'kaiser':  w = windows.kaiser(N, beta)
    
    X = np.fft.fft(s * w)
    X_mod = np.abs(X) / (N/2)
    f = np.arange(N) * Df
    mask = (f > 0) & (f < 25*Df)
    X_dB = 20*np.log10(X_mod + 1e-12)
    
    idx_f1 = np.argmin(np.abs(f - f1))
    pico_f1 = np.max(X_dB[max(0, idx_f1-2):idx_f1+3])
    X_dB_norm = X_dB - pico_f1
    
    idx_f2 = np.argmin(np.abs(f - f2))
    pico_f2_rel = np.max(X_dB_norm[max(0, idx_f2-2):idx_f2+3])
    
    if pico_f2_rel > -38:
        conclusion = "ENMASCARADA (derrame de f1 tapa f2)"
    else:
        conclusion = "DETECTABLE (se ve la señal débil)"
    
    print(f"\n--- {nombre} ---")
    print(f"f1={f1:.2f} Hz, f2={f2:.2f} Hz")
    print(f"Pico f2 relativo a f1: {pico_f2_rel:.2f} dB")
    print(f"Señal débil real: -40.00 dB")
    print(f"Conclusión: {conclusion}")
    
    axes[i].plot(f[mask], X_dB_norm[mask], 'b-', lw=1)
    axes[i].axhline(-40, color='r', ls='--', label='Nivel real señal débil (-40 dB)')
    axes[i].set_title(nombre, fontsize=10)
    axes[i].set_xlabel('Hz'); axes[i].set_ylabel('dB (rel a f1)')
    axes[i].set_xlim(0, 25*Df); axes[i].set_ylim(-100, 10)
    axes[i].grid(True); axes[i].legend(loc='upper right')

plt.tight_layout()
plt.show()