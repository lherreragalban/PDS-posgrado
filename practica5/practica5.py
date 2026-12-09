# ============================================================
# PDS - Clase 9: Sistemas de Tiempo Discreto
# Ejercicios 3 y 4 resueltos en Python
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
import matplotlib.patches as mpatches

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["font.size"] = 11


# ============================================================
# Utilidades para dibujar diagramas de bloques
# ============================================================

def dibujar_retardo(ax, x, y, etiqueta="z⁻¹", w=0.9, h=0.7):
    """Dibuja un bloque de retardo z^-1 centrado en (x, y)."""
    rect = Rectangle((x - w/2, y - h/2), w, h, fill=True,
                     facecolor="#e8f0fe", edgecolor="black", lw=1.5)
    ax.add_patch(rect)
    ax.text(x, y, etiqueta, ha="center", va="center", fontsize=12)


def dibujar_sumador(ax, x, y, r=0.22):
    """Dibuja un sumador circular centrado en (x, y)."""
    circ = Circle((x, y), r, fill=True, facecolor="#fff3e0",
                  edgecolor="black", lw=1.5)
    ax.add_patch(circ)
    ax.text(x, y, "+", ha="center", va="center", fontsize=14)


def dibujar_multiplicador(ax, x, y, coef, w=0.7, h=0.5):
    """Dibuja un multiplicador triangular con coeficiente."""
    triangulo = mpatches.Polygon(
        [[x - w/2, y - h/2], [x - w/2, y + h/2], [x + w/2, y]],
        closed=True, fill=True, facecolor="#e8f5e9",
        edgecolor="black", lw=1.5
    )
    ax.add_patch(triangulo)
    ax.text(x - w/2 - 0.05, y + h/2 + 0.15, coef,
            ha="center", va="bottom", fontsize=11)


def flecha(ax, x0, y0, x1, y1, etiqueta=None, color="black"):
    """Dibuja una flecha desde (x0,y0) hasta (x1,y1)."""
    arr = FancyArrowPatch((x0, y0), (x1, y1),
                          arrowstyle="-|>", mutation_scale=14,
                          lw=1.3, color=color)
    ax.add_patch(arr)
    if etiqueta:
        ax.text((x0 + x1)/2, (y0 + y1)/2 + 0.12, etiqueta,
                ha="center", va="bottom", fontsize=10)


def configurar_ejes(ax, titulo, xlim=(-1, 12), ylim=(-1, 6)):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(titulo, fontsize=13, fontweight="bold")


# ============================================================
# EJERCICIO 3: FIR simétrico
# ============================================================

