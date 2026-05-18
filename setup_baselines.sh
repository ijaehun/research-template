#!/usr/bin/env bash
# Clone external baseline repos into baselines/<name>/.
# Run once after cloning this template.
set -euo pipefail

cd "$(dirname "$0")/baselines"

# Example: clone an external baseline
# git clone https://github.com/<author>/<baseline-repo>.git <baseline_name>
# Then create <baseline_name>/trainer.py wrapper that imports from the clone.

echo "✅ Baseline setup complete"
echo "Add your clone commands above and re-run."
