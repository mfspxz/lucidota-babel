#!/bin/bash
# BABEL engine build + test + batch, run under systemd (ancestry rule:
# fresh binaries cannot exec from agent ancestry on this box).
# FAIL-CLOSED (fix 2026-12-01, external review High finding): cargo test
# runs unpiped under pipefail; a test failure stops the launcher BEFORE
# the batch. Previously `cargo test | tail` returned tail's status and
# the batch proceeded on failing tests.
export HOME=/home/hatch
export PATH="$HOME/.cargo/bin:$PATH"
cd ~/workspace/babel || exit 1
set -x
set -o pipefail
cargo test --release 2>&1 | tail -30 || { echo "RUN ABORTED: cargo test failed"; exit 1; }
cargo run --release -- run --manifest manifest.txt --batch "${1:-batch-002}"
