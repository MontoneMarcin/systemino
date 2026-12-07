#!/bin/sh
# Build and verify one brand:  ./build.sh brands/<slug> [--shots]
exec python3 "$(dirname "$0")/.claude/skills/ecommerce-design-system/scripts/run.py" "$@"
