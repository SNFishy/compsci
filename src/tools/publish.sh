#!/bin/sh
# Copy a built site (default /tmp/compsci-site) over the repo root, keeping src/, .github/, README.md and .gitignore.
set -e
SITE=${1:-/tmp/compsci-site}
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
for x in "$ROOT"/* "$ROOT"/.nojekyll; do
  case "$(basename "$x")" in src|README.md) ;; *) rm -rf "$x" ;; esac
done
cp -R "$SITE"/. "$ROOT"/
