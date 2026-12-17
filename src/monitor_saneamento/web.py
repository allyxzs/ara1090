"""Página trilíngue EN/PT/ES (EN padrão, preferência em localStorage)."""

PAGINA = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1090 · Sanitation Monitor</title>
<style>
:root{--acc:#3ddc84;--acc2:#38e1ff;--bg:#070b16;--txt:#eef2ff;--mut:#9aa7c7;--line:rgba(255,255,255,.12)}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:radial-gradient(900px 500px at 85% -10%,color-mix(in srgb,var(--acc) 22%,transparent),transparent),radial-gradient(700px 420px at -10% 110%,color-mix(in srgb,var(--acc2) 16%,transparent),transparent),var(--bg);color:var(--txt);min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:28px 20px 48px}
header.top{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.mark{width:58px;height:58px;border-radius:18px;background:linear-gradient(140deg,var(--acc),var(--acc2));display:grid;place-items:center;font-weight:900;color:#0a0f1e;font-size:19px;box-shadow:0 10px 30px -10px var(--acc)}
h1{margin:0;font-size:clamp(24px,4vw,38px);line-height:1.1}
.tag{color:var(--mut);margin:4px 0 0}
.langs{display:flex;gap:6px;background:rgba(255,255,255,.06);border:1px solid var(--line);border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:var(--mut);font-weight:800;padding:8px 16px;border-radius:999px;cursor:pointer}
.langs button.on{background:var(--acc);color:#0a0f1e}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin:26px 0}
.kpi{background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:20px;padding:18px;backdrop-filter:blur(8px)}
.kpi b{display:block;font-size:clamp(26px,3.4vw,40px);line-height:1.05;background:linear-gradient(90deg,var(--acc),var(--acc2));-webkit-background-clip:text;background-clip:text;color:transparent}
.kpi span{color:var(--mut);font-size:13px}
.card{background:rgba(255,255,255,.045);border:1px solid var(--line);border-radius:24px;padding:22px;margin:16px 0;backdrop-filter:blur(8px)}
.card h2{margin:0 0 4px;font-size:22px}.sub{color:var(--mut);margin:0 0 18px}
.card h3{margin:0 0 14px}
.rows{display:flex;flex-direction:column;gap:8px}
.row{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;border-bottom:1px dashed var(--line);padding-bottom:8px;color:var(--mut)}
.row b{color:var(--txt)}
.pill{border:1px solid var(--glow,var(--acc));color:var(--glow,var(--acc));border-radius:999px;padding:2px 12px;font-size:12px;font-weight:800}
.note{color:var(--mut);font-size:14px;line-height:1.55}
footer{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;color:var(--mut);font-size:13px;margin-top:22px}
.toggle{display:flex;gap:8px;align-items:center;color:var(--mut);margin-bottom:14px;cursor:pointer}.toggle input{accent-color:var(--acc);width:18px;height:18px}.panels{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}.panel{background:linear-gradient(165deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid var(--line);border-top:3px solid var(--glow);border-radius:20px;padding:18px}.panel header{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:12px}.bar{display:grid;grid-template-columns:64px 1fr 58px;gap:10px;align-items:center;margin:8px 0;font-size:13px;color:var(--mut)}.bar b{color:var(--txt);text-align:right}.track{background:rgba(255,255,255,.08);border-radius:999px;height:10px;overflow:hidden}.track i{display:block;height:100%;border-radius:999px}.al{color:var(--mut);margin:10px 0 0}.alerts{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px;color:var(--mut)}.alerts b{color:var(--txt)}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="brand"><div class="mark">1090</div>
    <div><h1 data-i18n="name">Sanitation Monitor</h1><p class="tag" data-i18n="tagline"></p></div></div>
  <nav class="langs" aria-label="Language">
    <button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
  </nav>
</header>
<section class="kpis">
  <div class="kpi"><b id="k1v">–</b><span data-i18n="k1"></span></div>
  <div class="kpi"><b id="k2v">–</b><span data-i18n="k2"></span></div>
  <div class="kpi"><b id="k3v">–</b><span data-i18n="k3"></span></div>
  <div class="kpi"><b id="k4v">–</b><span data-i18n="k4"></span></div>
</section>
<section class="card"><h2 data-i18n="hero"></h2><p class="sub" data-i18n="heroSub"></p><div id="hero"></div></section>
<section class="card" id="detail"></section>
<section class="card"><p class="note" data-i18n="note"></p></section>
<footer><span data-i18n="local"></span><span data-i18n="demoData"></span><span>ARA 1090 · 127.0.0.1:10900</span></footer>
</div>
<script>
var I18N = {
 "en": {
  "name": "Sanitation Monitor",
  "tagline": "Water in, sewage out, losses in plain sight.",
  "hero": "Neighborhood panels",
  "heroSub": "Water, sewage and losses per neighborhood, with alerts raised by transparent thresholds.",
  "k1": "Water coverage (avg)",
  "k2": "Sewage coverage (avg)",
  "k3": "Distribution losses (avg)",
  "k4": "Active alerts",
  "a": "water",
  "b": "sewage",
  "c": "losses",
  "d": "index",
  "e": "alerts",
  "f": "Show alerts only",
  "good": "Good",
  "watch": "Watch",
  "critical": "Critical",
  "detail": "Alert board",
  "note": "Demo data is fictional and fixed. Indicators and thresholds here are illustrative — official sanitation data and alerts come from the utility and public bodies (in Brazil, e.g. SNIS/ANA and the local provider). In an emergency, contact the provider.",
  "local": "Local & private · 127.0.0.1 only · no telemetry",
  "demoData": "Deterministic offline demo"
 },
 "pt": {
  "name": "Monitor de Saneamento",
  "tagline": "Água que chega, esgoto que sai, perdas à vista.",
  "hero": "Painéis por bairro",
  "heroSub": "Água, esgoto e perdas por bairro, com alertas por limiares transparentes.",
  "k1": "Cobertura de água (média)",
  "k2": "Cobertura de esgoto (média)",
  "k3": "Perdas na distribuição (média)",
  "k4": "Alertas ativos",
  "a": "água",
  "b": "esgoto",
  "c": "perdas",
  "d": "índice",
  "e": "alertas",
  "f": "Mostrar só alertas",
  "good": "Bom",
  "watch": "Atenção",
  "critical": "Crítico",
  "detail": "Quadro de alertas",
  "note": "Dados da demo são fictícios e fixos. Indicadores e limiares aqui são ilustrativos — dados e alertas oficiais de saneamento vêm da concessionária e dos órgãos públicos (no Brasil, ex. SNIS/ANA e a prestadora local). Em emergência, fale com a prestadora.",
  "local": "Local e privado · só 127.0.0.1 · sem telemetria",
  "demoData": "Demo offline determinística"
 },
 "es": {
  "name": "Monitor de Saneamiento",
  "tagline": "Agua que llega, alcantarillado que sale, pérdidas a la vista.",
  "hero": "Paneles por barrio",
  "heroSub": "Agua, alcantarillado y pérdidas por barrio, con alertas por umbrales transparentes.",
  "k1": "Cobertura de agua (media)",
  "k2": "Cobertura de alcantarillado (media)",
  "k3": "Pérdidas en distribución (media)",
  "k4": "Alertas activas",
  "a": "agua",
  "b": "alcantarillado",
  "c": "pérdidas",
  "d": "índice",
  "e": "alertas",
  "f": "Mostrar solo alertas",
  "good": "Bueno",
  "watch": "Atención",
  "critical": "Crítico",
  "detail": "Tablero de alertas",
  "note": "Los datos de la demo son ficticios y fijos. Indicadores y umbrales aquí son ilustrativos — los datos y alertas oficiales vienen de la concesionaria y los organismos públicos (en Brasil, p. ej. SNIS/ANA y el prestador local). En emergencia, contacta al prestador.",
  "local": "Local y privado · solo 127.0.0.1 · sin telemetría",
  "demoData": "Demo sin conexión determinista"
 }
};
var DEMO = {"agent": "ara1090", "reference_date": "2026-12-17", "neighborhoods": [{"name": "Centro", "water": 99.2, "sewage": 96.5, "losses": 18.0, "alerts": [], "index": 94.68, "status": "good"}, {"name": "Jardim Aurora", "water": 97.8, "sewage": 88.1, "losses": 24.5, "alerts": [], "index": 89.46, "status": "good"}, {"name": "Vila Esperança", "water": 91.4, "sewage": 64.2, "losses": 38.7, "alerts": ["water coverage below 95%", "sewage coverage below 80%", "distribution losses above 35%"], "index": 74.5, "status": "watch"}, {"name": "Parque Industrial", "water": 98.6, "sewage": 92.0, "losses": 21.3, "alerts": [], "index": 91.98, "status": "good"}, {"name": "Alto da Serra", "water": 94.0, "sewage": 71.8, "losses": 29.9, "alerts": ["water coverage below 95%", "sewage coverage below 80%"], "index": 80.34, "status": "good"}, {"name": "Ribeirão", "water": 89.7, "sewage": 58.4, "losses": 42.1, "alerts": ["water coverage below 95%", "sewage coverage below 80%", "distribution losses above 35%"], "index": 70.82, "status": "watch"}], "summary": {"neighborhoods": 6, "water_avg": 95.12, "sewage_avg": 78.5, "losses_avg": 29.08, "alerts": 8}};
var lang = localStorage.getItem('ara1090-lang') || 'en';
if (!I18N[lang]) lang = 'en';
function t(k){ return I18N[lang][k] || k; }
function row(label, value){ return '<div class="row"><span>'+label+'</span><b>'+value+'</b></div>'; }
function setKpis(v){ for (var i=0;i<4;i++) document.getElementById('k'+(i+1)+'v').textContent = v[i]; }

var onlyAlerts = false;
function bar(label, v, invert){
  var good = invert ? v<=25 : v>=95, mid = invert ? v<=35 : v>=85;
  var c = good ? '#3ddc84' : (mid ? '#ffb35c' : '#ff6b6b');
  return '<div class="bar"><span>'+label+'</span><div class="track"><i style="width:'+Math.min(100,v)+'%;background:'+c+'"></i></div><b>'+v.toFixed(1)+'%</b></div>';
}
function renderHero(d){
  var html = '<label class="toggle"><input type="checkbox" id="onlyAlerts"'+(onlyAlerts?' checked':'')+'> '+t('f')+'</label><div class="panels">';
  d.neighborhoods.forEach(function(n){
    if (onlyAlerts && n.alerts.length === 0) return;
    var c = n.status==='good' ? '#3ddc84' : (n.status==='watch' ? '#ffb35c' : '#ff6b6b');
    html += '<article class="panel" style="--glow:'+c+'"><header><b>'+n.name+'</b>'
      + '<span class="pill" style="--glow:'+c+'">'+t(n.status)+' · '+n.index.toFixed(0)+'</span></header>'
      + bar(t('a'), n.water, false) + bar(t('b'), n.sewage, false) + bar(t('c'), n.losses, true)
      + '<p class="al">'+t('e')+': '+n.alerts.length+'</p></article>';
  });
  html += '</div>';
  document.getElementById('hero').innerHTML = html;
  document.getElementById('onlyAlerts').addEventListener('change', function(ev){ onlyAlerts = ev.target.checked; renderHero(DEMO); });
  var html2 = '<h3>'+t('detail')+'</h3><ul class="alerts">';
  var any = false;
  d.neighborhoods.forEach(function(n){ n.alerts.forEach(function(al){
    any = true; html2 += '<li><b>'+n.name+'</b> — '+al+'</li>'; }); });
  if (!any) html2 += '<li>—</li>';
  document.getElementById('detail').innerHTML = html2 + '</ul>';
}

function renderAll(){
  document.documentElement.lang = lang === 'pt' ? 'pt-BR' : lang;
  document.title = 'ARA 1090 · ' + t('name');
  Array.prototype.forEach.call(document.querySelectorAll('[data-i18n]'), function(el){
    el.textContent = t(el.getAttribute('data-i18n'));
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-lang]'), function(el){
    el.classList.toggle('on', el.getAttribute('data-lang') === lang);
  });
  setKpis([d.summary.water_avg.toFixed(1)+'%', d.summary.sewage_avg.toFixed(1)+'%', d.summary.losses_avg.toFixed(1)+'%', d.summary.alerts]);
  renderHero(DEMO);
}
Array.prototype.forEach.call(document.querySelectorAll('[data-lang]'), function(el){
  el.addEventListener('click', function(){
    lang = el.getAttribute('data-lang');
    localStorage.setItem('ara1090-lang', lang);
    renderAll();
  });
});
renderAll();
fetch('/api/demo').then(function(r){ return r.json(); }).then(function(d){ DEMO = d; renderAll(); }).catch(function(){});
</script>
</body>
</html>
"""
