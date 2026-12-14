import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

h = [1, -2, 1]
w, H = signal.freqz(h, worN=2048)

fig, axs = plt.subplots(2, 1, figsize=(10, 7))
axs[0].plot(w/np.pi, 20*np.log10(np.abs(H)+1e-12))
axs[0].set_title("Ganancia [dB]"); axs[0].set_xlabel(r"$\theta/\pi$")
axs[0].grid(True); axs[0].axvline(0, color='r', ls='--', label='Cero en DC')
axs[0].legend()

axs[1].plot(w/np.pi, np.unwrap(np.angle(H)))
axs[1].set_title("Fase [rad]"); axs[1].set_xlabel(r"$\theta/\pi$")
axs[1].grid(True)

plt.tight_layout(); plt.savefig("ej2.png", dpi=150); plt.show()