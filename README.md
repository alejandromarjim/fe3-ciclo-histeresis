# Ciclo de histéresis ferromagnético

*[English below](#english)*

Paso de las tensiones del osciloscopio a H y B, dibujo del ciclo y cálculo de la energía perdida por ciclo (su área). Se puede trabajar en **MATLAB** o en **Python**.

**Datos de ejemplo:** `datos/ciclo_ejemplo.csv` son dos periodos de un ciclo **simulado** de acero al silicio (H máximo 600 A/m, campo coercitivo 60 A/m, B de saturación 1,5 T), con el formato de un osciloscopio y los datos del núcleo del guion.

**Carpetas:** elija la de MATLAB o la de Python; las dos hacen lo mismo.
- `matlab/`: los programas de MATLAB (en `matlab/en/`, con los comentarios en inglés).
- `python/`: los mismos programas en Python, como archivos `.py` y como cuadernos de Jupyter `.ipynb` (en `python/en/`, con los comentarios en inglés), y `requirements.txt` con las librerías.
- `datos/`: datos de ejemplo para probar el código antes de la práctica.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB (carpeta `matlab/`)

| Archivo | Para qué |
|---|---|
| `matlab/analisis_ciclo.m` | Lee `ciclo.csv` (columnas: tiempo, Vx en R1, Vy en C), calcula H y B, dibuja el ciclo y calcula su área. Los datos del núcleo son de ejemplo: sustitúyalos por los de su montaje. Es el código del guion. |
| `matlab/en/loop_analysis.m` | La misma versión con los comentarios en inglés. |

**Necesita:** MATLAB R2019a o posterior (usa `readmatrix`), sin toolboxes. Para probarlo antes de la práctica, copie `datos/ciclo_ejemplo.csv` a la carpeta `matlab` con el nombre `ciclo.csv`.

## Opción 2: Python (carpeta `python/`, sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/analisis_ciclo.py` y `.ipynb` | El mismo análisis (el área se calcula con la fórmula del polígono, como `polyarea`). Buscan `ciclo.csv` en la carpeta `python/` o en la raíz; si no está, usan `datos/ciclo_ejemplo.csv`. |
| `python/en/` | Las mismas versiones con los comentarios en inglés. |

**Librerías** (`python/requirements.txt`): numpy, matplotlib y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Ferromagnetic Hysteresis Loop

Conversion of the oscilloscope voltages into H and B, plot of the loop and calculation of the energy lost per cycle (its area). You can work in **MATLAB** or in **Python**.

**Sample data:** `datos/ciclo_ejemplo.csv` holds two periods of a **simulated** silicon-steel loop (maximum H 600 A/m, coercive field 60 A/m, saturation B 1.5 T), in an oscilloscope format and with the core data of the lab script.

**Folders:** choose the MATLAB one or the Python one; both do the same.
- `matlab/`: the MATLAB programs (in `matlab/en/`, with comments in English).
- `python/`: the same programs in Python, as `.py` files and as Jupyter notebooks `.ipynb` (in `python/en/`, with comments in English), and `requirements.txt` with the libraries.
- `datos/`: sample data to try the code before the lab session.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB (`matlab/` folder)

| File | Purpose |
|---|---|
| `matlab/en/loop_analysis.m` | Reads `ciclo.csv` (columns: time, Vx across R1, Vy across C), computes H and B, plots the loop and computes its area. The core data are examples: replace them with those of your set-up. This is the code in the lab script. |
| `matlab/analisis_ciclo.m` | Spanish version. |

**Requires:** MATLAB R2019a or later (it uses `readmatrix`), no toolboxes. To try it before the lab session, copy `datos/ciclo_ejemplo.csv` into the `matlab` folder as `ciclo.csv`.

## Option 2: Python (`python/` folder, without MATLAB)

| File | Purpose |
|---|---|
| `python/en/loop_analysis.py` and `.ipynb` | The same analysis (the area is computed with the polygon formula, like `polyarea`). They look for `ciclo.csv` in the `python/` folder or in the root; if it is not there, they use `datos/ciclo_ejemplo.csv`. |
| `python/` | Spanish versions. |

**Libraries** (`python/requirements.txt`): numpy, matplotlib and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
