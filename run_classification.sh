#!/usr/bin/env bash
# Batch classification runs across datasets + seeds.
#
# Usage:
#   bash run_classification.sh
#   METHOD=your_method bash run_classification.sh
set -euo pipefail

METHOD="${METHOD:-your_method}"
SEEDS=(42 43 44)
SPLIT_FILE="splits/datasets_ucr_t1.txt"

echo "Method: $METHOD"
echo "Datasets: $SPLIT_FILE"
echo "Seeds: ${SEEDS[*]}"

while IFS= read -r dataset; do
  [ -z "$dataset" ] && continue
  [[ "$dataset" =~ ^# ]] && continue
  for seed in "${SEEDS[@]}"; do
    echo "▶ $METHOD / $dataset / seed=$seed"
    python run_classification.py --method "$METHOD" --dataset "$dataset" --seed "$seed"
  done
done < "$SPLIT_FILE"

echo "✅ Batch complete"
