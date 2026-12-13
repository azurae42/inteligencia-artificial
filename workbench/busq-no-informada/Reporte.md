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

### 3.1 BFS vs. UCS: ¿Por qué devuelven caminos distintos?
* **BFS** minimiza el número de saltos (aristas/carreteras), encontrando la ruta de **5 carreteras** vía Fagaras (610 km) porque es la menos profunda.
* **UCS** ordena la frontera por costo acumulado $g(n)$ en kilómetros. Aunque la ruta por Rimnicu Vilcea y Pitesti toma **6 carreteras** (un salto más), su costo total es menor (**578 km** vs. 610 km), garantizando la optimalidad en distancia.

### 3.2 Coincidencia entre IDS y BFS
* Explicar por qué **IDS** (`last_limit=5`) encuentra exactamente la misma profundidad (**5 carreteras**) y ruta que **BFS** (610 km): al incrementar el límite de profundidad de 1 en 1, IDS garantiza encontrar la solución más superficial, igualando la optimalidad en saltos de BFS.
* Contrastar el costo computacional: IDS expande muchos más nodos (**28** vs. **9** de BFS) debido a la re-expansión de los niveles superiores en cada iteración.

### 3.3 Comportamiento de DLS según el límite de profundidad
* **Límite insuficiente (`limit < 5`):** Produce estado `cutoff` porque la ruta más corta en aristas desde Zerind hasta Urziceni requiere al menos 5 transiciones.
* **Límite suficiente (`limit >= 5`):** Encuentra la solución de 5 carreteras (610 km), comportándose como una búsqueda en profundidad acotada que logra alcanzar la meta una vez que el umbral iguala o supera la profundidad mínima.

## 4. Evidencias de ejecución

- Las pruebas se automatizaron con el script de bash [`test.sh`](<test.sh>).
- Los resultados completos se encuentran en [`results.txt`](<results.txt>).
- También se adjunta el script de python [`plot_subgraph.py`](<plot_subgraph.py>) escrito con asistencia de un LLM para la generación del subgrafo. (`pip install -r requirements.txt` antes de ejecutar este script, requiere de `matplotlib` y `networkx`)