#!/bin/sh
# Build the master resume (LaTeX mode) into a PDF.
#   build.sh <application folder>   builds jobpilot/resume/resume.tex into <folder>/resume.pdf,
#                                   applying <folder>/tailor.tex if present
#   build.sh                        builds the master into jobpilot/resume/output/resume.pdf
# Run from the user's working folder (the one that contains jobpilot/). Needs pdflatex on the PATH.
set -e
SRC=jobpilot/resume/resume.tex
[ -f "$SRC" ] || { echo "Missing $SRC. Run /jobpilot:start first." >&2; exit 1; }
command -v pdflatex >/dev/null 2>&1 || {
  # common TinyTeX locations
  for d in "$HOME"/Library/TinyTeX/bin/*/ "$HOME"/.TinyTeX/bin/*/; do [ -d "$d" ] && PATH="$d:$PATH"; done
  export PATH
}
command -v pdflatex >/dev/null 2>&1 || { echo "pdflatex not found. Install TinyTeX or TeX Live." >&2; exit 1; }
BUILD=$(mktemp -d)
trap 'rm -rf "$BUILD"' EXIT
OUT=jobpilot/resume/output
PREFIX=''
if [ -n "$1" ]; then
  [ -d "$1" ] || { echo "No such folder: $1" >&2; exit 1; }
  OUT=${1%/}
  [ -f "$OUT/tailor.tex" ] && PREFIX="\\def\\TailorFile{$(cd "$OUT" && pwd)/tailor.tex}"
else
  mkdir -p "$OUT"
fi
# Two passes so references settle. Pdflatex only: the ATS-friendly text layer needs pdfTeX.
for pass in 1 2; do
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$BUILD" \
    -jobname=resume "$PREFIX\\input{$SRC}" >/dev/null
done
cp "$BUILD/resume.pdf" "$OUT/resume.pdf"
pages=$(sed -n 's/^Output written on .*(\([0-9]*\) page.*/\1/p' "$BUILD/resume.log")
echo "Built $OUT/resume.pdf ($pages pages)"
grep -E 'Warning|Overfull|Underfull' "$BUILD/resume.log" || true
