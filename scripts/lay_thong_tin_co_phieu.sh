#!/usr/bin/env bash
# Lấy gói thông tin/dữ liệu/giọng văn một mã từ vn-equity-report-intelligence.
# Ví dụ: scripts/lay_thong_tin_co_phieu.sh BCM --pipeline
set -euo pipefail
cd "$(dirname "$0")/.."
exec python3 scripts/lay_thong_tin_co_phieu.py "$@"
