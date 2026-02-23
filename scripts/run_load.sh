#!/bin/bash
# ─────────────────────────────────────────────
#  scripts/run_load.sh
#  Run from anywhere inside ETLPipelines/
# ─────────────────────────────────────────────

# Get the absolute path of ETLPipelines/ (parent of scripts/)
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

INPUT_PATH="$PROJECT_ROOT/output/silver/transactions"
OUTPUT_PATH="$PROJECT_ROOT/output/gold/transactions"

echo "========================================="
echo "  LOAD  |  SILVER → GOLD"
echo "========================================="
echo "  Project Root : $PROJECT_ROOT"
echo "  Input        : $INPUT_PATH"
echo "  Output       : $OUTPUT_PATH"
echo "-----------------------------------------"

python "$PROJECT_ROOT/load/rev_load.py" "$INPUT_PATH" "$OUTPUT_PATH"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Load failed!"
    exit 1
fi

echo ""
echo "Load finished successfully."
echo "========================================="