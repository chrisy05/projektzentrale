from pathlib import Path
root=Path(__file__).resolve().parents[1]
app=(root/'dist/app.js').read_text()
url='https://script.google.com/macros/s/AKfycbz3hAQw8nBhZlYmqboy7LfF5KnCIpNHdMBO97jvOUInrFa-b0ovvpACq8H0gwFdz0fu/exec'
app=app.replace("let state=emptyState(),view='tasks',scope='week',year=1,projectFilter='',search='',busy=false,live=!!(window.google&&google.script&&google.script.run);", "let state=emptyState(),view='tasks',scope='week',year=1,projectFilter='',search='',busy=false,live=true;const PZ_ENDPOINT='"+url+"';let pzKey=sessionStorage.getItem('pz-connection-key')||'';")
app=app.replace("function rpc(name,...args){return new Promise((resolve,reject)=>google.script.run.withSuccessHandler(resolve).withFailureHandler(reject)[name](...args))}", "async function rpc(name,...args){const response=await fetch(PZ_ENDPOINT,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({key:pzKey,action:name,state:args[0],revision:args[1]})});const data=await response.json();if(!data.ok)throw Error(data.error||'Verbindung fehlgeschlagen');return name==='getState'?data.state:data.result}")
app=app.replace("async function loadState(){try{if(live)", "async function loadState(){if(!pzKey){$('#mode').textContent='Private Verbindung · Zugangsschlüssel eingeben';$('#content').innerHTML='<div class=\"panel\"><h2>Projektzentrale verbinden</h2><p>Den Zugangsschlüssel aus deiner privaten Google-Webapp hier eingeben. Er wird nur für diese Browsersitzung gespeichert.</p><input type=\"password\" id=\"pzKey\" autocomplete=\"off\" aria-label=\"Zugangsschlüssel\"><button class=\"primary\" id=\"connectPz\">Verbinden</button></div>';$('#newTask').disabled=true;$('#connectPz').onclick=()=>{pzKey=$('#pzKey').value.trim();if(!pzKey)return;sessionStorage.setItem('pz-connection-key',pzKey);loadState()};return}$('#newTask').disabled=false;try{if(live)")
app=app.replace("bindId('refresh',loadState)","bindId('refresh',loadState);bindId('disconnect',()=>{sessionStorage.removeItem('pz-connection-key');pzKey='';loadState()})")
app=app.replace("${live?'<button id=\"refresh\">Sheet neu laden</button>':''}","${live?'<button id=\"refresh\">Sheet neu laden</button><button id=\"disconnect\">Verbindung trennen</button>':''}")
app=app.replace("'Diese Oberfläche läuft in Google Apps Script und liest und schreibt das verbundene Sheet.'","'Diese Oberfläche läuft auf Systeme.io. Das verbundene Google Sheet ist die führende Datenbank.'")
app=app.replace("<button id=\"showConnectionKey\">Systeme.io verbinden</button>","")
app=app.replace("<p class=\"help\">Der vollständige Apps-Script-Adapter ist im Codepaket vorbereitet. Seine Google-Anmeldung und erste Bereitstellung sind noch erforderlich. Es werden keine Zugangsdaten in dieser Oberfläche abgefragt.</p>","<p class=\"help\">Der Zugangsschlüssel bleibt in dieser Browsersitzung. Trenne die Verbindung auf einem gemeinsam genutzten Gerät anschließend.</p>")
app=app.replace("$('#content').innerHTML='<div class=\"panel\">Bitte Verbindung prüfen und erneut laden. Bestehende Daten werden nicht überschrieben.</div>';$('#newTask').disabled=true", "$('#content').innerHTML='<div class=\"panel\">Bitte Verbindung prüfen und erneut laden. Bestehende Daten werden nicht überschrieben.<br><button id=\"retryConnection\">Schlüssel erneut eingeben</button></div>';$('#retryConnection').onclick=()=>{sessionStorage.removeItem('pz-connection-key');pzKey='';loadState()};$('#newTask').disabled=true")
html=(root/'dist/index.html').read_text()
fragment=html.split('<body>',1)[1].split('</body>',1)[0].replace('<script src="app.js"></script>','')
css=(root/'dist/style.css').read_text()
# The host document has its own header, navigation and styles. Scope the app
# so its design cannot alter the Systeme.io editor or other page elements.
import re
def scoped(match):
    selector=match.group(1)
    if selector.startswith('@'):
        return selector+'{'
    names=[s.strip() for s in selector.split(',')]
    return ','.join('#pz-app' if s in (':root','body') else '#pz-app '+s for s in names)+'{'
css=re.sub(r'([^{}]+)\{',scoped,css)
html='<style>#pz-app{position:fixed;inset:0;z-index:2147483000;background:#f5f8f7;overflow:auto;color:#163b44;font:16px/1.5 Barlow,system-ui,sans-serif}'+css+'</style><div id="pz-app">'+fragment+'</div><script>'+app.replace('</script','<\\/script')+'</script>'
(root/'dist/systeme.html').write_text(html)
print('systeme.html',len(html),'bytes')
