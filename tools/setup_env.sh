#!/usr/bin/env bash
# Create or update .venv with the CAD toolchain. Safe to re-run.
set -euo pipefail
cd "$(dirname "$0")/.."

[ -x .venv/bin/python ] || uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python -c "import build123d, trimesh, scipy, shapely, PIL, bpy; print('CAD toolchain ready: Blender', bpy.app.version_string)"
