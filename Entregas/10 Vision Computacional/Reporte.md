# Tarea 10: Visión computacional — Detección de objetos con YOLOv8

## 1. Configuración experimental

- **Notebook base:** `original_yolo_notebook.ipynb`. Copia de `13 YOLO ultralytics.ipynb`, ejecutada en Google Colab con aceleración por GPU (T4).
- **Modelo y entrenamiento:** `yolov8n.pt` (arquitectura, dataset `coco128.yaml` y `epochs=3` sin cambios).
- **Imagen propia utilizada:** `IMG-20250202-WA0004.jpg`

## 2. Comparativa visual de detecciones

### Imágenes de muestra (Ultralytics)

| `zidane.jpg` (CLI) | `bus.jpg` (Python API) |
| :---: | :---: |
| ![Detección Zidane](<zidane_predict.jpg>) | ![Detección Bus](<bus_predict.jpg>) |

### Imagen propia (`IMG-20250202-WA0004.jpg`)

| Predicción CLI (`!yolo predict`) | Predicción Python (`model(..., save=True)`) |
| :---: | :---: |
| ![Mi foto CLI](<IMG-20250202-WA0004_predict_cli.jpg>) | ![Mi foto Python](<IMG-20250202-WA0004_predict_py.jpg>) |

## 3. Resumen de clases y detecciones

| Imagen | Método | Clases detectadas (con conteo) | Total de cajas |
| :--- | :---: | :--- | :---: |
| **`zidane.jpg`** | CLI (`yolov8n.pt`) | 2 `person`, 1 `tie` | 3 |
| **`bus.jpg`** | Python (`model(...)`) | 4 `person`, 1 `bus` | 5 |
| **`IMG-20250202-WA0004.jpg`** | CLI (`yolov8n.pt`) | 3  `person`, 1 `dining table`  | *(dato)* |
| **`IMG-20250202-WA0004.jpg`** | Python (`model(...)`) | 3  `person`, 1 `dining table` | *(dato)* |

## 4. Observaciones

### Clases detectadas en las fotos de Ultralytics vs. mi imagen

En todos los casos el modelo detectó con alta eficacia las cajas con personas.

### Objetos evidentes no etiquetados (y por qué ocurre)

Si bien el modelo pudo detectar correctamente que había una mesa que ocupaba la parte inferior de la foto, no fue capaz de reconocer los tenedores y cuchillos que se encontraban encima de ella, probablemente debido a que es un ángulo extremo.

### Coincidencia entre la predicción CLI y `model(...)` en Python

Hay 3 personas en el encuadre. Yendo de izquierda a derecha:
- La detección de la primera persona vió un decremento considerable de confianza, de `0.86` por la CLI a `0.80` con la API de Python. Es difícil tratar de explicar la caída en la confianza, lo único que se me ocurre es el hecho de que las partes más reconocibles de un ser humano, el rostro y una de las manos, se encuentran obstruidos por el micrófono y su atril. Posiblemente el modelo más entrenado le dió más peso a estos rasgos distinguibles.
- La detección de la segunda persona vió un muy ligero aumento en su indice de confianza. Me imagino que dicho aumento se debe a las siluetas de las manos y dedos mencionadas anteriormente, posiblemente el más entrenado (Python con 3 `epoch`) le dió más peso a dichos aspectos más sutiles. La confianza relativamente baja en ambos modelos puede deberse al color de la camisa, que se pierde ligeramente con el fondo blanco.
- La detección de la tercera persona no tuvo cambio alguno. La silueta y rasgos de la cara es sumamente clara, además de tener un buen contraste con la vestimenta oscura contra el fondo claro.

## 5. Evidencias y adjuntos

- Notebooks ejecutadas en Google Colab: [`original_yolo_notebook.ipynb`](<original_yolo_notebook.ipynb>) y [`modified_yolo_notebook.ipynb`](<modified_yolo_notebook.ipynb>)
- Imágenes en el modelo original: [`zidane.jpg`](<zidane.jpg>), [`bus.jpg`](<bus.jpg>) y sus respectivas predicciones [`zidane_predict.jpg`](<zidane_predict.jpg>), [`bus_predict.jpg`](<bus_predict.jpg>).
- Imágen propia utilizada en `modified_yolo_notebook.ipynb`: [`IMG-20250202-WA0004.jpg`](<IMG-20250202-WA0004.jpg>) y sus respectivas predicciones, [`IMG-20250202-WA0004_predict_cli.jpg`](<IMG-20250202-WA0004_predict_cli.jpg>) y [`IMG-20250202-WA0004_predict_py.jpg`](<IMG-20250202-WA0004_predict_py.jpg>).
- Captura del entorno en Colab: [`screenshot.png`](<screenshot.png>).