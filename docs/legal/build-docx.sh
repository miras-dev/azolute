#!/usr/bin/env bash
# Makes a Word copy (.docx) of every German legal draft in this folder, for the lawyer.
# Run from anywhere: bash docs/legal/build-docx.sh   (needs pandoc)
set -euo pipefail
cd "$(dirname "$0")"
for f in avv-booking-desk-de dienstleistungsvertrag-buchungsdesk-de gruendungskunden-zusatz-de sepa-lastschriftmandat-de; do
  sed 's/^\\newpage$/```{=openxml}\n<w:p><w:r><w:br w:type="page"\/><\/w:r><\/w:p>\n```/' "$f.md" | pandoc -f markdown -o "$f.docx"
  echo "wrote $f.docx"
done
