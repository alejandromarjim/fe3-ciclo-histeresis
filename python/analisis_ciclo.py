# analisis_ciclo.py  (Fisica Experimental III, ciclo de histeresis)
# Version en Python de analisis_ciclo.m: pasa las tensiones del
# osciloscopio a H y B, dibuja el ciclo y calcula su area.
# Uso: python analisis_ciclo.py  (lee ciclo.csv de esta carpeta o de la de arriba)
import os
import numpy as np
import matplotlib.pyplot as plt

# Datos del osciloscopio: columnas t, Vx (en R1), Vy (en C)
# Busca ciclo.csv (sus datos) y, si no esta, los datos simulados
fichero = None
for nombre in ['ciclo.csv', 'ciclo_ejemplo.csv']:
    for carpeta in ['.', '..', os.path.join('..', 'datos'),
                    os.path.join('..', '..'),
                    os.path.join('..', '..', 'datos')]:
        ruta = os.path.join(carpeta, nombre)
        if fichero is None and os.path.exists(ruta):
            fichero = ruta
print('Datos:', fichero)
d = np.genfromtxt(fichero, delimiter=',')
d = d[~np.isnan(d).any(axis=1)]      # quita cabeceras y filas vacias
t = d[:, 0]
Vx = d[:, 1] - d[:, 1].mean()        # centrar el ciclo
Vy = d[:, 2] - d[:, 2].mean()

# Datos del puesto (sustituir por los propios)
N1, N2 = 300, 50                     # espiras
l = 0.10                             # longitud media (m)
A = 1.0e-4                           # seccion (m^2)
R1, R2, C = 1.0, 100e3, 1e-6

H = N1 * Vx / (R1 * l)               # A/m
B = R2 * C * Vy / (N2 * A)           # T
plt.plot(H, B)
plt.grid(True)
plt.xlabel('H (A/m)')
plt.ylabel('B (T)')

# Area de un solo periodo (f = 50 Hz), formula del poligono
k = t < t[0] + 1 / 50
x, y = H[k], B[k]
w = 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))
print(f'Perdida por ciclo: {w:.1f} J/m^3')
plt.show()
