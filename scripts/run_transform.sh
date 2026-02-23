#!/bin/bash
# ─────────────────────────────────────────────
#  scripts/run_transform.sh
#  Run from anywhere inside ETLPipelines/
# ─────────────────────────────────────────────

# Get the absolute path of ETLPipelines/ (parent of scripts/)
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

INPUT_PATH="$PROJECT_ROOT/output/bronze/transactions"
OUTPUT_PATH="$PROJECT_ROOT/output/silver/transactions"

echo "========================================="
echo "  TRANSFORM  |  BRONZE → SILVER (DQ + Agg)"
echo "========================================="
echo "  Project Root : $PROJECT_ROOT"
echo "  Input        : $INPUT_PATH"
echo "  Output       : $OUTPUT_PATH"
echo "-----------------------------------------"

python "$PROJECT_ROOT/transform/rev_transform.py" "$INPUT_PATH" "$OUTPUT_PATH"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Transform failed!"
    exit 1
fi

echo ""
echo "✅ Transform finished successfully."
echo "========================================="