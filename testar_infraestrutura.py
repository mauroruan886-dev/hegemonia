from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil,json
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text().replace('<head>','<head><script>Object.defineProperty(window,"localStorage",{value:{d:{},getItem(k){return this.d[k]??null},setItem(k,v){this.d[k]=String(v)},removeItem(k){delete this.d[k]}}});</script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(html,wait_until='domcontentloaded')
 p.evaluate("()=>{apply14(plan14({type:'FeatureCollection',features:[]},true));choice='BRA';newGame();chosenTile=CAPS.BRA;target='BRA';openConstruction17()}")
 p.wait_for_timeout(250);p.screenshot(path=str(root/'preview-construcoes.png'))
 result=p.evaluate('''()=>({all:Object.keys(buildings).length===18&&Object.keys(buildings).every(k=>buildArt[k].includes('infra22-')),symbols:document.querySelectorAll('[id^="infra22-"]').length>=18,city:[1,2,3].every(k=>cityArt(k).includes('infra22-city')),cards:!!document.querySelector('.c17card use[href^="#infra22-"]')})''')
 print(result,errors);assert all(result.values()) and not errors
 p.evaluate('''()=>{let k=CAPS.BRA;chosenTile=k;target='BRA';let before=usedSlots13(k),money=me().money;let err=buildError06('market');if(err)throw Error(err);build('market');if(usedSlots13(k)!==before+1||me().money>=money)throw Error('build cost/slots');document.querySelectorAll('dialog[open]').forEach(d=>d.close());setMode('resources');let t=tileBy[k];zoom=5;pan=[t[2]-1008/zoom/2,t[3]-420/zoom/2];render();}''')
 p.wait_for_timeout(250);p.screenshot(path=str(root/'preview-recursos.png'));print('map',p.evaluate('''()=>!!document.querySelector('#assets13 use[href^="#infra22-"]')'''), 'errors',errors);assert not errors
 b.close()
