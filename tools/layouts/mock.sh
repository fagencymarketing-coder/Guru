#!/bin/bash
# mock.sh <имя_png_обложки_без_пути> — собирает мокап ВК и рендерит
set -e
cd "$(dirname "$0")"
sed "s#COVER#out/$1#g" mockup_vk.html > _mock_tmp.html
node render.js _mock_tmp.html >/dev/null
mv out/_mock_tmp.png "out/mock_${1}"
echo "out/mock_${1}"
