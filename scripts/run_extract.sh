#!/bin/bash
# ─────────────────────────────────────────────
#  scripts/run_extract.sh
#  Run from anywhere inside ETLPipelines/
# ─────────────────────────────────────────────

# Get the absolute path of ETLPipelines/ (parent of scripts/)
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"

INPUT_PATH="$PROJECT_ROOT/raw/sales_csv/transactions.csv"
OUTPUT_PATH="$PROJECT_ROOT/output/bronze/transactions"

echo "========================================="
echo "  EXTRACT  |  CSV → BRONZE (Parquet)"
echo "========================================="
echo "  Project Root : $PROJECT_ROOT"
echo "  Input        : $INPUT_PATH"
echo "  Output       : $OUTPUT_PATH"
echo "-----------------------------------------"

python "$PROJECT_ROOT/extract/rev_extract.py" "$INPUT_PATH" "$OUTPUT_PATH"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Extract failed!"
    exit 1
fi

echo ""
echo "Extract finished successfully."
echo "========================================="