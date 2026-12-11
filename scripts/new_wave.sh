#!/usr/bin/env bash
# Build the kit and print the wave status in one go.
# Usage: scripts/new_wave.sh [config] [out]
set -euo pipefail
CONFIG="${1:-agency.toml}"
OUT="${2:-out}"
agency check --config "$CONFIG"
agency build --config "$CONFIG" --out "$OUT"
agency status --config "$CONFIG"
