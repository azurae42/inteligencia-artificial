#!/bin/bash

# picked city pair
FROM_CITY="Lugoj"
TO_CITY="Hirsova"

# show heuristics for the selected pair
echo "==== 02_heuristics.py (to: $TO_CITY) ===="
python3 "./02_heuristics.py" --from-city "$FROM_CITY" --to "$TO_CITY"
echo ""

# run both scripts
for PY in "./03_greedy_best_first_search.py" "./04_a_star_search.py"; do
    echo "==== ${PY#./} ===="
    python3 "$PY" --from-city "$FROM_CITY" --to "$TO_CITY" | tail -n +2
    echo ""
done