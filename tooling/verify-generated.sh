#!/bin/sh
set -eu
source_dir=$(pwd)
target=$(mktemp -d)/hello-protopipe
copier copy --defaults --vcs-ref=HEAD "$source_dir" "$target"
cd "$target"
cleanup() {
  podman-compose --profile ci --profile load down --volumes --remove-orphans
}
trap cleanup EXIT
podman-compose --profile ci up --build --abort-on-container-exit --exit-code-from test-bdd
podman-compose --profile load up --build --abort-on-container-exit --exit-code-from test-load
