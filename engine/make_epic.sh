#!/bin/bash
# usage: make_epic.sh jobs/<slug>.json <slug>  -> /root/out/<slug>.mp4
set -e
SPEC=$(realpath $1); NAME=$2
cd /tmp && python3 /root/scripts/tts.py $SPEC /root/vm/public/$NAME >/dev/null
python3 /root/scripts/bed.py $SPEC /root/vm/public/$NAME/durs.json /root/vm/public/$NAME/bed.wav
python3 -c "
import json
s=json.load(open('$SPEC')); a=json.load(open('/root/vm/public/$NAME/durs.json')); s['durs']=a['durs']; s['envs']=a['envs']; s['audioDir']='$NAME'; s['bed']=True
json.dump({'spec':s},open('/root/jobs/$NAME.props.json','w')); print('$NAME', round(sum(s['durs']),1),'s')"
cd /root/vm && npx remotion render src/index.ts EpicShort /root/out/$NAME.mp4 --props=/root/jobs/$NAME.props.json --browser-executable=/usr/bin/google-chrome --concurrency=4 2>&1 | tail -1
