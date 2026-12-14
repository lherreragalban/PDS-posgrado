import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.signal import cont2discrete

# =========================================================
# Especificaciones generales
# =========================================================
fs = 40000.0
fp = 4000.0
Ap = 0.1      # dB
Aa = 50.0     # dB

# Casos: (nombre, tipo, fa)
casos = [
    ("(a) Butterworth, fa=10 kHz", "butter", 10000.0),
    ("(b) Chebyshev,   fa=10 kHz", "cheby1", 10000.0),
    ("(c) Butterworth, fa=16 kHz", "butter", 16000.0),
    ("(d) Chebyshev,   fa=16 kHz", "cheby1", 16000.0),
]

# =========================================================
# Funciones auxiliares
# =========================================================
def disenar_analogico(tipo, N, fp_analog):
    """Diseña prototipo analógico Butterworth o Chebyshev I."""
    if tipo == "butter":
        return signal.butter(N, 2 * np.pi * fp_analog, btype="low", analog=True)
    else:
        return signal.cheby1(N, Ap, 2 * np.pi * fp_analog, btype="low", analog=True)

def aplicar_metodo(b_analog, a_analog, metodo, fs, fp):
    """Aplica la transformación analógico-digital elegida."""
    if metodo == "invariante":
        return signal.impinvar(b_analog, a_analog, fs)
    elif metodo == "bilineal_sin_pre":
        return signal.bilinear(b_analog, a_analog, fs)
    elif metodo == "bilineal_con_pre":
        # Predistorsión de la frecuencia de corte
        fp_pre = fs / np.pi * np.tan(np.pi * fp / fs)
        b_an_pre, a_an_pre = signal.butter(
            len(a_analog) - 1, 2 * np.pi * fp_pre, btype="low", analog=True
        ) if metodo == "butter" else signal.cheby1(
            len(a_analog) - 1, Ap, 2 * np.pi * fp_pre, btype="low", analog=True
        )
        return signal.bilinear(b_an_pre, a_an_pre, fs)

def respuesta(b, a, fs, n=16384):
    w, h = signal.freqz(b, a, worN=n, fs=fs)
    return w, 20 * np.log10(np.abs(h) + 1e-12)

# =========================================================
# Cálculo de órdenes y diseño
# =========================================================
resultados = []

for nombre, tipo, fa in casos:
    Wp = 2 * fp / fs
    Wa = 2 * fa / fs
    if tipo == "butter":
        N, Wn = signal.buttord(Wp, Wa, Ap, Aa)
    else:
        N, Wn = signal.cheb1ord(Wp, Wa, Ap, Aa)
    
    # Prototipo analógico (para invariante y bilineal sin pre)
    b_an, a_an = disenar_analogico(tipo, N, fp)
    
    # Invariante al impulso
    #b_inv, a_inv, _ = signal.cont2discrete((b_an, a_an), dt=1/fs, method='impulse')
    
    # Invariante al impulso usando cont2discrete
    b_inv, a_inv, _ = signal.cont2discrete((b_an, a_an), dt=1/fs, method='impulse')
    b_inv = np.atleast_1d(np.squeeze(b_inv))
    a_inv = np.atleast_1d(np.squeeze(a_inv))
    
    # Bilineal sin predistorsión (usa el mismo prototipo analógico)
    b_bil, a_bil = signal.bilinear(b_an, a_an, fs)
    
    # Bilineal con predistorsión (SciPy lo hace internamente con fs)
    if tipo == "butter":
        b_pre, a_pre = signal.butter(N, Wn, btype="low", fs=fs)
    else:
        b_pre, a_pre = signal.cheby1(N, Ap, Wn, btype="low", fs=fs)
    
    # Verificación de atenuación en fa
    def cumple(b, a):
        w, h_db = respuesta(b, a, fs)
        # Atenuación en fa (buscamos el valor más cercano)
        idx = np.argmin(np.abs(w - fa))
        return h_db[idx] <= -Aa
    
    resultados.append({
        "nombre": nombre,
        "tipo": tipo,
        "fa": fa,
        "N": N,
        "invariante": (b_inv, a_inv, cumple(b_inv, a_inv)),
        "bilineal": (b_bil, a_bil, cumple(b_bil, a_bil)),
        "bilineal_pre": (b_pre, a_pre, cumple(b_pre, a_pre)),
    })

# =========================================================
# Tabla resumen
# =========================================================
print(f"{'Caso':<35} {'N':>3} {'Invariante':>12} {'Bilineal':>10} {'Bil.+pre':>10}")
print("-" * 75)
for r in resultados:
    print(f"{r['nombre']:<35} {r['N']:>3} "
          f"{'OK' if r['invariante'][2] else 'NO':>12} "
          f"{'OK' if r['bilineal'][2] else 'NO':>10} "
          f"{'OK' if r['bilineal_pre'][2] else 'NO':>10}")

# =========================================================
# Gráficos comparativos (2 figuras: fa=10k y fa=16k)
# =========================================================
for fa_grupo, titulo in [(10000.0, "fa = 10 kHz"), (16000.0, "fa = 16 kHz")]:
    fig, ax = plt.subplots(figsize=(10, 6))
    for r in resultados:
        if r["fa"] != fa_grupo:
            continue
        # Butterworth
        if r["tipo"] == "butter":
            w, h_db = respuesta(*r["bilineal_pre"][:2], fs)
            ax.plot(w, h_db, label=f"Butterworth (N={r['N']}, bilineal+pre)", lw=2)
            w, h_db = respuesta(*r["invariante"][:2], fs)
            ax.plot(w, h_db, "--", label=f"Butterworth (N={r['N']}, invariante)", lw=1.5)
        else:
            w, h_db = respuesta(*r["bilineal_pre"][:2], fs)
            ax.plot(w, h_db, label=f"Chebyshev (N={r['N']}, bilineal+pre)", lw=2)
            w, h_db = respuesta(*r["invariante"][:2], fs)
            ax.plot(w, h_db, "--", label=f"Chebyshev (N={r['N']}, invariante)", lw=1.5)
    
    # Máscara
    ax.axhline(-Aa, color="r", ls="--", label=f"-{Aa} dB")
    ax.axvline(fp, color="g", ls=":", label=f"fp = {fp/1000:.0f} kHz")
    ax.axvline(fa_grupo, color="k", ls=":", label=f"fa = {fa_grupo/1000:.0f} kHz")
    ax.set_xlim(0, fs / 2)
    ax.set_ylim(-100, 5)
    ax.set_xlabel("Frecuencia [Hz]")
    ax.set_ylabel("Ganancia [dB]")
    ax.set_title(f"Ejercicio 4 — {titulo}")
    ax.grid(True)
    ax.legend(fontsize=8, loc="lower left")
    plt.tight_layout()
    plt.savefig(f"ej4_{int(fa_grupo/1000)}k.png", dpi=150)
    plt.show()