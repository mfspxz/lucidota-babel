#!/bin/bash
# BABEL engine build + test + batch, run under systemd (ancestry rule:
# fresh binaries cannot exec from agent ancestry on this box).
export HOME=/home/hatch
export PATH="$HOME/.cargo/bin:$PATH"
cd ~/workspace/babel || exit 1
set -x
cargo test --release 2>&1 | tail -30
cargo run --release -- run --manifest manifest.txt --batch "${1:-batch-002}"
