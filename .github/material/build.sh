#!/usr/bin/env bash
set -euo pipefail

cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/usr -DQUICK_MATERIAL=ON -DTESTING=ON
cmake --build build --parallel 4
export QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software
cmake --build build --target check --parallel 4
qmltestrunner -input test/quick -o material-results.txt,txt || { cat material-results.txt; exit 1; }
cat material-results.txt
grep -q '0 failed, 0 skipped' material-results.txt
