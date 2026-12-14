import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 11025.0
fp1, fp2 = 200.0, 4000.0
fa2 = 4200.0
width = 200.0
A_db = 40.0
ripple_max = 0.02  # 2% en ganancia lineal

# --- Kaiser con firwin2 y rechazo plano ---
numtaps_k, beta = signal.kaiserord(A_db, width/(fs/2))
freqs_k = [0, fp1 - width/2, fp1, fp2, fp2 + width/2, fs/2]
gains_k = [0, 0, 1, 1, 0, 0]

for numtaps_k in range(numtaps_k, 2001, 2):
    taps_k = signal.firwin2(numtaps_k, freqs_k, gains_k,
                            window=('kaiser', beta), fs=fs)
    w, h = signal.freqz(taps_k, worN=16384, fs=fs)
    mag = np.abs(h)
    pasobanda = (w >= fp1 + width/2) & (w <= fp2 - width/2)
    ripple = np.max(mag[pasobanda]) - np.min(mag[pasobanda])
    rechazo = w >= fa2
    atten = -20*np.log10(np.max(mag[rechazo]) + 1e-12)
    if ripple <= ripple_max and atten >= A_db:
        break
print(f"Kaiser: numtaps={numtaps_k}, beta={beta:.3f}, "
      f"ripple={ripple*100:.3f}%, atten={atten:.2f} dB")

# --- firls con 6 frecuencias y 3 pesos ---
bands_ls = [0, fp1 - width/2, fp1, fp2, fp2 + width/2, fs/2]
desired_ls = [0, 0, 1, 1, 0, 0]
weight_ls = [10, 1, 10]  # 3 pesos (uno por banda)

for N in range(101, 801, 2):
    taps_ls = signal.firls(N, bands_ls, desired_ls, weight=weight_ls, fs=fs)
    w, h = signal.freqz(taps_ls, worN=16384, fs=fs)
    mag = np.abs(h)
    pasobanda = (w >= fp1 + width/2) & (w <= fp2 - width/2)
    ripple = np.max(mag[pasobanda]) - np.min(mag[pasobanda])
    rechazo = w >= fa2
    atten = -20*np.log10(np.max(mag[rechazo]) + 1e-12)
    if ripple <= ripple_max and atten >= A_db:
        break
print(f"firls : numtaps={len(taps_ls)}, "
      f"ripple={ripple*100:.3f}%, atten={atten:.2f} dB")

# --- remez con 6 frecuencias y 3 pesos ---
bands_r = [0, fp1 - width/2, fp1, fp2, fp2 + width/2, fs/2]
desired_r = [0, 1, 0]
weight_r = [1, 1, 1]

for N in range(101, 801, 2):
    try:
        taps_r = signal.remez(N, bands_r, desired_r, weight=weight_r, fs=fs)
        w, h = signal.freqz(taps_r, worN=16384, fs=fs)
        mag = np.abs(h)
        pasobanda = (w >= fp1 + width/2) & (w <= fp2 - width/2)
        ripple = np.max(mag[pasobanda]) - np.min(mag[pasobanda])
        rechazo = w >= fa2
        atten = -20*np.log10(np.max(mag[rechazo]) + 1e-12)
        if ripple <= ripple_max and atten >= A_db:
            break
    except ValueError:
        continue
print(f"remez : numtaps={len(taps_r)}, "
      f"ripple={ripple*100:.3f}%, atten={atten:.2f} dB")

# --- Gráficos ---
fig, axs = plt.subplots(2, 1, figsize=(12, 8))
for taps, lbl in [(taps_k,'Kaiser'), (taps_ls,'firls'), (taps_r,'remez')]:
    w, h = signal.freqz(taps, worN=16384, fs=fs)
    axs[0].plot(w, 20*np.log10(np.abs(h)+1e-12), label=lbl)
    axs[1].plot(w, np.unwrap(np.angle(h)), label=lbl)
axs[0].axhline(-40, color='r', ls='--')
axs[0].set_ylim(-80, 5)
axs[0].set_title("Amplitud")
axs[0].set_xlabel("Hz")
axs[0].set_ylabel("dB")
axs[0].legend()
axs[0].grid(True)
axs[1].set_title("Fase")
axs[1].set_xlabel("Hz")
axs[1].set_ylabel("rad")
axs[1].legend()
axs[1].grid(True)
plt.tight_layout()
plt.savefig("ej3.png", dpi=150)
plt.show()