Requisitos

Python 3.8+

bibliotecas

numpy matplotlib

Estructura de archivos

ejercicio3.py	TDF de señales elementales (N=8) y reconstrucción a partir del espectro
ejercicio6.py	Matriz de Fourier F6, TDF, SDF y autocorrelación circular (N=6)

ejercicio3.py — TDF de señales elementales

Calcula la Transformada Discreta de Fourier de cinco señales de longitud N = 8 y analiza sus espectros (parte real, parte imaginaria y módulo).

Señales analizadas (incisos a–e):

a) Impulso: x[n] = [1, 0, 0, 0, 0, 0, 0, 0]
b) Todos unos: x[n] = [1, 1, 1, 1, 1, 1, 1, 1]
c) Impulso corrido: x[n] = [0, 0, 0, 1, 0, 0, 0, 0]
d) Rectángulo: x[n] = [1, 1, 1, 0, 0, 0, 0, 0]
e) Rectángulo simétrico: x[n] = [1, 1, 0, 0, 0, 0, 0, 1]

Para cada señal se muestra:

La secuencia en el dominio del tiempo.
La parte real e imaginaria de X[k].
El módulo |X[k]|.

Además, se imprime en consola la TDF numérica redondeada a 4 decimales para validación.

Inciso f) Reconstruye la secuencia x[n] a partir del espectro X^d[k] = e^(j5kπ/8) mediante la TDF inversa (np.fft.ifft). La secuencia resultante es compleja y se grafica mostrando parte real e imaginaria.

Salida: una figura con 5 filas × 3 columnas de subgráficos (tiempo, Re/Im, módulo), una figura adicional para el inciso f), y resultados numéricos en consola.

ejercicio6.py — Matriz de Fourier, TDF y SDF (N=6)

Trabaja con la secuencia x[n] = [3, 2, 1, 0, 1, 2] de longitud N = 6 y desarrolla los siguientes incisos:

a) Gráfico de la secuencia original x[n].
b) Construcción explícita de la matriz de Fourier F6 (6×6) con elementos W6^(k·m), donde W6 = e^(-j2π/6). Se imprime redondeada a 3 decimales.
c) Cálculo de la TDF como producto matricial X_d = F6 · x. Se imprime el resultado complejo.
d) Cálculo de las frecuencias físicas asociadas a cada bin para un período de muestreo T = 1 ms: f_k = k / (N·T), con k = 0, 1, ..., N-1.
e) Cálculo de los coeficientes de la Serie Discreta de Fourier (SDF) como X_sdf = X_d / N.
g) Cálculo de la autocorrelación circular mediante IFFT(|X_d|²). A partir del módulo del espectro |X_d|, se generan dos secuencias:

     y1[n]: TDF de módulo real (fase cero).
     y2[n]: TDF con fase lineal correspondiente a un desplazamiento circular de m = 1 muestra.

Salida: un gráfico de x[n] y resultados numéricos impresos en consola (matriz F6, TDF, frecuencias, SDF, autocorrelación y secuencias y1, y2).
Orden de ejecución


