# Tarea 5: Búsqueda informada. Comparar Greedy y A* en el mapa de Rumania

## Nueva pareja de ciudades

```
Partida: Lugoj
Destino: Hirsova
Heurística: Distancia Euclidiana hacia Hirsova (coordenadas del mapa)
```

![Subgrafo relevante Lugoj a Hirsova](image.png)

## Tabla comparativa de resultados

| Algoritmo | Heurística | Camino (Path) | Profundidad (hops) | Costo (km) | Expandidos | Generados | Frontera máx. |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Greedy Best-First** | Euclidiana (`Hirsova`) | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni → Hirsova | 7 | 687 | 7 | 20 | 6 |
| **A\*** | Euclidiana (`Hirsova`) | Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni → Hirsova | 7 | 687 | 8 | 22 | 6 |

### Traza de costos $g(n)$, $h(n)$ y $f(n)$ en la ruta de A*

| Ciudad | $g(n)$ (km acumulados) | $h(n)$ (heurística Euclidiana) | $f(n) = g(n) + h(n)$ |
| :--- | :---: | :---: | :---: |
| **Lugoj** *(inicio)* | 0 | 370 | **370** |
| **Mehadia** | 70 | 366 | **436** |
| **Drobeta** | 145 | 373 | **518** |
| **Craiova** | 265 | 288 | **553** |
| **Pitesti** | 403 | 215 | **618** |
| **Bucharest** | 504 | 136 | **640** |
| **Urziceni** | 589 | 78 | **667** |
| **Hirsova** *(meta)* | 687 | 0 | **687** |

## Observaciones

### Coincidencia entre Greedy y A* en esta instancia

Para el trayecto `Lugoj → Hirsova`, **ambos algoritmos devolvieron exactamente la misma ruta óptima de 687 km y 7 carreteras**: `Lugoj → Mehadia → Drobeta → Craiova → Pitesti → Bucharest → Urziceni → Hirsova`. Al tratarse de un destino distinto a Bucharest, el programa utilizó automáticamente la **distancia Euclidiana** calculada a partir de las coordenadas del mapa como función heurística $h(n)$.

Al revisar la topología del mapa, la otra alternativa principal desde Lugoj era subir hacia el norte por `Timisoara → Arad → Sibiu` y cruzar hacia Bucharest por Fagaras (763 km) o por Rimnicu Vilcea y Pitesti (731 km). En ambos casos son rutas más largas en kilómetros que rodear por el sur vía Craiova (687 km), por lo que A* —al usar una heurística admisible y consistente— confirmó el camino óptimo de menor distancia.

### Puntos de decisión: cómo evalúan $h(n)$ frente a $f(n) = g(n) + h(n)$

Aunque ambos llegaron a la misma solución, la forma en que tomaron decisiones en las bifurcaciones explica por qué **A* expandió 8 nodos frente a los 7 de Greedy**:

1. **Primera bifurcación en Lugoj (`Timisoara` vs. `Mehadia`):**
   * **Greedy** mira únicamente $h(n)$ y elige **Mehadia** ($h = 366$) sobre **Timisoara** ($h = 444$) porque geográficamente queda más cerca de Hirsova.
   * **A\*** evalúa $f(n) = g(n) + h(n)$: **Mehadia** tiene $f = 70 + 366 = 436$, mientras que **Timisoara** queda en frontera con $f = 111 + 444 = 555$. Ambos eligen Mehadia primero.
2. **La diferencia de 1 nodo expandido (el efecto de $g(n)$):**
   * Mientras Greedy avanza directo hacia la meta sin mirar atrás (7 nodos expandidos, exactamente uno por cada paso antes de Hirsova), **A\*** mantiene abierta la frontera con sus costos acumulados.
   * Cuando la rama del sur alcanza **Craiova** ($f = 265 + 288 = 553$) y genera a **Pitesti** ($f = 403 + 215 = 618$), el nodo de **Timisoara** que seguía esperando en la frontera tenía un valor menor ($f = 555 < 618$). Por eso A* expande Timisoara antes de comprometerse con Pitesti, generando a Arad ($f = 229 + 465 = 694$) y descartando esa rama norte al comprobar que ya supera el costo estimado del sur.
3. **Bifurcación en Craiova (`Pitesti` vs. `Rimnicu Vilcea`):**
   * Desde Craiova ($g = 265$), **Pitesti** tiene tramo de 138 km y $h = 215$ ($f = 618$), mientras que **Rimnicu Vilcea** tiene tramo de 146 km y $h = 307$ ($f = 718$). Tanto por pura cercanía $h(n)$ como por costo total $f(n)$, Pitesti resulta claramente mejor que desviarse hacia el norte.

### ¿Por qué Greedy puede devolver un camino más caro aunque $h(n)$ sea admisible?

La admisibilidad garantiza que $h(n)$ nunca sobreestima la distancia real restante hacia la meta, pero **Greedy Best-First ignora por completo el costo acumulado $g(n)$** que ya se pagó para llegar al nodo actual. 

Si desde una bifurcación existe una carretera muy larga y costosa que deja al agente en una ciudad ligeramente más cerca en línea recta del destino (menor $h(n)$), Greedy se irá por ahí sin importar cuánto sumó ese tramo al recorrido total. A* evita esa trampa precisamente porque penaliza los tramos caros sumando $g(n) + h(n)$.

### Monotonía de $f(n)$ y consistencia de la heurística

Al observar la columna $f(n)$ en la traza de A*, se cumple que **$f(n)$ nunca disminuye a lo largo de toda la ruta**: pasa de `370 → 436 → 518 → 553 → 618 → 640 → 667 → 687`.

Un detalle interesante ocurre entre **Mehadia** y **Drobeta**: el valor de la heurística $h(n)$ sí sube ligeramente (de $366$ a $373$), ya que la carretera hacia Drobeta se aleja un poco en línea recta antes de girar hacia el este rumbo a Craiova. Sin embargo, como el costo real de esa carretera es $c(\text{Mehadia}, \text{Drobeta}) = 75\text{ km}$, se cumple la desigualdad del triángulo:

$$h(\text{Mehadia}) \le c(\text{Mehadia}, \text{Drobeta}) + h(\text{Drobeta}) \implies 366 \le 75 + 373 = 448$$

Gracias a que la distancia Euclidiana satisface esta condición de **consistencia** en cada arista, el incremento en $g(n)$ siempre compensa cualquier aumento puntual en $h(n)$, asegurando que $f(n)$ sea monótona no decreciente y que A* encuentre la ruta óptima en búsqueda sobre grafos.

## Evidencias

- Las pruebas se automatizaron con el script de bash [`test.sh`](<test.sh>).
- Los resultados completos se encuentran en [`results.txt`](<results.txt>).
- También se adjunta el script de python [`plot_subgraph.py`](<plot_subgraph.py>) escrito con asistencia de un LLM para la generación del subgrafo. (`pip install -r requirements.txt` antes de ejecutar este script, requiere de `matplotlib` y `networkx`)