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

### Comparativa general y el reto de rutas distintas (BFS vs. UCS)

En esta instancia (`Zerind` → `Urziceni`), **BFS y UCS no devolvieron el mismo camino**, lo cual deja muy clara la diferencia entre optimizar cantidad de saltos y optimizar distancia real.

* **BFS** encontró la ruta `Zerind → Arad → Sibiu → Fagaras → Bucharest → Urziceni` con **5 carreteras** y un costo de **610 km**. Como expande por niveles, se detuvo en cuanto encontró la primera conexión hacia Urziceni pasando por Fagaras.
* **UCS** tomó una desviación en Sibiu y devolvió `Zerind → Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest → Urziceni`. Aunque requiere **6 carreteras** (un tramo más que BFS), su costo total baja a **578 km**. Esto pasa porque el tramo `Sibiu → Fagaras → Bucharest` suma 310 km, mientras que dar la vuelta por `Rimnicu Vilcea → Pitesti → Bucharest` suma apenas 278 km. Al priorizar el menor costo acumulado $g(n)$, UCS sacrificó profundidad para garantizar la ruta más corta en kilómetros.

### Coincidencia entre IDS y BFS (y el costo de re-explorar)

Como era de esperarse, **IDS terminó encontrando exactamente la misma ruta y profundidad que BFS** (5 carreteras y 610 km), deteniéndose en `last_limit=5`. Al ir aumentando el límite de profundidad de uno en uno, se asegura de encontrar la solución más superficial igual que BFS.

Sin embargo, el costo computacional es muy distinto: mientras BFS expandió apenas **9 nodos** (25 generados), IDS tuvo que expandir **28 nodos** (75 generados) y mantuvo una frontera máxima de 9. Aunque ahorra memoria frente a BFS en grafos más grandes, en este mapa pequeño se nota bastante el trabajo extra de volver a generar y expandir los niveles superiores en cada iteración.

### Comportamiento de DFS

En esta corrida en particular, **DFS** tuvo algo de suerte y encontró la misma ruta óptima en saltos que BFS (5 carreteras, 610 km), expandiendo **11 nodos**. 

Aun así, DFS no tiene ninguna garantía de optimalidad. Si el orden alfabético de los vecinos o la topología del grafo lo hubieran llevado primero por una rama más larga (por ejemplo, bajando hacia Timisoara, Lugoj, Mehadia y Craiova antes de subir a Pitesti), habría terminado devolviendo un camino mucho más largo y costoso sin darse cuenta de que había un atajo más arriba.

### DLS: el efecto del límite y su ventaja engañosa

Al probar DLS con distintos límites se ve exactamente el punto de quiebre respecto a la profundidad mínima (5):

* **Límites bajos (`limit=3` y `limit=4`):** Ambos terminaron en estado `cutoff`. Con límite 3 apenas expandió 6 nodos y con límite 4 expandió 13 (generando 35), pero en ninguno de los dos casos alcanzó la meta porque la ruta más corta posible requiere al menos 5 transiciones.
* **Límite suficiente (`limit=5` y `limit=6`):** En cuanto el límite igualó la profundidad de la solución (`limit=5`), DLS pasó a `success` y encontró la ruta de 5 carreteras (610 km). Al subir a `limit=6` siguió encontrando el mismo camino, pero expandió un par de nodos extra (7 en lugar de 5) antes de dar con la meta.

Sorprendentemente, **DLS con `limit=5` fue el que menos recursos computacionales consumió de toda la prueba**, expandiendo únicamente **5 nodos** y generando **10** (incluso menos que los 9 expandidos de BFS). Esto se debe a que el orden alfabético de los vecinos (`Arad`, luego `Sibiu`, luego `Fagaras`, etc.) lo guió casi en línea recta hacia la meta sin dejarlo profundizar más allá del nivel 5. Claro que en la práctica esto es poco realista: para aprovechar esa eficiencia habría que "adivinar" de antemano cuál es la profundidad exacta de la solución, algo que normalmente no se conoce antes de buscar.

## 4. Evidencias de ejecución

- Las pruebas se automatizaron con el script de bash [`test.sh`](<test.sh>).
- Los resultados completos se encuentran en [`results.txt`](<results.txt>).
- También se adjunta el script de python [`plot_subgraph.py`](<plot_subgraph.py>) escrito con asistencia de un LLM para la generación del subgrafo. (`pip install -r requirements.txt` antes de ejecutar este script, requiere de `matplotlib` y `networkx`)