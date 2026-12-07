# Ciclo de histéresis ferromagnético

*[English below](#english)*

Paso de las tensiones del osciloscopio a H y B, dibujo del ciclo y cálculo de la energía perdida por ciclo (su área).

| Archivo | Para qué |
|---|---|
| `analisis_ciclo.m` | Lee `ciclo.csv` (columnas: tiempo, Vx en R1, Vy en C), calcula H y B, dibuja el ciclo y calcula su área. Los datos del núcleo (espiras, longitud, sección, R1, R2 y C) son de ejemplo: sustitúyalos por los de su montaje. Es el código del guion. |
| `en/loop_analysis.m` | La misma versión con los comentarios en inglés. |

**Programas necesarios**
- MATLAB R2019a o posterior (usa `readmatrix`). No necesita toolboxes.
- Una forma de guardar los datos del osciloscopio en un archivo CSV (memoria USB o el programa del fabricante).

**Descargar:** botón verde «Code» → «Download ZIP». Descomprima la carpeta y ábrala en MATLAB como carpeta de trabajo.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
## English: Ferromagnetic Hysteresis Loop

Conversion of the oscilloscope voltages into H and B, plot of the loop and calculation of the energy lost per cycle (its area).

| File | Purpose |
|---|---|
| `en/loop_analysis.m` | Reads `ciclo.csv` (columns: time, Vx across R1, Vy across C), computes H and B, plots the loop and computes its area. The core data (turns, length, cross-section, R1, R2 and C) are examples: replace them with those of your set-up. This is the code in the lab script. |
| `analisis_ciclo.m` | Spanish version. |

**Required software**
- MATLAB R2019a or later (it uses `readmatrix`). No toolboxes needed.
- A way to save the oscilloscope data to a CSV file (USB stick or the manufacturer's software).

**Download:** green “Code” button → “Download ZIP”. Unzip the folder and open it in MATLAB as the working folder.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