def ejercicio3():
    print("=" * 65)
    print("EJERCICIO 3: FIR SIMÉTRICO")
    print("=" * 65)

    h = np.array([1, 2, 3, 2, 1])
    N = len(h) - 1  # N = 4 (par)

    print(f"Coeficientes h = {h.tolist()}")
    print(f"Longitud = {len(h)}, N = {N} (par)")

    print("\n1) Ecuación en diferencias original:")
    print("   y[n] = x[n] + 2x[n-1] + 3x[n-2] + 2x[n-3] + x[n-4]")

    print("\n2) Aplicando simetría (N=4, N/2=2):")
    print("   y[n] = h[2]·x[n-2]")
    print("        + h[0]·(x[n] + x[n-4])")
    print("        + h[1]·(x[n-1] + x[n-3])")
    print("   y[n] = 3·x[n-2] + 1·(x[n]+x[n-4]) + 2·(x[n-1]+x[n-3])")

    print("\n3) Comparación de costos:")
    print(f"   Directa FIR      : {len(h)} multiplicaciones, {len(h)-1} sumas, {N} retardos")
    print(f"   FIR simétrico    : 3 multiplicaciones, 4 sumas, {N} retardos")
    print(f"   Ahorro           : {len(h)-3} multiplicaciones (40%)")

    # ---- Diagrama de bloques FIR simétrico ----
    fig, ax = plt.subplots()
    configurar_ejes(ax, "Ejercicio 3 — FIR simétrico (h = [1,2,3,2,1])",
                    xlim=(-1, 13), ylim=(-1.5, 7))

    # Posiciones de la cadena de retardos
    xs = np.arange(0, 10, 2)  # 5 nodos: x[n], x[n-1], ..., x[n-4]
    y_cadena = 5.0

    # Entrada
    ax.text(-0.8, y_cadena, "x[n]", ha="right", va="center", fontsize=12)
    flecha(ax, -0.7, y_cadena, xs[0] - 0.05, y_cadena)

    # Nodos y retardos
    for i in range(5):
        ax.plot(xs[i], y_cadena, "o", color="black", ms=6)
        ax.text(xs[i], y_cadena + 0.35, f"x[n-{i}]", ha="center",
                va="bottom", fontsize=10)
        if i < 4:
            dibujar_retardo(ax, (xs[i] + xs[i+1])/2, y_cadena)
            flecha(ax, xs[i] + 0.05, y_cadena, (xs[i] + xs[i+1])/2 - 0.5, y_cadena)
            flecha(ax, (xs[i] + xs[i+1])/2 + 0.5, y_cadena, xs[i+1] - 0.05, y_cadena)

    # Sumas simétricas
    # s0 = x[n] + x[n-4]
    y_s0 = 2.8
    dibujar_sumador(ax, xs[0], y_s0)
    flecha(ax, xs[0], y_cadena - 0.1, xs[0], y_s0 + 0.25)
    flecha(ax, xs[4], y_cadena - 0.1, xs[4], y_s0 + 0.25)
    ax.plot([xs[0], xs[4]], [y_s0 + 0.25, y_s0 + 0.25], color="black", lw=1.3)
    ax.text((xs[0] + xs[4])/2, y_s0 + 0.45, "s₀[n] = x[n] + x[n-4]",
            ha="center", va="bottom", fontsize=10)

    # s1 = x[n-1] + x[n-3]
    y_s1 = 1.3
    dibujar_sumador(ax, xs[1], y_s1)
    flecha(ax, xs[1], y_cadena - 0.1, xs[1], y_s1 + 0.25)
    flecha(ax, xs[3], y_cadena - 0.1, xs[3], y_s1 + 0.25)
    ax.plot([xs[1], xs[3]], [y_s1 + 0.25, y_s1 + 0.25], color="black", lw=1.3)
    ax.text((xs[1] + xs[3])/2, y_s1 - 0.45, "s₁[n] = x[n-1] + x[n-3]",
            ha="center", va="top", fontsize=10)

    # Multiplicadores
    y_mult = -0.5
    dibujar_multiplicador(ax, xs[0], y_mult, "×1")
    dibujar_multiplicador(ax, xs[1], y_mult, "×2")
    dibujar_multiplicador(ax, xs[2], y_mult, "×3")

    flecha(ax, xs[0], y_s0 - 0.25, xs[0], y_mult + 0.3)
    flecha(ax, xs[1], y_s1 - 0.25, xs[1], y_mult + 0.3)
    flecha(ax, xs[2], y_cadena - 0.1, xs[2], y_mult + 0.3)

    # Sumador final
    y_salida = -1.3
    dibujar_sumador(ax, xs[2], y_salida)
    for x_mult in [xs[0], xs[1], xs[2]]:
        flecha(ax, x_mult, y_mult - 0.3, xs[2], y_salida + 0.25)
    flecha(ax, xs[2], y_salida - 0.25, xs[2] - 1.2, y_salida - 0.25)
    ax.text(xs[2] - 1.3, y_salida - 0.25, "y[n]", ha="right", va="center",
            fontsize=12)

    ax.text(6, -2.0,
            "y[n] = 1·s₀[n] + 2·s₁[n] + 3·x[n-2]",
            ha="center", va="center", fontsize=11,
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#fffde7",
                      edgecolor="gray"))

    plt.tight_layout()
    plt.savefig("ejercicio3_fir_simetrico.png", dpi=150)
    plt.show()


# ============================================================
# EJERCICIO 4: Realizaciones Directa I y Directa II
# ============================================================

