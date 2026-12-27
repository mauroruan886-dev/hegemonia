from playwright.sync_api import sync_playwright
from pathlib import Path
import json, shutil
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text().replace('<head>','<head><script>Object.defineProperty(window,"localStorage",{value:{d:{},getItem(k){return this.d[k]??null},setItem(k,v){this.d[k]=String(v)},removeItem(k){delete this.d[k]}}});</script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(html,wait_until='domcontentloaded');p.evaluate("()=>{apply14(plan14({type:'FeatureCollection',features:[]},true));choice='BRA';newGame();openCommand23('troops')}")
 p.wait_for_timeout(300);p.screenshot(path=str(root/'preview-tropas.png'))
 p.locator('#name25').fill('1ª Brigada do Brasil');p.select_option('#cam25','sand');p.select_option('#emblem25','shield');p.select_option('#accent25','blue');p.get_by_role('button',name='Salvar identidade',exact=True).click();p.wait_for_timeout(200)
 result=p.evaluate('''()=>{let q=boardState().pieces.find(x=>x.id===editId25),d=q.identity25,st=JSON.parse(localStorage.getItem('hegemonia-adm1-v1'));return {name:d.name==='1ª Brigada do Brasil',cam:d.cam==='sand',emblem:d.emblem==='shield',saved:st.board.pieces.find(x=>x.id===q.id).identity25.name===d.name}}''')
 p.screenshot(path=str(root/'preview-personalizacao.png'))
 p.get_by_role('button',name='Localizar no mapa',exact=True).click();p.wait_for_timeout(200);p.screenshot(path=str(root/'preview-militar.png'))
 result.update(p.evaluate('''()=>{let q=currentPiece051(),n=q.n,seq=boardState().seq,mark=document.querySelector('#assets13 [data-piece="'+q.id+'"]');let prev=me().units[q.u];splitPiece();let x=boardState().pieces.find(x=>x.id>seq);return {map:!!mark&&mark.innerHTML.includes('unit25-inf-sand'),split:!!x&&x.identity25?.cam==='sand'&&q.n+x.n===n,unchanged:prev===me().units[q.u]}}'''))
 p.evaluate("()=>openCommand23('troops')")
 p.evaluate("()=>{setVisual25('compact',true);command23.close();renderVisualMap()}");p.wait_for_timeout(100);p.screenshot(path=str(root/'preview-compacto.png'))
 result['compact']=p.evaluate("()=>settings25().compact&&!!document.querySelector('#assets13 .plate25')")
 print(json.dumps(result,ensure_ascii=False),errors);assert all(result.values()) and not errors
 b.close()
