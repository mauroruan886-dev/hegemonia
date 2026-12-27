from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,time,json,csv
root=Path(sys.argv[1]); limit=int(sys.argv[2]); dest=Path(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 8347
s=(root/'index.html').read_text().replace('<head>','<head><script>Object.defineProperty(window,"localStorage",{value:{d:{},getItem(k){return this.d[k]??null},setItem(k,v){this.d[k]=String(v)},removeItem(k){delete this.d[k]}}});let rng='+str(seed)+';Math.random=()=>{rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng/4294967296};</script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); p=b.new_page(viewport={'width':1280,'height':800}); errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(s,wait_until='domcontentloaded');p.evaluate('''()=>{apply14(plan14({type:'FeatureCollection',features:[]},true));choice='BRA';newGame();S.living.settings.events=false;startObserver08();rival22().free=true;render=()=>{};save=()=>{};}''')
 with dest.open('w',newline='') as f:
  writer=None
  for i in range(limit):
   start=time.monotonic();r=p.evaluate('''()=>{for(let d of document.querySelectorAll('dialog[open]'))d.close();let old=S.round;endTurn();let report=Object.values(supplyState19().last),row={round:S.round,advanced:S.round>old,nonnegative:Object.values(S.countries).every(c=>['money','food','oil','industry','science','debt'].every(k=>Number.isFinite(c[k])&&c[k]>=0)),shortage:report.filter(x=>x.penalty>0).length,food:report.filter(x=>x.food?.short>0).length,oil:report.filter(x=>x.oil?.short>0).length,industry:report.filter(x=>x.industry?.short>0).length,active:report.length,wars:Object.keys(W08().wars).length,loss:S.lost||'',won:!!S.won,defaults:Object.values(S.countries).filter(c=>c.defaulted).length};if(S.lost||S.won){S.lost=false;S.won=false;S.ap=4;}return row}''');r['ms']=round((time.monotonic()-start)*1000)
   if writer is None:writer=csv.DictWriter(f,fieldnames=list(r));writer.writeheader()
   writer.writerow(r);f.flush()
   if i%10==0 or not r['advanced'] or not r['nonnegative']:print(json.dumps(r),flush=True)
   if not r['advanced'] or not r['nonnegative']:break
 print('completed',i+1,'errors',errors,flush=True);b.close()
