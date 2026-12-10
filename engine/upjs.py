import json,sys
n,time,date=sys.argv[1:4]
m=json.load(open('/root/jobs/wk/meta.json'))['meta'][n]
title=json.load(open(f'/root/jobs/wk/{n}.json'))['title']
tpl=open('/root/scripts/up_template.js').read()
print(tpl.replace('__FILE__',json.dumps(n+'.mp4')).replace('__NAME__',json.dumps(title.rstrip('?')+'.mp4')).replace('__TITLE__',json.dumps(m['yt']+' #shorts')).replace('__DESC__',json.dumps(m['desc'])).replace('__TIME__',json.dumps(time)).replace('__DATE__',json.dumps(date)))
