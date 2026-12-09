Requisitos

Python 3.8+

bibliotecas

numpy matplotlib


El script está dividido en dos funciones principales:

ejercicio3(): resuelve el FIR simétrico de coeficientes h=[1,2,3,2,1].

ejercicio4(): resuelve las realizaciones Directa I y Directa II del filtro H(z)=(1+2z^−1)/(1−1,5z^−1+0,9z^−2).

Además, incluye funciones auxiliares para dibujar los bloques de los diagramas:

dibujar_retardo(): dibuja un bloque de retardo z^−1.
dibujar_sumador(): dibuja un sumador circular.
dibujar_multiplicador(): dibuja un multiplicador triangular con su coeficiente.
flecha(): dibuja una flecha entre dos puntos.
configurar_ejes(): configura los ejes del gráfico.


