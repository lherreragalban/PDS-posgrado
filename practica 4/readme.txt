Requisitos

  Python 3.8+

Bibliotecas:

    numpy matplotlib scipy

Estructura de archivos

ejercicio1.py	Análisis tiempo-frecuencia de señales elementales (módulo y fase)
ejercicio4.py	Detección de señal débil con distintas ventanas
ejercicio5.py	Estimación de frecuencias con FFT y Chirp-Z
ejercicio6.py	Análisis espectral de EEG: fs, periodograma y Welch

ejercicio1.py — Análisis tiempo-frecuencia de señales elementales

Genera cinco señales con fs = 1000 Hz, N = 1024 muestras y calcula su FFT, mostrando para cada una:
    La señal en el dominio del tiempo.
    El módulo en dB en el rango [0, fs).
    El módulo en dB con fftshift (espectro bilateral).
    La fase con fftshift.

Señales analizadas:

a) Sinusoidal de 100 Hz con amplitud 5.
b) Sinusoidal en un bin exacto (20·fs/N), amplitud 5.
c) Suma de 100 Hz (A=5) y 400 Hz (A=1).
d) Onda cuadrada de 200 Hz (pico a pico 2).
e) AM: 100 Hz modulada por 20 Hz.

Para cada señal, el script busca picos en zonas de frecuencia de interés y reporta en consola la frecuencia y amplitud del pico (en lineal y dB). El módulo se normaliza como |X|/(N/2).

Salida: una figura con 5 filas × 4 columnas de subgráficos y resultados numéricos en consola.

ejercicio4.py — Detección de señal débil con ventanas

Analiza la capacidad de distintas ventanas para detectar una señal débil (A2 = 0.01, es decir −40 dB) en presencia de una señal fuerte (A1 = 1.0), separadas por f2 − f1 = 6·fs/N. Parámetros: fs = 1000 Hz, N = 1024.

Casos evaluados (variando la posición de f1 y la ventana):

a) f1 = 10·fs/N, ventana rectangular.
b) f1 = 10.5·fs/N, rectangular.
c) f1 = 10.25·fs/N, rectangular.
d) f1 = 10.5·fs/N, triangular (Bartlett).
e) f1 = 10.5·fs/N, Hamming.
f) f1 = 10.5·fs/N, Blackman.
g) f1 = 10.5·fs/N, Kaiser β = 8.

Para cada caso se calcula |FFT(s·w)| normalizado, se referencia el pico de f1 a 0 dB y se mide el nivel relativo del pico de f2. Si el pico de f2 supera −38 dB se concluye que la señal débil está enmascarada por el derrame espectral de f1; en caso contrario, es detectable.

Salida: una figura con 7 subgráficos (uno por caso), cada uno con la curva en dB relativa a f1 y una línea de referencia en −40 dB (nivel real de la señal débil), más resultados en consola.

ejercicio5.py — Estimación de frecuencias con FFT y Chirp-Z

Carga sinusoides.mat (señal compuesta por varias sinusoides de frecuencias cercanas) y estima sus parámetros.

a) Calcula el espectro con distintas ventanas (rectangular, Hamming, Blackman, Kaiser β=10) y lo grafica en dB. Se observa que con ventana Blackman se distinguen las componentes, mientras que con FFT normal las frecuencias cercanas no se resuelven bien.
b) Aplica la Transformada Chirp-Z (CZT) para hacer un zoom espectral alrededor del pico principal. Usa M = 4096 puntos entre f_centro − 3Δf y f_centro + 3Δf. Localiza los 3 picos más altos con find_peaks y reporta frecuencia y amplitud estimadas.
c) Calcula la separación mínima entre las frecuencias estimadas (df_sep) y, con un factor de sobreventaneo ALP = 8 y una ventana propuesta (Kaiser β=8), estima el largo N necesario para resolverlas: N_nec ≈ ALP·fs/df_sep. Compara con el largo actual de la señal.

Salida: dos figuras (espectro con ventanas y zoom con CZT) y resultados numéricos en consola.

ejercicio6.py — Análisis espectral de EEG

Carga eeg.mat y realiza el análisis espectral de la señal.

a) Determina la frecuencia de muestreo probando candidatos (250, 500, 1000, 2000 Hz) y buscando un pico de interferencia de línea en 50 Hz o 100 Hz. El fs que produce un pico cerca de esas frecuencias se toma como correcto.
b) Calcula el periodograma promediado (con 50 % de solapamiento) para dos resoluciones:
        Δf = 0.1 Hz → N = fs/0.1 muestras por segmento.
        Δf = 1 Hz → N = fs/1 muestras por segmento.
   Se grafican ambas PSD en escala logarítmica.
c) Calcula el periodograma de Welch con ventana de Hann para las mismas dos resoluciones (nperseg = N_01 y N_1, con noverlap = nperseg//2). Se grafican ambas PSD.

Salida: dos figuras (periodograma promediado y Welch) con dos subgráficos cada una, y resultados en consola (N total, fs determinado, largos de segmento).