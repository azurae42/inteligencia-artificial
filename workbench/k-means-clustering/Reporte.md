# Tarea 7: Clustering K-medias — Separar los blobs y volver a elegir $k$

## 1. Configuración experimental
- **Notebook base:** `01 K-medias.ipynb` (ejecutada en Google Colab).
- **Parámetros fijos:** `n_samples = 2000`, `random_state = 7` en `make_blobs`, `random_state = 42` en `KMeans`, y barrido `kmeans_per_k` para $k = 1 \dots 9$.

- **Centros y desviaciones originales (Géron):**
`blob_centers = np.array([[0.2, 2.3], [-1.5, 2.3], [-2.8, 1.8], [-2.8, 2.8], [-2.8, 1.3]])`
`blob_std = np.array([0.4, 0.3, 0.1, 0.1, 0.1])`

- **Centros y desviaciones modificados:**
`blob_centers = np.array([[-2.2, 2.2], [-1.5 , 2.3], [-0.7, 3.0], [-2.8, 2.8], [-1.8, 1.1]])`
`blob_std = np.array([0.4, 0.2, 0.1, 0.1, 0.1])`

## 2. Gráficas comparativas (Original vs. Modificado)
*(incluir los 4 pares de gráficas: scatter, voronoi, curva de inercia/codo y curva de silueta).*

## 3. Tabla comparativa de métricas

| Métrica | Dataset Original (Géron) | Dataset Modificado (Separado) |
| :--- | :---: | :---: |
| **Inercia ($k=3$)** | *(dato)* | *(dato)* |
| **Inercia ($k=5$)** | *(dato)* | *(dato)* |
| **Inercia ($k=8$)** | *(dato)* | *(dato)* |
| **$k$ sugerido por el codo** | 4 | *(dato)* |
| **$k$ con silueta máxima** | *(dato)* | *(dato)* |

## 4. Observaciones

### En los datos de Géron, ¿por qué el codo "prefiere" $k = 4$ si `make_blobs` usó 5 centros?


### Con los blobs separados, ¿el codo y la silueta coinciden en $k = 5$?


### ¿Qué factor controla que el codo se mueva hacia $k = 5$?


## 5. Evidencias y adjuntos
*(Enlistar notebook ejecutada en Colab, las 8 gráficas y la captura del entorno Colab).*