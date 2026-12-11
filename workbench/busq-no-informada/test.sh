#!/bin/bash

PY_SCRIPTS=(
    ./02_breadth_first_search.py
    ./03_uniform_cost_search.py
    ./04_depth_first_search.py
    ./05_depth_limited_search.py
    ./06_iterative_deepening_search.py
)

FROM_CITY="Zerind"
TO_CITY="Urziceni"

for PY in ${PY_SCRIPTS[@]}; do
    python3 $PY --from-city $FROM_CITY --to $TO_CITY
done
