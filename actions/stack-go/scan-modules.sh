#!/usr/bin/env bash
set -euo pipefail

case "$1" in
  govulncheck|gosec) ;;
  *) exit 2 ;;
esac
tool=$1
shift

workspace=$(go env GOWORK)
workspace_modules=
if [[ -n "$workspace" && "$workspace" != off ]]; then
  workspace_modules=$(go list -m -f '{{.Dir}}')
fi

result=0
count=0
tracked_files=$(git -c core.quotePath=false ls-files -- 'go.mod' ':(glob)**/go.mod')
while IFS= read -r manifest; do
  [[ -n "$manifest" ]] || continue
  case "/$manifest" in
    */vendor/*) continue ;;
  esac
  module=$(cd -- "$(dirname -- "$manifest")" && pwd -P)
  mode=off
  if grep -Fqx -- "$module" <<< "$workspace_modules"; then
    mode=$workspace
  fi
  count=$((count + 1))
  printf 'Scanning %s with %s\n' "$manifest" "$tool"
  (cd -- "$module" && GOWORK="$mode" "$tool" "$@" ./...) || result=$?
done <<< "$tracked_files"

if [[ "$count" -eq 0 ]]; then
  echo 'No tracked Go modules found.' >&2
  exit 1
fi
exit "$result"
