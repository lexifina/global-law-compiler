#!/bin/bash
set -euo pipefail
sha256sum -c --quiet SHA256SUMS
timeout 30 python3 -IB compare.py
sha256sum -c --quiet SHA256SUMS
