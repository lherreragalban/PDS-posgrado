Requisitos

    Python 3.8+

Librerías

    numpy, scipy, matplotlib

Ejercicio 2


Obtiene analíticamente la ganancia y la fase.

Determina los ceros de transmisión.

Grafica amplitud y fase con scipy.signal.freqz.


Ejercicio 3


Diseña un filtro FIR pasabanda para fs=11.025fs​=11.025 kHz, banda de paso 200200–40004000 Hz, atenuación al 1%1% (−40−40 dB), transición de 200200 Hz y ripple del 2%2%. Compara tres métodos:

    Ventana Kaiser (kaiserord + firwin2).

    Mínimos cuadrados (firls).

    Equiripple (remez).

Calcula el orden necesario y verifica que cumpla las especificaciones.

Ejercicio 4

Diseña filtros IIR pasa-bajos (Butterworth y Chebyshev) para fs=40fs​=40 kHz, fp=4fp​=4 kHz, Ap=0.1Ap​=0.1 dB, Aa=50Aa​=50 dB, con fa=10fa​=10 kHz o 1616 kHz. Aplica tres métodos de discretización:

    Invariante al impulso (cont2discrete con method='impulse').

    Bilineal sin predistorsión (bilinear).

    Bilineal con predistorsión (butter/cheby1 con fs).
