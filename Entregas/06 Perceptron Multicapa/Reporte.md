# Tarea 6: Perceptrón multicapa. Más capas en el perceptrón multicapa (Iris)

## 1. Configuración experimental

- **Dataset:** Iris (150 muestras, 4 atributos de entrada y 3 clases codificadas en *one-hot*).
- **Hiperparámetros fijos:** Error cuadrático medio (`MSE`), optimizador `SGD` con $\eta = 0.03$ y `500` épocas.
- **Topologías y activaciones evaluadas:**
  - **NumPy (a mano):**
    - **Original ($4 \times 3 \times 3$):** `sigmoid` en capa oculta y salida (27 parámetros entrenables).
    - **Extendida ($4 \times 3 \times 3 \times 3 \times 3$):** `sigmoid` en las 3 capas ocultas y en la salida (51 parámetros entrenables).
  - **Keras (Sequential):**
    - **Original ($4 \times 3 \times 3$):** `sigmoid` en capa oculta y salida (27 parámetros entrenables).
    - **Extendida ($4 \times 3 \times 3 \times 3 \times 3$):** `sigmoid` en las 3 capas ocultas y `softmax` en la capa de salida (`layer4`), siguiendo la indicación vista en clase (51 parámetros entrenables).
- **Entorno:** Google Colab (las evidencias del entorno se encuentran en el apartado de [evidencias y adjuntos](#5-evidencias-y-adjuntos).

## 2. Gráficas de error y `model.summary()`

### Implementación manual en NumPy

| Topografía $4 \times 3 \times 3$ | Topografía $4 \times 3 \times 3 \times 3 \times 3$ |
| :---: | :---: |
| ![NumPy, $4 \times 3 \times 3$](<01_original_plot.png>) | ![NumPy, $4 \times 3 \times 3 \times 3 \times 3$](<01_addedLayers_plot.png>) |

### Implementación con Keras

| Topografía $4 \times 3 \times 3$ | Topografía $4 \times 3 \times 3 \times 3 \times 3$ |
| :---: | :---: |
| ![Keras, $4 \times 3 \times 3$](<02_original_plot.png>) | ![Keras, $4 \times 3 \times 3 \times 3 \times 3$](<02_addedLayers_plot.png>) |

#### `model.summary()` de Keras $4 \times 3 \times 3$

```
Model: "sequential"

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Layer (type)                    ┃ Output Shape           ┃       Param # ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ layer1 (Dense)                  │ (None, 3)              │            15 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ layer2 (Dense)                  │ (None, 3)              │            12 │
└─────────────────────────────────┴────────────────────────┴───────────────┘

 Total params: 27 (108.00 B)

 Trainable params: 27 (108.00 B)

 Non-trainable params: 0 (0.00 B)
```

#### `model.summary()` de Keras $4 \times 3 \times 3 \times 3 \times 3$

```
Model: "sequential"

┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Layer (type)                    ┃ Output Shape           ┃       Param # ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ layer1 (Dense)                  │ (None, 3)              │            15 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ layer2 (Dense)                  │ (None, 3)              │            12 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ layer3 (Dense)                  │ (None, 3)              │            12 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ layer4 (Dense)                  │ (None, 3)              │            12 │
└─────────────────────────────────┴────────────────────────┴───────────────┘

 Total params: 51 (204.00 B)

 Trainable params: 51 (204.00 B)

 Non-trainable params: 0 (0.00 B)
```

## 3. Tabla comparativa de resultados

| Implementación | Topología | Activación (ocultas / salida) | Error / Loss inicial | Error / Loss final (época 500) | Comportamiento observado |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **NumPy (a mano)** | $4 \times 3 \times 3$ | `sigmoid` / `sigmoid` | ~0.78 | **~0.07** (< 0.1) | Descenso rápido en las primeras ~40 épocas y convergencia suave y consistente. |
| **NumPy (a mano)** | $4 \times 3 \times 3 \times 3 \times 3$ | `sigmoid` / `sigmoid` | ~0.79 | **~0.23** *(o ~0.67)* | Muy inestable entre ejecuciones: suele estancarse en una meseta en `~0.67` antes de lograr caer. |
| **Keras (Sequential)** | $4 \times 3 \times 3$ | `sigmoid` / `sigmoid` | ~0.24 | **~0.16** | Caída inicial corta hasta época ~30 y luego descenso casi lineal y estable. |
| **Keras (Sequential)** | $4 \times 3 \times 3 \times 3 \times 3$ | `sigmoid` / `softmax` | ~0.229 | **~0.222** | Caída mínima al inicio y comportamiento asintótico estancado en `~0.222`. |


## 4. Observaciones

### Efecto de añadir dos capas ocultas: red original vs. red profunda

En ambas implementaciones, **la red original ($4 \times 3 \times 3$) superó de forma contundente y consistente a la red extendida ($4 \times 3 \times 3 \times 3 \times 3$)** dentro del límite de 500 épocas:

#### Notebook 01. Implementación manual con NumPy

La red original bajó sin problemas por debajo de `0.1` (`~0.07` en la época 500) en prácticamente cualquier corrida. En cambio, al agregar dos capas extra el comportamiento se volvió muy errático: en la mejor corrida capturada ([`01_addedLayers_plot.png`](<01_addedLayers_plot.png>)) se distinguen cuatro fases:

1. Una caída inicial brusca,
2. Una larga meseta plana alrededor de `0.67` hasta la época ~280,
3. Una caída repentina hacia `~0.36`,
4. Y finalmente, un pequeño rebote antes de cerrar apenas arriba de `0.22`.

Sin embargo, en algunas ejecuciones ni siquiera alcanzaba a salir de la meseta, terminando las 500 épocas con un error estancado en `~0.67`.

#### Notebook 02. Implementación con Keras

Los resultados fueron mucho más estables entre corridas, pero mantuvieron exactamente la misma tendencia. La red original arrancó cerca de `0.24`, bajó rápido hacia `0.215` alrededor de la época 40 y luego descendió de forma casi recta hasta `~0.159`. La versión profunda (con `softmax` en la salida) cayó ligeramente en las primeras 80 épocas y se quedó completamente plana de forma asintótica en `~0.222`, sin lograr bajar de ese umbral salvo en raras ocasiones con pesos iniciales muy favorables.

### ¿Por qué las curvas de NumPy y Keras difieren con la misma topología?

Aunque ambas notebooks comparten la misma estructura base, `MSE` y $\eta = 0.03$, sus curvas no son idénticas por cinco diferencias clave de implementación:

1. **Escala del error (`MSE`):** En NumPy, `calculate_error()` suma el error cuadrático de las 3 neuronas de salida sin dividir entre 3 (`err = np.power(err, 2).sum()`), mientras que `MeanSquaredError()` en Keras promedia sobre las 3 salidas. Por eso los valores de Keras son aproximadamente un tercio de los de NumPy (nótese que la meseta de `0.667` en NumPy equivale exactamente a `0.222` en Keras).
2. **Inicialización de pesos:** `generate_weights()` en NumPy inicializa pesos aleatorios uniformes en `[-0.5, 0.5]` (`np.random.rand() - 0.5`), generando mayor varianza entre corridas (lo que explica por qué la red profunda a veces logra romper la meseta en NumPy), mientras que Keras usa inicialización *Glorot/Xavier* con varianza más acotada.
3. **Orden de los datos:** `model.fit()` en Keras baraja las muestras en cada época (`shuffle=True`), suavizando la trayectoria, mientras que el ciclo manual recorre el arreglo `X` en orden fijo.
4. **Activación de salida en la red profunda:** En la red extendida de Keras se usó `softmax` en `layer4` (normalizando las 3 salidas para que sumen 1), mientras que la red extendida en NumPy mantuvo `sigmoid` independiente en cada neurona de salida.

### ¿Tiene sentido que una red más profunda no aprenda mejor en Iris?

Sí, y la razón es simple. La topografía $4 \times 3 \times 3 \times 3 \times 3$ queda grande para un problema tan sencillo.

En terminos simples, los modelos extendidos tienen más *perillas que calibrar*, así que el modelo más pequeño tiene algo de ventaja mientras el periodo de entrenamiento sea corto.

Una sola capa oculta de 3 neuronas (27 parámetros), al pasar a 3 capas ocultas (51 parámetros) hay casi el doble de pesos que coordinar en apenas 500 épocas, introduciendo más grados de libertad que tardan mucho más en estabilizarse. 

## 5. Evidencias y adjuntos

Se adjuntan los siguientes archivos:  

- [Notebook 01. NumPy Original ($4 \times 3 \times 3$)](<01_original_notebook.ipynb>)
  - [Gráfico de errores](<01_original_plot.png>)

- [Notebook 01. NumPy Extendida ($4 \times 3 \times 3 \times 3 \times 3$)](<01_addedLayers_notebook.ipynb>)
  - [Gráfico de errores](<01_addedLayers_plot.png>)

- [Notebook 02. Keras Original ($4 \times 3 \times 3$)](<02_original_notebook.ipynb>)
  - [Gráfico de errores](<02_original_plot.png>)

- [Notebook 02. Keras Extendida ($4 \times 3 \times 3 \times 3 \times 3$)](<02_addedLayers_notebook.ipynb>)
  - [Gráfico de errores](<02_addedLayers_plot.png>)

- Dos capturas del entorno en Colab: [Notebook 1 Original](<screenshot1.png>) y [Notebook 2 Extendida](<screenshot2.png>)

- [Requisitos](<requirements.txt>) de Python para experimentar con las notebooks localmente. (Se asume que ya tiene instalado `Jupyter` y/o `IPython`).
