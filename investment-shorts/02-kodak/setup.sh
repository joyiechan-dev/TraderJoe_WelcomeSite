#!/bin/bash
# 裝 three.js 同字款入 lib/（唔入 git）
set -e; cd "$(dirname "$0")"; mkdir -p lib; T=$(mktemp -d); (cd "$T"; npm init -y >/dev/null; npm i three@0.180 @fontsource/noto-sans-hk >/dev/null)
cp "$T"/node_modules/three/build/three.{module,core}.js lib/
sed "s#from 'three'#from './three.module.js'#" "$T"/node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js > lib/RoundedBoxGeometry.js
cp "$T"/node_modules/@fontsource/noto-sans-hk/900.css lib/; mkdir -p lib/files; cp "$T"/node_modules/@fontsource/noto-sans-hk/files/*900-normal*.woff2 lib/files/
