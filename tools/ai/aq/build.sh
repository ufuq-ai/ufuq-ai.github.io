#!/bin/sh
# يدرّب مخ «اسأل أفق» ويكتب ملفاته في ai/ (نحو دقيقتين على أربع نوى، والقاموس in/dict.txt داخل فيه). يحتاج numpy وtorch
set -e
cd "$(dirname "$0")"
ALL=1 TH=4 MC=10 python3 train.py full.pt "" 30 64
python3 mkfiles.py full
rm -f full.pt full.bin full.json
echo "بعده: tools/build_public.py ثم من tools/tests: aq.js وcoverage.js وask.js وaskfull.js وchat.js"
