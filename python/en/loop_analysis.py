# loop_analysis.py  (Experimental Physics III, hysteresis loop)
# Python version of loop_analysis.m: converts the oscilloscope voltages
# into H and B, plots the loop and computes its area.
# Usage: python loop_analysis.py  (reads ciclo.csv in this folder or the one above)
import os
import numpy as np
import matplotlib.pyplot as plt

# Oscilloscope data: columns t, Vx (across R1), Vy (across C)
# Looks for ciclo.csv (your data) and, if missing, the simulated data
fichero = None
for nombre in ['ciclo.csv', 'ciclo_ejemplo.csv']:
    for carpeta in ['.', '..', os.path.join('..', 'datos'),
                    os.path.join('..', '..'),
                    os.path.join('..', '..', 'datos')]:
        ruta = os.path.join(carpeta, nombre)
        if fichero is None and os.path.exists(ruta):
            fichero = ruta
print('Data:', fichero)
d = np.genfromtxt(fichero, delimiter=',')
d = d[~np.isnan(d).any(axis=1)]      # drop headers and empty rows
t = d[:, 0]
Vx = d[:, 1] - d[:, 1].mean()        # centre the loop
Vy = d[:, 2] - d[:, 2].mean()

# Bench data (replace with your own)
N1, N2 = 300, 50                     # turns
l = 0.10                             # mean length (m)
A = 1.0e-4                           # cross-section (m^2)
R1, R2, C = 1.0, 100e3, 1e-6

H = N1 * Vx / (R1 * l)               # A/m
B = R2 * C * Vy / (N2 * A)           # T
plt.plot(H, B)
plt.grid(True)
plt.xlabel('H (A/m)')
plt.ylabel('B (T)')

# Area of a single period (f = 50 Hz), polygon formula
k = t < t[0] + 1 / 50
x, y = H[k], B[k]
w = 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))
print(f'Loss per cycle: {w:.1f} J/m^3')
plt.show()
