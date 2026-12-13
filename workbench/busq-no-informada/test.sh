#!/bin/bash

# a list of the python scripts to run
PY_SCRIPTS=(
    "./02_breadth_first_search.py"
    "./03_uniform_cost_search.py"
    "./04_depth_first_search.py"
    # "./05_depth_limited_search.py" # ommited, needs 'limit' flags
    "./06_iterative_deepening_search.py"
)

# the pair of cities to solve
FROM_CITY="Zerind"
TO_CITY="Urziceni"

# run normal scripts
for PY in "${PY_SCRIPTS[@]}"; do
    echo "==== ${PY#./} ===="
    python3 "$PY" --from-city "$FROM_CITY" --to "$TO_CITY" | tail -n +2
    echo ""
done

# run DLS through a range of test limits
for LIM in {3..6}; do
    echo "==== 05_depth_limited_search.py limit: $LIM ===="
    python3 "./05_depth_limited_search.py" --from-city "$FROM_CITY" --to "$TO_CITY" --limit "$LIM" | tail -n +2
    echo ""
done
