#!/bin/bash
# The separate test copy that records jolts: the game as packed, plus rec.js. Usage: tools/recorder/make.sh <folder>
set -e
here=$(cd "$(dirname "$0")/../.." && pwd); out=${1:?where to}
mkdir -p "$out"; cp -r "$here/pack" "$here/assets" "$here/site.webmanifest" "$out/"
cp "$here/tools/recorder/rec.js" "$out/rec.js"
sed "s/const V = 'space-engine-/const V = 'space-engine-rec-/" "$here/sw.js" > "$out/sw.js"
sed 's#<title>[^<]*</title>#<title>Space Engine lag recorder</title>\n<meta name="claude:search" content="Test copy of the Space Engine game: fly a ship from the ground to space over real worlds. It also writes down every stutter while you play and keeps the list with the page.">#; s#<script type="importmap">#<script src="rec.js"></script>\n<script type="importmap">#' "$here/index.html" > "$out/index.html"
grep -c 'rec.js' "$out/index.html"
