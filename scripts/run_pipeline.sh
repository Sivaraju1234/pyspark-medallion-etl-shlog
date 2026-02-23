#!/bin/sh
# ─────────────────────────────────────────────
#  scripts/run_pipeline.sh
#  Full ETL Orchestrator — Extract → Transform → Load
#  Run from: ETLPipelines/scripts/
#  Usage: sh run_pipeline.sh
# ─────────────────────────────────────────────

SCRIPTS_DIR="$(cd "$(dirname "$0")" && pwd)"

echo ""
echo "============================================="
echo "   REVENUE ETL PIPELINE  |  Full Run"
echo "============================================="
echo ""

# ── STEP 1: EXTRACT ──────────────────────────
echo ">>> [1/3] Running Extract..."
sh "$SCRIPTS_DIR/run_extract.sh"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ EXTRACT failed. Aborting pipeline."
    exit 1
fi

echo ""

# ── STEP 2: TRANSFORM ────────────────────────
echo ">>> [2/3] Running Transform..."
sh "$SCRIPTS_DIR/run_transform.sh"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ TRANSFORM failed. Aborting pipeline."
    exit 1
fi

echo ""

# ── STEP 3: LOAD ─────────────────────────────
echo ">>> [3/3] Running Load..."
sh "$SCRIPTS_DIR/run_load.sh"

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ LOAD failed. Aborting pipeline."
    exit 1
fi

echo ""
echo "============================================="
echo "FULL PIPELINE COMPLETED SUCCESSFULLY!"
echo "   Bronze → Silver → Gold"
echo "============================================="