def ejercicio4():
    print("\n" + "=" * 65)
    print("EJERCICIO 4: REALIZACIONES DIRECTA I Y II")
    print("=" * 65)

    b = np.array([1, 2, 0])
    a = np.array([1, -1.5, 0.9])  # forma 1 - a1 z^-1 - a2 z^-2
    a1, a2 = -a[1], -a[2]
    b0, b1, b2 = b

    print(f"H(z) = (1 + 2z⁻¹) / (1 - 1.5z⁻¹ + 0.9z⁻²)")
    print(f"b = {b.tolist()}, a = {a.tolist()}")
    print(f"b0={b0}, b1={b1}, b2={b2}; a1={a1}, a2={a2}")

    print("\n--- Realización Directa I ---")
    print("v[n] = x[n] + 2·x[n-1]")
    print("y[n] = 1.5·y[n-1] - 0.9·y[n-2] + v[n]")
    print("Retardos: 4  |  Multiplicaciones efectivas: 4  |  Sumas: 4")

    print("\n--- Realización Directa II ---")
    print("w[n] = x[n] + 1.5·w[n-1] - 0.9·w[n-2]")
    print("y[n] = w[n] + 2·w[n-1]")
    print("Retardos: 2  |  Multiplicaciones efectivas: 4  |  Sumas: 4")

    print("\n--- Conclusión ---")
    print("La Directa II usa la mitad de retardos (2 vs 4) con el mismo")
    print("costo aritmético. Es más eficiente en memoria.")

    # ---- Diagrama Directa I ----
    fig, ax = plt.subplots()
    configurar_ejes(ax, "Ejercicio 4 — Realización Directa I",
                    xlim=(-1, 14), ylim=(-1, 8))

    y_in = 6.5
    # Cadena de x
    ax.text(-0.5, y_in, "x[n]", ha="right", va="center", fontsize=12)
    flecha(ax, -0.4, y_in, 1.0, y_in)
    ax.plot(1.0, y_in, "o", color="black", ms=6)
    ax.text(1.0, y_in + 0.35, "x[n]", ha="center", va="bottom", fontsize=10)

    dibujar_retardo(ax, 2.5, y_in)
    flecha(ax, 1.05, y_in, 2.0, y_in)
    flecha(ax, 3.0, y_in, 4.0, y_in)
    ax.plot(4.0, y_in, "o", color="black", ms=6)
    ax.text(4.0, y_in + 0.35, "x[n-1]", ha="center", va="bottom", fontsize=10)

    dibujar_retardo(ax, 5.5, y_in)
    flecha(ax, 4.05, y_in, 5.0, y_in)
    flecha(ax, 6.0, y_in, 7.0, y_in)
    ax.plot(7.0, y_in, "o", color="black", ms=6)
    ax.text(7.0, y_in + 0.35, "x[n-2]", ha="center", va="bottom", fontsize=10)

    # Multiplicadores b
    dibujar_multiplicador(ax, 1.0, 5.0, "b₀=1")
    dibujar_multiplicador(ax, 4.0, 5.0, "b₁=2")
    dibujar_multiplicador(ax, 7.0, 5.0, "b₂=0")
    flecha(ax, 1.0, y_in - 0.1, 1.0, 5.0 + 0.3)
    flecha(ax, 4.0, y_in - 0.1, 4.0, 5.0 + 0.3)
    flecha(ax, 7.0, y_in - 0.1, 7.0, 5.0 + 0.3)

    # Sumador v[n]
    dibujar_sumador(ax, 4.0, 4.0)
    flecha(ax, 1.0, 5.0 - 0.3, 4.0 - 0.25, 4.0)
    flecha(ax, 4.0, 5.0 - 0.3, 4.0, 4.0 + 0.25)
    flecha(ax, 7.0, 5.0 - 0.3, 4.0 + 0.25, 4.0)
    ax.text(4.0, 4.4, "v[n]", ha="center", va="bottom", fontsize=11)

    # Cadena de y
    y_y = 2.5
    ax.plot(4.0, y_y, "o", color="black", ms=6)
    ax.text(4.0, y_y + 0.35, "y[n]", ha="center", va="bottom", fontsize=10)
    flecha(ax, 4.0, 4.0 - 0.25, 4.0, y_y + 0.05)

    dibujar_retardo(ax, 5.5, y_y)
    flecha(ax, 4.05, y_y, 5.0, y_y)
    flecha(ax, 6.0, y_y, 7.0, y_y)
    ax.plot(7.0, y_y, "o", color="black", ms=6)
    ax.text(7.0, y_y + 0.35, "y[n-1]", ha="center", va="bottom", fontsize=10)

    dibujar_retardo(ax, 8.5, y_y)
    flecha(ax, 7.05, y_y, 8.0, y_y)
    flecha(ax, 9.0, y_y, 10.0, y_y)
    ax.plot(10.0, y_y, "o", color="black", ms=6)
    ax.text(10.0, y_y + 0.35, "y[n-2]", ha="center", va="bottom", fontsize=10)

    # Realimentaciones a1, a2
    dibujar_multiplicador(ax, 7.0, 1.2, "a₁=1.5")
    dibujar_multiplicador(ax, 10.0, 1.2, "a₂=-0.9")
    flecha(ax, 7.0, y_y - 0.1, 7.0, 1.2 + 0.3)
    flecha(ax, 10.0, y_y - 0.1, 10.0, 1.2 + 0.3)

    # Sumador final y[n]
    dibujar_sumador(ax, 4.0, 1.2)
    flecha(ax, 7.0, 1.2 - 0.3, 4.0 + 0.25, 1.2)
    flecha(ax, 10.0, 1.2 - 0.3, 4.0 - 0.25, 1.2)
    flecha(ax, 4.0, 1.2 - 0.25, 4.0, y_y - 0.1)

    # Salida
    flecha(ax, 10.05, y_y, 12.0, y_y)
    ax.text(12.1, y_y, "y[n]", ha="left", va="center", fontsize=12)

    plt.tight_layout()
    plt.savefig("ejercicio4_directa1.png", dpi=150)
    plt.show()

    # ---- Diagrama Directa II ----
    fig, ax = plt.subplots()
    configurar_ejes(ax, "Ejercicio 4 — Realización Directa II",
                    xlim=(-1, 13), ylim=(-1, 7))

    # Entrada
    y_in = 5.5
    ax.text(-0.5, y_in, "x[n]", ha="right", va="center", fontsize=12)
    flecha(ax, -0.4, y_in, 1.0, y_in)

    # Sumador de entrada -> w[n]
    dibujar_sumador(ax, 1.0, y_in)
    flecha(ax, 1.25, y_in, 3.0, y_in)
    ax.plot(3.0, y_in, "o", color="black", ms=6)
    ax.text(3.0, y_in + 0.35, "w[n]", ha="center", va="bottom", fontsize=11)

    # Cadena w
    dibujar_retardo(ax, 4.5, y_in)
    flecha(ax, 3.05, y_in, 4.0, y_in)
    flecha(ax, 5.0, y_in, 6.0, y_in)
    ax.plot(6.0, y_in, "o", color="black", ms=6)
    ax.text(6.0, y_in + 0.35, "w[n-1]", ha="center", va="bottom", fontsize=10)

    dibujar_retardo(ax, 7.5, y_in)
    flecha(ax, 6.05, y_in, 7.0, y_in)
    flecha(ax, 8.0, y_in, 9.0, y_in)
    ax.plot(9.0, y_in, "o", color="black", ms=6)
    ax.text(9.0, y_in + 0.35, "w[n-2]", ha="center", va="bottom", fontsize=10)

    # Realimentaciones a1, a2 hacia sumador de entrada
    dibujar_multiplicador(ax, 6.0, 3.5, "a₁=1.5")
    dibujar_multiplicador(ax, 9.0, 3.5, "a₂=-0.9")
    flecha(ax, 6.0, y_in - 0.1, 6.0, 3.5 + 0.3)
    flecha(ax, 9.0, y_in - 0.1, 9.0, 3.5 + 0.3)

    flecha(ax, 6.0, 3.5 - 0.3, 1.0 + 0.25, y_in)
    flecha(ax, 9.0, 3.5 - 0.3, 1.0 - 0.25, y_in)

    # Ramas de salida b0, b1, b2
    dibujar_multiplicador(ax, 3.0, 1.5, "b₀=1")
    dibujar_multiplicador(ax, 6.0, 1.5, "b₁=2")
    dibujar_multiplicador(ax, 9.0, 1.5, "b₂=0")
    flecha(ax, 3.0, y_in - 0.1, 3.0, 1.5 + 0.3)
    flecha(ax, 6.0, y_in - 0.1, 6.0, 1.5 + 0.3)
    flecha(ax, 9.0, y_in - 0.1, 9.0, 1.5 + 0.3)

    # Sumador de salida
    dibujar_sumador(ax, 6.0, 0.3)
    flecha(ax, 3.0, 1.5 - 0.3, 6.0 - 0.25, 0.3)
    flecha(ax, 6.0, 1.5 - 0.3, 6.0, 0.3 + 0.25)
    flecha(ax, 9.0, 1.5 - 0.3, 6.0 + 0.25, 0.3)

    flecha(ax, 6.0, 0.3 - 0.25, 11.0, 0.3 - 0.25)
    ax.text(11.1, 0.3 - 0.25, "y[n]", ha="left", va="center", fontsize=12)

    plt.tight_layout()
    plt.savefig("ejercicio4_directa2.png", dpi=150)
    plt.show()


# ============================================================
# Ejecución
# ============================================================

if __name__ == "__main__":
    ejercicio3()
    ejercicio4()