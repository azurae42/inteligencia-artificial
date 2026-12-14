# Tarea 7: Clustering K-medias. Separar los blobs y volver a elegir $k$

## 1. Configuración experimental

- **Notebook base:** Copia de `01 K-medias.ipynb`, ejecutada en Google Colab y guardada como `original_notebook.ipynb`.
- **Notebook modificada:** ejecutada en Google Colab, guardada como `modified_notebook.ipynb`.

- **Centros y desviaciones originales (Géron):**
```
blob_centers = np.array(
    [[ 0.2,  2.3],
     [-1.5 ,  2.3],
     [-2.8,  1.8],
     [-2.8,  2.8],
     [-2.8,  1.3]])
blob_std = np.array([0.4, 0.3, 0.1, 0.1, 0.1])
```

- **Centros y desviaciones modificados:**
```
blob_centers = np.array(
    [[ -2.2,  2.2],
     [-1.5 ,  2.3],
     [-0.7,  3.0],
     [-2.8,  2.8],
     [-1.8,  1.1]])
blob_std = np.array([0.4, 0.2, 0.1, 0.1, 0.1])
```

- **Parámetros fijos:** `n_samples = 2000`, `random_state = 7` en `make_blobs`, `random_state = 42` en `KMeans`, y barrido `kmeans_per_k` para $k = 1 \dots 9$.

## 2. Gráficas comparativas (Original vs. Modificado)

### Dispersión de los blobs (Scatter)

| Dataset Original | Dataset Modificado |
| :---: | :---: |
| ![Scatter Original](<original_blobs_plot.png>) | ![Scatter Modificado](<modified_blobs_plot.png>) |

### Regiones de Voronoi ($k = 5$)

| Dataset Original | Dataset Modificado |
| :---: | :---: |
| ![Voronoi Original](<original_voronoi_plot.png>) | ![Voronoi Modificado](<modified_voronoi_plot.png>) |

### Curva de inercia (Método del codo)

| Dataset Original | Dataset Modificado |
| :---: | :---: |
| ![Inercia Original](<original_inertia_vs_k_plot.png>) | ![Inercia Modificado](<modified_inertia_vs_k_plot.png>) |

### Puntaje de silueta (Silhouette Score)

| Dataset Original | Dataset Modificado |
| :---: | :---: |
| ![Silueta Original](<original_silhouette_score_vs_k_plot.png>) | ![Silueta Modificado](<modified_silhouette_score_vs_k_plot.png>) |

## 3. Tabla comparativa de métricas

| Métrica | Dataset Original | Dataset Modificado |
| :--- | :---: | :---: |
| **Inercia ($k=3$)** | ~653 | ~447 |
| **Inercia ($k=4$)** | ~262 | ~189 |
| **Inercia ($k=5$)** | ~224 | ~123 |
| **Inercia ($k=8$)** | ~127 | ~75 |
| **$k$ sugerido por el codo** | **4** | **4** |
| **$k$ con silueta máxima** | **4** (`~0.688` vs. `~0.627` en $k=5$) | **4** (`~0.664`, casi empatado con `~0.663` en $k=5$) |

## 4. Observaciones

### En los datos de Géron, ¿por qué el codo "prefiere" $k = 4$ si `make_blobs` usó 5 centros?

En la configuración original, los tres clusters compactos de la izquierda (`std = 0.1`) comparten exactamente la misma coordenada `x = -2.8` y dos de ellos están demasiado cerca verticalmente (`y = 1.8` y `y = 1.3`, separados por apenas `0.5`). Como resultado, K-means los agrupa como una sola nube alargada. Al pasar de $k = 3$ a $k = 4$, la inercia cae bruscamente (de `~653` a `~262`) porque se separan las cuatro agrupaciones principales; pero al subir a $k = 5$, el algoritmo simplemente parte esa nube compacta a la mitad (como se ve en `original_voronoi_plot.png`), logrando una reducción mínima de inercia (`~262` a `~224`) y una caída clara en el puntaje de silueta (`~0.688` a `~0.627`).

### Con los blobs separados, ¿el codo y la silueta coinciden en $k = 5$?

Sí coinciden entre sí, pero **ambos siguen marcando $k = 4$**, aunque por una razón distinta a la del dataset original:

- En la **curva de inercia**, el quiebre principal sigue ocurriendo en $k = 4$ (`~189`), aunque la transición hacia $k = 5$ (`~123`) se vuelve mucho más suave que en el original.

- En el **puntaje de silueta**, el máximo sigue estando en $k = 4$ (`~0.664`), pero la diferencia frente a $k = 5$ (`~0.663`) prácticamente desaparece (una diferencia de apenas `~0.001`, frente a la caída de `~0.06` que había antes), y la curva en general se vuelve mucho más suave y menos picuda.

### ¿Qué factor controla que el codo se mueva hacia $k = 5$?

Al revisar el scatter (`modified_blobs_plot.png`) y las regiones de Voronoi (`modified_voronoi_plot.png`), los tres clusters exteriores (`[-2.8, 2.8]`, `[-0.7, 3.0]` y `[-1.8, 1.1]`) quedaron perfectamente aislados. Sin embargo, los dos clusters centrales —`[-2.2, 2.2]` con `std = 0.4` y `[-1.5, 2.3]` con `std = 0.2`— quedaron a una distancia de apenas `~0.71` entre sí, menor al umbral de separación recomendado de $2(\sigma_1 + \sigma_2) = 2(0.4 + 0.2) = 1.20$.

Por eso la nube dispersa de `std = 0.4` se solapa con el cluster vecino y K-means los sigue interpretando como un solo bloque central cuando $k = 4$. Para mover tanto el codo como el pico de silueta claramente hacia $k = 5$, bastaría con **reducir `blob_std` de `0.4` a `0.15`–`0.2`** en el primer centro o **separar un poco más ambos centros** para eliminar ese solapamiento central.

## 5. Evidencias y adjuntos

Se adjuntan los siguientes archivos:

- [Notebook Original, copia de `01 K-medias.ipynb`](<original_notebook.ipynb>)
  - [Scatter Original](<original_blobs_plot.png>)
  - [Voronoi Original](<original_voronoi_plot.png>)
  - [Inercia Original](<original_inertia_vs_k_plot.png>)
  - [Silueta Original](<original_silhouette_score_vs_k_plot.png>)
- [Notebook Modificada](<modified_notebook.ipynb>).
  - [Scatter Modificado](<modified_blobs_plot.png>)
  - [Voronoi Modificado](<modified_voronoi_plot.png>)
  - [Inercia Modificado](<modified_inertia_vs_k_plot.png>)
  - [Silueta Modificado](<modified_silhouette_score_vs_k_plot.png>)
- Capturas de las Notebooks en Colab: [Notebook Original](<screenshot2.png>) y [Notebook Modificada](<screenshot1.png>)
- [Requisitos](<requirements.txt>) de Python para experimentar con las notebooks localmente. (Se asume que ya tiene instalado `Jupyter` y/o `IPython`).
