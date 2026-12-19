#!/usr/bin/env bash
# Save the stats cards from githubreadme.egeland.io into assets/stats/.
# GitHub's image proxy times out on the live server, so the README points at these files instead.
# A card that fails to download keeps its previous version.
set -u
BASE="https://githubreadme.egeland.io"
STATS="username=sinamics&show_icons=true&include_all_commits=true&count_private=true&hide_border=true&border_radius=14&disable_animations=true"
LANGS="username=sinamics&layout=compact&langs_count=8&hide_border=true&border_radius=14&disable_animations=true"
DARK="bg_color=161b22&title_color=22d3ee&icon_color=a78bfa&text_color=c9d1d9"
LIGHT="bg_color=f6f8fa&title_color=0891b2&icon_color=7c3aed&text_color=1f2328"
OUT="$(dirname "$0")/../assets/stats"
mkdir -p "$OUT"

fetch() {
  local url="$1" file="$OUT/$2" tmp
  tmp="$(mktemp)"
  if curl -fsS --max-time 60 --retry 3 --retry-delay 5 "$url" -o "$tmp" && grep -q '<svg' "$tmp"; then
    mv "$tmp" "$file" && echo "saved $2"
  else
    rm -f "$tmp"; echo "::warning::could not fetch $2, keeping the old one"
  fi
}

fetch "$BASE/?$STATS&$DARK" stats-dark.svg
fetch "$BASE/?$STATS&$LIGHT" stats-light.svg
fetch "$BASE/top-langs/?$LANGS&$DARK" langs-dark.svg
fetch "$BASE/top-langs/?$LANGS&$LIGHT" langs-light.svg
