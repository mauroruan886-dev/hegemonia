"""Teste de regressão. Uso: pip install playwright; playwright install chromium; python testar_simulacao.py 200"""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys,time,csv,shutil,os
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text().replace('<head>','<head><script>Object.defineProperty(window,"localStorage",{value:{d:{},getItem(k){return this.d[k]??null},setItem(k,v){this.d[k]=String(v)},removeItem(k){delete this.d[k]}}});let rng=8347;Math.random=()=>{rng=(Math.imul(1664525,rng)+1013904223)>>>0;return rng/4294967296};</script>',1)
with sync_playwright() as pw:
 executable=os.environ.get('HEGEMONIA_BROWSER') or shutil.which('chromium')
 b=pw.chromium.launch(**({'executable_path':executable} if executable else {}),headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':1440,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content(html,wait_until='domcontentloaded');p.evaluate("()=>{apply14(plan14({type:'FeatureCollection',features:[]},true));choice='BRA';newGame()}")
 result=p.evaluate('''()=>{let init=JSON.stringify(S),out={};let port=Object.keys(ports09).find(k=>tileOwner(tileBy[k])==='BRA');chosenTile=port;target='BRA';me().money=500;me().industry=300;me().oil=100;me().tech=3;S.ap=4;build('port');fleetBuild23('transport');let f=boardState().pieces.find(p=>p.kind23==='transport');let soldier=boardState().pieces.find(p=>p.u==='inf');soldier.tile=port;let n=soldier.n;if(n>6){me().units.inf-=n-6;soldier.n=6;n=6;}chosenPiece=f.id;chosenTile=f.tile;let prev=me().units.inf;loadFleet23(soldier.id);out.embark=f.cargo23.reduce((n,p)=>n+p.n,0)===n&&me().units.inf===prev-n;command23.close();f.mp=2;unloadFleet23(port);out.unload=f.cargo23.length===0&&me().units.inf===prev;command23.close();S=JSON.parse(init);me().money=500;S.ap=4;dipPartner23='USA';openCommand23('dip');$('partner23').value='USA';$('offer23').value='trade';$('price23').value='30';negotiate23();out.proposal=!!world23().negotiation;let before=me().money,other=S.countries.USA.money;accept23();out.treaty=!!treaty('BRA','USA').trade&&me().money===before-30&&S.countries.USA.money===other+30;command23.close();S=JSON.parse(init);let org=orgs23().MERC;out.merc=org.members.includes('BRA');orgAction23('MERC','leave');out.leave=!org.members.includes('BRA');command23.close();S=JSON.parse(init);chosenTile=CAPS.BRA;target='BRA';me().money=500;queue23('build',chosenTile,'farm');let id=world23().queue[0].id;cancelOrder23(id);out.cancel=world23().queue.length===0;command23.close();S=JSON.parse(init);render();save();return out}''')
 print('functional',result,flush=True)
 p.evaluate("()=>{S.living.settings.events=false;S.spectator=true;}")
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 200
 with (root/'auditoria_simulacao.csv').open('w',newline='',encoding='utf-8') as f:
  writer=None
  for i in range(limit):
   t=time.monotonic();r=p.evaluate('''()=>{for(let d of document.querySelectorAll('dialog[open]'))d.close();let old=S.round;endTurn();return {round:S.round,advanced:S.round>old,nonnegative:Object.values(S.countries).every(c=>['money','food','oil','industry','science'].every(k=>Number.isFinite(c[k])&&c[k]>=0)),shortage:Object.values(supplyState19().last).filter(x=>x.penalty>0).length,wars:Object.keys(W08().wars).length,loss:!!S.lost,won:!!S.won,aiFirms:Object.values(world23().firms).filter(x=>Object.keys(x).length).length,naval:S.living.armies.filter(x=>x.u==='navy').length}}''');r['ms']=round((time.monotonic()-t)*1000)
   if writer is None:writer=csv.DictWriter(f,fieldnames=list(r));writer.writeheader()
   writer.writerow(r);f.flush()
   if i%10==0 or r['loss'] or r['won'] or not r['advanced'] or not r['nonnegative']:print(json.dumps(r),flush=True)
   if not r['advanced'] or not r['nonnegative'] or r['loss'] or r['won']:break
 print('completed',i+1,'errors',errors,flush=True);b.close()
