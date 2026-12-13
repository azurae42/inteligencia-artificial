# Tarea 4: Búsqueda no informada. Comparar BFS, UCS, DFS, DLS e IDS en el mapa de Rumania

## 1. Instancia elegida y subgrafo
* **Partida:** Zerind
* **Destino:** Urziceni

* **Diagrama del subgrafo relevante:**

![Grafo de los nodos](image.png)

## 2. Tabla comparativa de resultados

| Algoritmo | Camino (Path) | Profundidad (hops) | Costo (km) | Expandidos | Generados | Frontera máx. |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **BFS** | Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 5 | 610 | 9 | 25 | 4 |
| **UCS** | Zerind → Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest → Urziceni | 6 | **578** | 13 | 35 | 4 |
| **DFS** | Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 5 | 610 | 11 | 29 | 6 |
| **DLS (limit=3)** | *cutoff* | — | — | 6 | 18 | 7 |
| **DLS (limit=4)** | *cutoff* | — | — | 13 | 35 | 7 |
| **DLS (limit=5)** | Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 5 | 610 | 5 | 10 | 9 |
| **DLS (limit=6)** | Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 5 | 610 | 7 | 14 | 9 |
| **IDS** | Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni | 5 | 610 | 28 | 75 | 9 |

## 3. Análisis y observaciones

### 3.1. Comparación entre BFS y UCS: optimalidad en saltos vs. optimalidad en distancia
Para la instancia **Zerind → Urziceni**, **BFS** y **UCS** devuelven caminos distintos porque optimizan métricas diferentes:

* **BFS (Búsqueda en Anchura):** Encuentra el camino con el **menor número de carreteras (5 saltos)**: `Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni`, con un costo total de **610 km** (expandiendo 9 nodos y generando 25). Al emplear una cola FIFO, BFS explora nivel por nivel y se detiene en cuanto alcanza la meta a profundidad 5, sin considerar la longitud individual de cada tramo (como el segmento largo `Fagaras → Bucharest` de 211 km).
* **UCS (Búsqueda de Costo Uniforme):** Encuentra el camino óptimo en **distancia total (578 km)** mediante la ruta `Zerind → Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest → Urziceni`, aun cuando requiere **6 carreteras** (un salto adicional) y mayor esfuerzo computacional (13 nodos expandidos y 35 generados). Como UCS ordena su frontera por costo acumulado $g(n)$, descarta temporalmente el salto directo por Fagaras ($75 + 140 + 99 + 211 = 525\text{ km}$ hasta Bucharest) al descubrir que el desvío por Rimnicu Vilcea y Pitesti llega a Bucharest con menor costo acumulado ($75 + 140 + 80 + 97 + 101 = 493\text{ km}$), ahorrando **32 km** en el trayecto final hacia Urziceni ($493 + 85 = 578\text{ km}$ vs. $525 + 85 = 610\text{ km}$).

### 3.2. Coincidencia entre IDS y BFS en profundidad y ruta
**IDS (Búsqueda en Profundidad Iterativa)** finaliza en `last_limit=5` y devuelve exactamente la misma ruta (`Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni`), profundidad (**5 carreteras**) y costo (**610 km**) que **BFS**. 

Esto ocurre porque IDS ejecuta búsquedas en profundidad acotadas incrementando el límite de uno en uno (`limit = 0, 1, 2, 3, 4, 5`). Al agotar completamente cada nivel antes de avanzar al siguiente, garantiza hallar la solución más superficial en cantidad de aristas, heredando la optimalidad en número de saltos de BFS. Sin embargo, debido a que reinicia el árbol desde la raíz en cada iteración, IDS fue el algoritmo que más trabajo computacional realizó en esta instancia (**28 nodos expandidos** y **75 generados**, frente a los 9 expandidos y 25 generados de BFS).

### 3.3. Comportamiento de DFS frente a BFS y UCS
Aunque **DFS (Búsqueda en Profundidad)** no ofrece garantías de optimalidad en saltos ni en kilómetros, en esta instancia específica devolvió el mismo camino de **5 carreteras** y **610 km** que BFS (expandiendo 11 nodos y generando 29). 

En general, DFS puede devolver caminos considerablemente más largos sobre el mismo grafo porque explora una rama hasta el fondo antes de retroceder (*backtracking*), dependiendo totalmente del orden en que se expanden los vecinos. En este caso particular, la expansión en orden alfabético favoreció la trayectoria `Arad → Sibiu → Fagaras → Bucharest → Urziceni` antes de agotar ramas alternativas más profundas.

### 3.4. Transición de DLS según el límite de profundidad (`--limit`)
Las pruebas con **DLS (Búsqueda en Profundidad Limitada)** demuestran la sensibilidad del algoritmo frente al parámetro de profundidad máxima:

* **Límites insuficientes (`limit=3` y `limit=4`):** El algoritmo termina con estado `cutoff` (expandiendo 6 y 13 nodos respectivamente). Dado que la solución más corta en aristas desde Zerind hasta Urziceni tiene profundidad 5, cualquier tope estrictamente menor impide alcanzar la meta.
* **Límite suficiente (`limit=5`):** En cuanto el límite iguala la profundidad mínima de la solución (**5 carreteras**), DLS pasa de `cutoff` a `success`, encontrando la ruta de 610 km.
* **Límite holgado (`limit=6`):** Mantiene el estado `success` con la misma ruta y costo, aunque aumenta ligeramente las expansiones (de 5 a 7 nodos) al explorar ramas un nivel más profundo antes de hallar la meta.

Cabe destacar que **DLS con `limit=5`** registró el menor consumo de cómputo de toda la comparativa (**5 nodos expandidos** y **10 generados**): al combinar el orden alfabético de vecinos con un tope exacto en la profundidad de la meta, evitó tanto la exploración por capas de BFS/UCS como las re-expansiones de IDS y las desviaciones por debajo del nivel 5 de DFS. No obstante, en la práctica este rendimiento depende de conocer de antemano la profundidad exacta de la solución; si se subestima el límite se obtiene un `cutoff` sin respuesta, y si se sobrestima en grafos grandes se pierde la eficiencia al explorar ramas innecesarias.

## 4. Evidencias de ejecución

- Las pruebas se automatizaron con el script de bash [`test.sh`](<test.sh>).
- Los resultados completos se encuentran en [`results.txt`](<results.txt>).
- También se adjunta el script de python [`plot_subgraph.py`](<plot_subgraph.py>) escrito con asistencia de un LLM para la generación del subgrafo. (`pip install -r requirements.txt` antes de ejecutar este script, requiere de `matplotlib` y `networkx`)