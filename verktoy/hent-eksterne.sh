#!/usr/bin/env bash
# Henter filer som ikke vedlikeholdes i dette repoet, men kopieres fra kildene:
#   - Digdirs SHACL-regler og ModellDCAT-ontologi        -> shacl/
#   - Digdirs spesifikasjoner som Markdown               -> docs/standarder/  (krever asciidoctor og pandoc)
#   - Smudi (CSS og fonter fra npm)                      -> nettside/tema/smudi/
#
# Versjonene er låst under. Oppdater dem bevisst, kjør skriptet og deretter `make alle`.
#
# Bruk:  bash verktoy/hent-eksterne.sh               henter alt
#        bash verktoy/hent-eksterne.sh --hvis-mangler henter bare hvis noe mangler (brukes i CI)
set -euo pipefail

SMUDI_VERSJON="2.3.0"
SKOS_COMMIT="d5f3c1b062cebf2ec42523a0c9b0f442274429eb"
MODELLDCAT_COMMIT="6915a469114ca5d2f46930b8c1bd71f530650fe2"
XKOS_COMMIT="39e247a0daed7fcbcce94f1fd7c8c22fa864d8f2"

ROT="$(cd "$(dirname "$0")/.." && pwd)"
SMUDI="$ROT/nettside/tema/smudi"
SHACL="$ROT/shacl"
STANDARDER="$ROT/docs/standarder"

PAKREVD=(
  "$SHACL/skos-ap-no-begrep.ttl" "$SHACL/xkos-ap-no.ttl" "$SHACL/modelldcat-ap-no.ttl" "$SHACL/modelldcatno-ontologi.ttl"
  "$SMUDI/smudi.css" "$SMUDI/assets/InterVariable.woff2"
)
if [[ "${1:-}" == "--hvis-mangler" ]]; then
  mangler=0
  for f in "${PAKREVD[@]}"; do [[ -f "$f" ]] || mangler=1; done
  if [[ $mangler == 0 ]]; then echo "Eksterne filer finnes allerede."; exit 0; fi
fi

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "== Smudi $SMUDI_VERSJON"
(cd "$TMP" && npm pack "@smudi/designsystem@$SMUDI_VERSJON" --silent >/dev/null && tar xzf smudi-designsystem-*.tgz)
mkdir -p "$SMUDI/assets"
cp "$TMP/package/@smudi/styles.css" "$SMUDI/smudi.css"
for f in InterVariable.woff2 JetBrainsMono-Regular.woff2 JetBrainsMono-Medium.woff2 JetBrainsMono-SemiBold.woff2 JetBrainsMono-OFL.txt; do
  cp "$TMP/package/@smudi/assets/$f" "$SMUDI/assets/$f"
done

hent() {  # repo commit
  git clone -q "https://github.com/Informasjonsforvaltning/$1.git" "$TMP/$1"
  git -C "$TMP/$1" checkout -q "$2"
  git -C "$TMP/$1" submodule update -q --init --depth 1 || true
}
echo "== Digdir"
hent skos-ap-no-begrep "$SKOS_COMMIT"
hent modelldcat-ap-no "$MODELLDCAT_COMMIT"
hent xkos-ap-no "$XKOS_COMMIT"
cp "$TMP/skos-ap-no-begrep/shacl/SKOS-AP-NO-Begrep-shape_shape_v2.ttl" "$SHACL/skos-ap-no-begrep.ttl"
cp "$TMP/xkos-ap-no/shacl/xkos-ap-no-shacl-v1.ttl" "$SHACL/xkos-ap-no.ttl"
cp "$TMP/modelldcat-ap-no/shacl/modelldcat-ap-no_v1_SHACL-shapes.ttl" "$SHACL/modelldcat-ap-no.ttl"
cp "$TMP/modelldcat-ap-no/ontology/modelldcatno.ttl" "$SHACL/modelldcatno-ontologi.ttl"

if command -v asciidoctor >/dev/null && command -v pandoc >/dev/null; then
  echo "== Spesifikasjoner som Markdown"
  for repo in skos-ap-no-begrep modelldcat-ap-no xkos-ap-no; do
    (cd "$TMP/$repo/docs" && asciidoctor -b docbook5 -a sectnums -o "$TMP/$repo.xml" main.adoc)
    pandoc -f docbook -t gfm --wrap=none --lua-filter "$ROT/verktoy/spesifikasjon.lua" "$TMP/$repo.xml" -o "$TMP/$repo.md"
    python3 "$ROT/verktoy/spesifikasjon_hode.py" "$repo" "$(git -C "$TMP/$repo" log -1 --format='%h %cs')" "$TMP/$repo.md" "$STANDARDER/$repo.md"
  done
else
  echo "Hopper over spesifikasjonene (asciidoctor og pandoc mangler)."
fi
echo "Ferdig."
