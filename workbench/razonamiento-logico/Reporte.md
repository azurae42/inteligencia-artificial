# Tarea 9: Razonamiento lógico. Encadenamiento en la biblioteca

## 1. Configuración experimental

- **Motor de inferencia:** [`chaining.py`](chaining.py) (implementación en Python puro + `PyYAML`, sin modificar `Razonamiento lógico/project`; el diseño detallado del algoritmo se documenta en [`summary.md`](summary.md)).
- **Base de conocimiento:** [`library.yaml`](library.yaml)
  - **Hechos iniciales:**
    - `Estudiante(Ana)`, `Estudiante(Luis)`
    - `Profesor(Marta)`
    - `TieneCredencial(Ana)`, `TieneCredencial(Marta)`
    - `HorarioNocturno(Hoy)`
  - **Reglas (en orden estricto de evaluación):**
    1. `R_miembro_est`: `Estudiante(x) ∧ TieneCredencial(x) ⇒ Miembro(x)`
    2. `R_miembro_prof`: `Profesor(x) ⇒ Miembro(x)`
    3. `R_acceso`: `Miembro(x) ∧ HorarioNocturno(Hoy) ⇒ AccesoNoche(x)`
    4. `R_beca`: `Estudiante(x) ∧ TieneCredencial(x) ⇒ Becario(x)`
  - **Consultas evaluadas:** `AccesoNoche(Ana)`, `AccesoNoche(Luis)` y `AccesoNoche(Marta)`, ejecutadas tanto con encadenamiento hacia adelante como hacia atrás.

## 2. Resumen de resultados y trazas

| Consulta | Encadenamiento hacia adelante | Encadenamiento hacia atrás |
| :--- | :---: | :---: |
| **`AccesoNoche(Ana)`** | **Sí** (`yes`) | **Sí** (`yes`) |
| **`AccesoNoche(Luis)`** | **No** (`no`) | **No** (`no`) |
| **`AccesoNoche(Marta)`** | **Sí** (`yes`) | **Sí** (`yes`) |

### Átomos derivados en encadenamiento hacia adelante

Como el encadenamiento hacia adelante satura toda la base de conocimiento hasta alcanzar un punto fijo sin detenerse al encontrar la consulta, produce exactamente la misma secuencia de hechos nuevos en las tres ejecuciones:

1. **Ronda 1:**
   - `R_miembro_est` `{x=Ana}` $\Rightarrow$ `Miembro(Ana)`
   - `R_miembro_prof` `{x=Marta}` $\Rightarrow$ `Miembro(Marta)`
   - `R_beca` `{x=Ana}` $\Rightarrow$ `Becario(Ana)`
2. **Ronda 2:**
   - `R_acceso` `{x=Ana}` $\Rightarrow$ `AccesoNoche(Ana)`
   - `R_acceso` `{x=Marta}` $\Rightarrow$ `AccesoNoche(Marta)`
3. **Ronda 3:** sin átomos nuevos (punto fijo alcanzado).

Orden completo de átomos derivados: `Miembro(Ana), Miembro(Marta), Becario(Ana), AccesoNoche(Ana), AccesoNoche(Marta)`. Para `Luis` no se genera ningún hecho nuevo.

### Trazas del encadenamiento hacia atrás

- **`AccesoNoche(Ana)` (Probada):**

```
? AccesoNoche(Ana)
  → R_acceso: AccesoNoche(Ana) ← Miembro(Ana) ∧ HorarioNocturno(Hoy)
    ? Miembro(Ana)
      → R_miembro_est: Miembro(Ana) ← Estudiante(Ana) ∧ TieneCredencial(Ana)
        ? Estudiante(Ana)
          ✓ fact Estudiante(Ana)
        ? TieneCredencial(Ana)
          ✓ fact TieneCredencial(Ana)
    ? HorarioNocturno(Hoy)
      ✓ fact HorarioNocturno(Hoy)
✓ PROVED
```

- **`AccesoNoche(Luis)` (No probada):**

```
? AccesoNoche(Luis)
  → R_acceso: AccesoNoche(Luis) ← Miembro(Luis) ∧ HorarioNocturno(Hoy)
    ? Miembro(Luis)
      → R_miembro_est: Miembro(Luis) ← Estudiante(Luis) ∧ TieneCredencial(Luis)
        ? Estudiante(Luis)
          ✓ fact Estudiante(Luis)
        ? TieneCredencial(Luis)
          ✗ TieneCredencial(Luis) fails
      → R_miembro_prof: Miembro(Luis) ← Profesor(Luis)
        ? Profesor(Luis)
          ✗ Profesor(Luis) fails
      ✗ Miembro(Luis) fails
  ✗ AccesoNoche(Luis) fails
✗ NOT PROVED
```

- **`AccesoNoche(Marta)` (Probada):**

