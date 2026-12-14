# Tarea 8: Q-Learning. Q-learning tabular en Cliff Walking

## 1. Configuración experimental

- **Script:** [`cliff_qlearning.py`](cliff_qlearning.py) (implementación propia en Python puro + `matplotlib` para la gráfica de entrenamiento.
- **Entorno:** Cuadrícula **4 × 12** (*Cliff Walking* de Sutton & Barto):
  - **Inicio (`S`):** `(3, 0)`
  - **Meta (`G`):** `(3, 11)` (estado terminal, recompensa `-1`)
  - **Acantilado (`▓`):** `(3, 1)` hasta `(3, 10)` (recompensa `-100`, devuelve al agente a `S` sin terminar el episodio)
  - **Paso normal / choque contra pared:** recompensa `-1`.
- **Hiperparámetros y reproducibilidad:**
  - $\alpha = 0.5$, $\gamma = 1.0$, $\varepsilon = 0.1$
  - 500 episodios, tope de 200 pasos por episodio, $Q_0 = 0$
  - **Semilla predeterminada:** `seed = 42`
  - **Orden fijo de desempate:** `N > E > S > W`.

## 2. Política aprendida y evaluación greedy ($\varepsilon = 0$)

Al desactivar la exploración ($\varepsilon = 0$) una vez entrenada la tabla $Q$, el agente sigue exactamente el camino óptimo pegado al borde del acantilado:

```
    0  1  2  3  4  5  6  7  8  9  10 11
0   ↓  ↑  ←  →  →  ↑  →  ↓  ↓  ↓  →  ↓
1   →  →  ↓  ↓  →  ↓  →  →  →  ↓  ↓  ↓
2   →  →  →  →  →  →  →  →  →  →  →  ↓
3   S  ▓  ▓  ▓  ▓  ▓  ▓  ▓  ▓  ▓  ▓  G
```

| Métrica de evaluación ($\varepsilon = 0$) | Resultado |
| :--- | :--- |
| **Secuencia de acciones** | `N E E E E E E E E E E E S` |
| **Pasos totales** | **13** |
| **Retorno acumulado** | **-13** *(óptimo)* |

## 3. Recompensa por episodio durante el entrenamiento

![Curva de recompensa por episodio en Cliff Walking](<rewards.png>)

| Métrica de entrenamiento ($\varepsilon = 0.1$ activo) | Valor |
| :--- | :---: |
| **Promedio primeros 10 episodios** | `-300.5` |
| **Promedio últimos 100 episodios** | `-46.1` |
| **Media móvil final (ventana de 10)** | `-59.0` |
| **Mejor / peor episodio** | `-13` / `-992` |

## 4. Observaciones

### ¿Por qué el camino de 13 pasos, pegado al acantilado, es óptimo?

En este entorno cada transición ordinaria cuesta `-1` y no hay descuento ($\gamma = 1.0$). Como el inicio `S = (3, 0)` y la meta `G = (3, 11)` están separados por 11 columnas y el acantilado bloquea directamente la fila 3 entre ambos, cualquier trayectoria válida tiene que subir al menos a la fila 2, recorrer las 11 columnas hacia el este (`(2, 0)` $\rightarrow$ `(2, 11)`) y bajar una fila hacia `G` (`(2, 11)` $\rightarrow$ `(3, 11)`).

Eso toma **13 pasos** (`1` norte + `11` este + `1` sur), con un retorno total de **-13**. Cualquier ruta más alta (por ejemplo, rodear por la fila 1 o la fila 0 para alejarse del borde) añade pasos innecesarios de ida y vuelta vertical, reduciendo el retorno a `-15` o `-17`. Si el agente actúa de forma puramente determinista ($\varepsilon = 0$), caminar justo por encima del acantilado no conlleva ningún riesgo de caer, por lo que es la política de mayor retorno posible.

### ¿Por qué la curva de entrenamiento queda por debajo de `-13` aunque la política greedy ya sea óptima?

Aunque la tabla $Q$ ya codifica la ruta óptima de `-13` (y de hecho varios episodios individuales en `rewards.png` alcanzan exactamente ese techo de `-13`), durante el entrenamiento sigue activa la política de exploración $\varepsilon$-greedy con $\varepsilon = 0.1$.

Como la política greedy camina literalmente por la fila 2 —a un solo paso al sur del acantilado— en cada uno de los 11 pasos horizontales existe una probabilidad de $\varepsilon / 4 = 0.025$ de elegir por azar la acción `S` (sur) y caer al acantilado. Cada caída suma `-100` y reinicia al agente en `S` dentro del mismo episodio, provocando esos picos bruscos hacia abajo que mantienen el promedio de los últimos 100 episodios en `-46.1` y la media móvil oscilando alrededor de `-40` a `-60` en lugar de estabilizarse en `-13`.

### En el paso que cae al acantilado, ¿cuál es $s'$ en el backup de Q-learning y por qué no se trata como estado terminal?

Cuando el agente da un paso hacia una casilla del acantilado, la función de transición devuelve **`s' = START` (`(3, 0)`), recompensa `r = -100` y `done = False`**. Por lo tanto, el backup de Q-learning actualiza el par $(s, a)$ usando el valor máximo del estado inicial:

$$Q(s, a) \leftarrow Q(s, a) + \alpha \Big[ -100 + \gamma \max_{a'} Q(\text{START}, a') - Q(s, a) \Big]$$

El acantilado **no** se trata como estado terminal (`done = True`) porque, según la formulación de Sutton & Barto, caer no finaliza el episodio: simplemente penaliza al agente y lo regresa al punto de partida para que siga intentando llegar a `G`. Si se tratara como terminal (`future = 0`), el valor estimado de caer sería únicamente `-100`, ignorando el costo adicional de tener que volver a recorrer todo el camino desde `START` hasta la meta (que vale aproximadamente `-13` adicionales, haciendo que el costo real de caer sea cercano a `-113`).

## 5. Evidencias y adjuntos

- Código fuente con la implementación completa y semilla fija (`seed=42`): [`cliff_qlearning.py`](cliff_qlearning.py).
- Salida completa de ejecución en texto plano (cuadrícula de política greedy, evaluación y métricas de entrenamiento): [`results.txt`](results.txt).
- Gráfica de recompensa por episodio y media móvil de 10 episodios: [`rewards.png`](rewards.png).
