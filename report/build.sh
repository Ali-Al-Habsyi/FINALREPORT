#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

appendix="$(mktemp --suffix=.md)"
trap 'rm -f "$appendix"' EXIT
python report/tables.py > "$appendix"
pandoc report/report.md "$appendix" \
    --from=markdown+tex_math_single_backslash+raw_tex \
    --pdf-engine=xelatex \
    --include-in-header=report/header.tex \
    --include-before-body=report/cover.tex \
    --toc --toc-depth=1 --number-sections \
    -V documentclass=article -V fontsize=10pt -V papersize=a4 \
    -V geometry:margin=20mm -V geometry:headsep=5mm \
    -V mainfont='DejaVu Serif' -V sansfont='DejaVu Sans' \
    -V monofont='DejaVu Sans Mono' -V mathfont='Latin Modern Math' \
    -V colorlinks=true -o FINALREPORT.pdf
