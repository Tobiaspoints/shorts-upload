#!/bin/bash
# usage: make.sh spec.json name
set -e
SPEC=$1; NAME=$2
cd /tmp && python3 /root/scripts/tts.py $SPEC /root/vm/public/$NAME >/dev/null
python3 -c "
import json,sys
s=json.load(open('$SPEC')); s['durs']=json.load(open('/root/vm/public/$NAME/durs.json')); s['audioDir']='$NAME'
json.dump({'spec':s},open('/root/jobs/$NAME.props.json','w')); print('$NAME', round(sum(s['durs']),1),'s')"
cd /root/vm && npx remotion render src/index.ts Short /root/out/$NAME.mp4 --props=/root/jobs/$NAME.props.json --browser-executable=/usr/bin/google-chrome --concurrency=4 2>&1 | tail -1
