#!/bin/bash
# usage: make_dark.sh jobs/<slug>.json <slug>  -> /root/out/<slug>.mp4
set -e
SPEC=$(realpath $1); NAME=$2
cd /tmp && python3 /root/scripts/tts.py $SPEC /root/vm/public/$NAME >/dev/null
python3 -c "
import json
s=json.load(open('$SPEC')); a=json.load(open('/root/vm/public/$NAME/durs.json')); s['durs']=a['durs']; s['envs']=a['envs']; s['audioDir']='$NAME'
json.dump({'spec':s},open('/root/jobs/$NAME.props.json','w')); print('$NAME', round(sum(s['durs']),1),'s')
open('/tmp/$NAME.len','w').write(str(sum(s['durs'])+1))"
python3 /root/scripts/emoji.py $SPEC && python3 /root/scripts/drone.py /root/vm/public/$NAME/drone.wav $(cat /tmp/$NAME.len)
cd /root/vm && npx remotion render src/index.ts DarkShort /root/out/$NAME.mp4 --props=/root/jobs/$NAME.props.json --browser-executable=/usr/bin/google-chrome --concurrency=4 --image-format=png --video-bitrate=10M --x264-preset=slow 2>&1 | tail -1