```
? AccesoNoche(Marta)
  → R_acceso: AccesoNoche(Marta) ← Miembro(Marta) ∧ HorarioNocturno(Hoy)
    ? Miembro(Marta)
      → R_miembro_est: Miembro(Marta) ← Estudiante(Marta) ∧ TieneCredencial(Marta)
        ? Estudiante(Marta)
          ✗ Estudiante(Marta) fails
      → R_miembro_prof: Miembro(Marta) ← Profesor(Marta)
        ? Profesor(Marta)
          ✓ fact Profesor(Marta)
    ? HorarioNocturno(Hoy)
      ✓ fact HorarioNocturno(Hoy)
✓ PROVED
```

## 3. Observaciones

### ¿Por qué `Becario(Ana)` aparece en el encadenamiento hacia adelante de `AccesoNoche(Ana)` y no en el de hacia atrás?

La diferencia responde al enfoque de búsqueda de cada algoritmo:

- **Encadenamiento hacia adelante (dirigido por los datos):** Parte de los hechos conocidos y dispara **todas** las reglas cuyas premisas se cumplan en cada ronda hasta llegar a un punto fijo, sin detenerse aunque la consulta ya sea demostrable. Como `Ana` cumple simultáneamente con `Estudiante(Ana)` y `TieneCredencial(Ana)`, en la primera ronda se disparan tanto `R_miembro_est` (`Miembro(Ana)`) como `R_beca` (`Becario(Ana)`), sin importar si este último átomo aporta algo a la consulta `AccesoNoche(Ana)`.
- **Encadenamiento hacia atrás (dirigido por la meta):** Parte exclusivamente desde la consulta `AccesoNoche(Ana)` y solo abre reglas cuya conclusión (cabeza) unifique con la meta o con alguna de sus submetas (`R_acceso` $\rightarrow$ `Miembro(Ana)` y `HorarioNocturno(Hoy)` $\rightarrow$ `R_miembro_est`). Dado que ninguna submeta requiere el predicado `Becario`, la regla `R_beca` ni siquiera se abre.

### ¿Por qué hacia atrás prueba `R_miembro_est` al buscar `Miembro(Marta)`, si Marta es profesora?

Cuando el algoritmo necesita demostrar `Miembro(Marta)`, busca las reglas cuya cabeza unifique con ese átomo y las evalúa estrictamente en el **orden en que fueron declaradas** en `library.yaml`.

Como `R_miembro_est` (`Estudiante(x) ∧ TieneCredencial(x) ⇒ Miembro(x)`) aparece antes que `R_miembro_prof`, su cabeza unifica con `Miembro(Marta)` bajo `{x=Marta}` y se intenta primero. El motor no sabe de antemano si Marta es estudiante o profesora hasta intentar demostrar las premisas de la regla; recién cuando falla la primera submeta (`Estudiante(Marta)`), descarta esa rama, retrocede (*backtracking*) y prueba `R_miembro_prof`, logrando completar la prueba mediante `Profesor(Marta)`.

### Comprobación añadiendo `TieneCredencial(Luis)` (`--what-if`)

Al ejecutar la prueba agregando temporalmente el hecho `TieneCredencial(Luis)` (`py chaining.py --what-if "TieneCredencial(Luis)" > whatif.txt`), la consulta `AccesoNoche(Luis)` pasa de **No** a **Sí** en ambos métodos:

| Consulta (`+ TieneCredencial(Luis)`) | Encadenamiento hacia adelante | Encadenamiento hacia atrás |
| :--- | :---: | :---: |
| **`AccesoNoche(Luis)`** | **Sí** (`yes`) | **Sí** (`yes`) |

- **Átomos nuevos derivados (hacia adelante):** Respecto a la corrida base, aparecen tres átomos nuevos en la base de conocimiento:
  1. `Miembro(Luis)` (Ronda 1, al dispararse `R_miembro_est` con `{x=Luis}`).
  2. `Becario(Luis)` (Ronda 1, al dispararse `R_beca` con `{x=Luis}`).
  3. `AccesoNoche(Luis)` (Ronda 2, al dispararse `R_acceso` con `{x=Luis}` combinando `Miembro(Luis)` y `HorarioNocturno(Hoy)`).
- **Comportamiento hacia atrás:** Al abrir `R_acceso` y evaluar `Miembro(Luis)` mediante `R_miembro_est`, ahora logra verificar tanto `Estudiante(Luis)` como el nuevo hecho `TieneCredencial(Luis)`, resolviendo la consulta en el primer intento sin necesidad de retroceder hacia `R_miembro_prof`.

## 4. Evidencias y adjuntos

- Código fuente del motor de inferencia: [`chaining.py`](chaining.py).
- Base de conocimiento de la biblioteca: [`library.yaml`](library.yaml).
- Salida estándar de ejecución y trazas completas: [`results.txt`](results.txt).
- Salida del experimento añadiendo `TieneCredencial(Luis)`: [`whatif.txt`](whatif.txt).
