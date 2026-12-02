import numpy as np
import matplotlib.pyplot as plt

fs = 1000
Ts = 1/fs
N = 1024
t = np.arange(N) * Ts
Df = fs / N

senales = {
    "a) Sinusoidal 100 Hz (A=5)": 5 * np.sin(2*np.pi*100*t),
    "b) Sinusoidal bin exacto (20fs/N, A=5)": 5 * np.sin(2*np.pi*(20*fs/N)*t),
    "c) Suma 100 Hz (A=5) + 400 Hz (A=1)": 5*np.sin(2*np.pi*100*t) + 1*np.sin(2*np.pi*400*t),
    "d) Cuadrada 200 Hz (pp=2)": np.sign(np.sin(2*np.pi*200*t)),
    "e) AM: 100 Hz modulada por 20 Hz": (1 + 0.5*np.sin(2*np.pi*20*t)) * np.sin(2*np.pi*100*t)
}

fig, axes = plt.subplots(len(senales), 4, figsize=(18, 16))
fig.suptitle('Ejercicio 1: Tiempo, Módulo y Fase', fontsize=16)

for i, (nombre, x) in enumerate(senales.items()):
    X = np.fft.fft(x)
    f = np.arange(N) * Df
    f_shift = np.fft.fftshift(np.fft.fftfreq(N, Ts))
    X_shift = np.fft.fftshift(X)
    X_mod = np.abs(X) / (N/2)
    X_dB = 20*np.log10(X_mod + 1e-12)
    
    print(f"\n--- {nombre} ---")
    print(f"Frecuencia de muestreo: {fs} Hz, N = {N}, Δf = {Df:.4f} Hz")
    
    # Para cada señal, buscamos picos en zonas específicas de interés
    zonas = []
    if '100 Hz' in nombre: zonas.append((80, 120))
    if '400 Hz' in nombre: zonas.append((380, 420))
    if '200 Hz' in nombre: zonas.append((180, 220))
    if 'bin exacto' in nombre: zonas.append((15, 25))
    if 'AM' in nombre: zonas.extend([(70, 90), (110, 130)])
    
    for (f_inf, f_sup) in zonas:
        mask = (f >= f_inf) & (f <= f_sup)
        idx = np.argmax(X_mod[mask])
        f_pico = f[mask][idx]
        a_pico = X_mod[mask][idx]
        print(f"  Pico en [{f_inf}-{f_sup} Hz]: f = {f_pico:.2f} Hz, |X| = {a_pico:.4f} ({20*np.log10(a_pico):.2f} dB)")
    
    axes[i, 0].plot(t[:200], x[:200])
    axes[i, 0].set_title(f'{nombre}', fontsize=9)
    axes[i, 0].set_xlabel('t [s]')
    axes[i, 0].grid(True)
    
    axes[i, 1].plot(f, X_dB)
    axes[i, 1].set_title('|X| dB (0 a fs)', fontsize=10)
    axes[i, 1].set_xlabel('Hz')
    axes[i, 1].grid(True)
    
    axes[i, 2].plot(f_shift, 20*np.log10(np.abs(X_shift)/(N/2) + 1e-12))
    axes[i, 2].set_title('|X| dB (fftshift)', fontsize=10)
    axes[i, 2].set_xlabel('Hz')
    axes[i, 2].grid(True)
    
    axes[i, 3].plot(f_shift, np.angle(X_shift))
    axes[i, 3].set_title('Fase (rad)', fontsize=10)
    axes[i, 3].set_xlabel('Hz')
    axes[i, 3].grid(True)

plt.subplots_adjust(hspace=0.5, wspace=0.3)
plt.show()