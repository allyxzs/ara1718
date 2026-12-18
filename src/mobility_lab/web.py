"""Trilingual page (EN default, PT/ES), dark premium UI."""

PAGE = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1718 · Mobility and Stretching Lab</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 15% -10%,#22d3ee33,transparent),radial-gradient(800px 480px at 95% 0%,#1e293b,transparent),#070b12;color:#e5edf7}
.wrap{max-width:1180px;margin:0 auto;padding:26px 18px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(28px,4.5vw,46px);margin:4px 0}h1 .num{color:#22d3ee}
.sub{color:#a8b8cc;max-width:720px;line-height:1.5}
.langs{display:flex;gap:6px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:#cbd5e1;padding:7px 14px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.active{background:#22d3ee;color:#0b1017}
.layout{margin-top:20px}.layout{display:grid;grid-template-columns:1fr;gap:20px}.hero{text-align:center}.grid2{display:grid;grid-template-columns:1.1fr .9fr;gap:20px}
.card{background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border:1px solid rgba(255,255,255,.13);border-radius:24px;padding:22px;backdrop-filter:blur(10px);box-shadow:0 18px 44px rgba(0,0,0,.35);margin-bottom:20px}
.hero-svg{width:min(320px,80vw);height:auto}.hero-svg.wide{width:min(640px,92vw)}
.stats{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:14px}
.stat{background:rgba(0,0,0,.28);border:1px solid #22d3ee66;border-radius:16px;padding:10px 16px;min-width:104px}
.stat b{display:block;font-size:22px;color:#22d3ee}.stat span{color:#a8b8cc;font-size:12px}
form{display:grid;gap:14px}.field{display:grid;gap:7px;font-weight:650;color:#dbe7f5}
select,input[type=number]{background:#0d1522;color:#e5edf7;border:1px solid rgba(255,255,255,.2);border-radius:13px;padding:11px 13px;font-size:16px;width:100%}
input[type=range]{flex:1;accent-color:#22d3ee}.range-row{display:flex;gap:12px;align-items:center}
output{font-size:20px;font-weight:800;color:#22d3ee;min-width:44px;text-align:right}
.checks{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px}
.check{display:flex;gap:10px;align-items:center;background:rgba(0,0,0,.25);border:1px solid rgba(255,255,255,.13);border-radius:14px;padding:11px 13px;cursor:pointer}
.check input{width:19px;height:19px;accent-color:#22d3ee}
.actions{display:flex;flex-wrap:wrap;gap:10px}
button.primary,button#demo-btn{border-radius:999px;padding:12px 22px;font-weight:800;cursor:pointer;font-size:15px}
button.primary{background:#22d3ee;color:#0b1017;border:0}
button#demo-btn{background:transparent;color:#e5edf7;border:1px solid rgba(255,255,255,.3)}
.result{display:grid;gap:10px}
.rrow{background:rgba(0,0,0,.28);border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:12px 15px}
.rrow b{color:#22d3ee;display:block;font-size:13px;text-transform:uppercase;letter-spacing:.06em;margin-bottom:4px}
.rrow .big{font-size:30px;font-weight:850}
.rrow ul{margin:4px 0;padding-left:19px;line-height:1.55}
.muted{color:#a8b8cc;line-height:1.55}
.warn{border-color:#22d3ee88}
footer{color:#7d90a8;font-size:13px;text-align:center;margin-top:8px}
@media(max-width:820px){.layout,.grid2{grid-template-columns:1fr}}
</style></head>
<body><div class="wrap">
<header><div><div class="muted">ARA 1718 · 17xx Sport</div>
<h1><span class="num">1718</span> Mobility and Stretching Lab</h1>
<p class="sub" data-i18n="subtitle">Joint-range arcs that turn your sport, stiff spots and minutes into a calm mobility routine.</p></div>
<nav class="langs" aria-label="Language">
<button type="button" data-lang="en" class="active">EN</button>
<button type="button" data-lang="pt">PT</button>
<button type="button" data-lang="es">ES</button></nav></header>
<main class="layout"><section class="card hero"><svg viewBox="0 0 640 240" class="hero-svg wide" role="img" aria-label="joint arcs"><path d="M 170 210 A 150 150 0 0 1 470 210" fill="none" stroke="#22d3ee" stroke-width="13" stroke-linecap="round" opacity="0.35" stroke-dasharray="386 471"/><path d="M 202 210 A 118 118 0 0 1 438 210" fill="none" stroke="#22d3ee" stroke-width="13" stroke-linecap="round" opacity="0.53" stroke-dasharray="303 370"/><path d="M 234 210 A 86 86 0 0 1 406 210" fill="none" stroke="#22d3ee" stroke-width="13" stroke-linecap="round" opacity="0.71" stroke-dasharray="221 270"/><path d="M 266 210 A 54 54 0 0 1 374 210" fill="none" stroke="#22d3ee" stroke-width="13" stroke-linecap="round" opacity="0.89" stroke-dasharray="139 169"/><circle cx="320" cy="210" r="12" fill="#fff"/><line x1="120" y1="222" x2="520" y2="222" stroke="#22d3ee" stroke-width="3" opacity=".5"/></svg>
<h2 data-i18n="heroTitle">Joint range arcs</h2>
<p class="muted" data-i18n="heroText">Each arc is a joint asking for a little more room — ankles, hips, spine, shoulders.</p>
<div class="stats"><div class="stat"><b>6 joints</b><span>ankle → neck</span></div><div class="stat"><b>15 min</b><span>demo routine</span></div><div class="stat"><b>EN/PT/ES</b><span>trilingual</span></div></div></section><div class="grid2"><section class="card"><h2 data-i18n="formTitle">Plan it</h2>
<form id="form"><label class="field"><span data-i18n="f_sport">Sport</span><select id="sport"><option value="running" selected data-i18n="opt_sport_running">Running</option><option value="cycling" data-i18n="opt_sport_cycling">Cycling</option><option value="swimming" data-i18n="opt_sport_swimming">Swimming</option><option value="strength" data-i18n="opt_sport_strength">Strength training</option><option value="desk" data-i18n="opt_sport_desk">Desk work</option></select></label>
<label class="field"><span data-i18n="f_minutes">Minutes available</span><span class="range-row"><input type="range" id="minutes" value="15" min="5" max="45" step="5"><output id="minutes-out">15</output></span></label>
<label class="field"><span data-i18n="f_stiffness">Stiffness (1–10)</span><span class="range-row"><input type="range" id="stiffness" value="6" min="1" max="10" step="1"><output id="stiffness-out">6</output></span></label><div class="checks"><label class="check"><input type="checkbox" id="j_ankles" data-group="joints" data-value="ankles" checked><span data-i18n="f_j_ankles">Ankles</span></label>
<label class="check"><input type="checkbox" id="j_hips" data-group="joints" data-value="hips" checked><span data-i18n="f_j_hips">Hips</span></label>
<label class="check"><input type="checkbox" id="j_thoracic" data-group="joints" data-value="thoracic" checked><span data-i18n="f_j_thoracic">Thoracic spine</span></label>
<label class="check"><input type="checkbox" id="j_shoulders" data-group="joints" data-value="shoulders"><span data-i18n="f_j_shoulders">Shoulders</span></label>
<label class="check"><input type="checkbox" id="j_wrists" data-group="joints" data-value="wrists"><span data-i18n="f_j_wrists">Wrists</span></label>
<label class="check"><input type="checkbox" id="j_neck" data-group="joints" data-value="neck"><span data-i18n="f_j_neck">Neck</span></label></div>
<div class="actions"><button type="submit" class="primary" data-i18n="run">Calculate</button>
<button type="button" id="demo-btn" data-i18n="demo">Load demo</button></div></form></section><section class="card"><h2 data-i18n="result">Result</h2>
<div id="result" class="result"><p class="muted" data-i18n="waiting">Your plan will appear here.</p></div></section></div></main>
<section class="card warn"><h2 data-i18n="disclaimerTitle">Honest limits</h2>
<p class="muted" data-i18n="disclaimer">General mobility education only — not medical advice, physiotherapy or rehabilitation. Never push into sharp, pinching or radiating pain; recent injury, surgery or persistent stiffness needs a qualified professional.</p></section>
<footer data-i18n="footer">ARA 1718</footer></div>
<script>
var I18N = {"en":{"subtitle":"Joint-range arcs that turn your sport, stiff spots and minutes into a calm mobility routine.","heroTitle":"Joint range arcs","heroText":"Each arc is a joint asking for a little more room — ankles, hips, spine, shoulders.","formTitle":"Plan it","run":"Calculate","demo":"Load demo","result":"Result","waiting":"Your plan will appear here.","disclaimerTitle":"Honest limits","disclaimer":"General mobility education only — not medical advice, physiotherapy or rehabilitation. Never push into sharp, pinching or radiating pain; recent injury, surgery or persistent stiffness needs a qualified professional.","footer":"ARA 1718 · local only on 127.0.0.1:17180 · no account, no telemetry","f_sport":"Sport","opt_sport_running":"Running","opt_sport_cycling":"Cycling","opt_sport_swimming":"Swimming","opt_sport_strength":"Strength training","opt_sport_desk":"Desk work","f_minutes":"Minutes available","f_stiffness":"Stiffness (1–10)","f_j_ankles":"Ankles","f_j_hips":"Hips","f_j_thoracic":"Thoracic spine","f_j_shoulders":"Shoulders","f_j_wrists":"Wrists","f_j_neck":"Neck","r_sport":"Sport","r_joints":"Joints","r_totalMinutes":"Total minutes","r_drills":"Drills","r_breathing":"Breathing","r_caution":"Caution"},"pt":{"subtitle":"Arcos de amplitude articular que transformam seu esporte, pontos rígidos e minutos numa rotina calma de mobilidade.","heroTitle":"Arcos de amplitude articular","heroText":"Cada arco é uma articulação pedindo um pouco mais de espaço — tornozelos, quadril, coluna, ombros.","formTitle":"Planeje","run":"Calcular","demo":"Carregar demo","result":"Resultado","waiting":"Seu plano aparece aqui.","disclaimerTitle":"Limites honestos","disclaimer":"Educação geral de mobilidade — não é orientação médica, fisioterapia ou reabilitação. Nunca force dor aguda, beliscante ou irradiada; lesão recente, cirurgia ou rigidez persistente precisa de um profissional qualificado.","footer":"ARA 1718 · só local em 127.0.0.1:17180 · sem conta, sem telemetria","f_sport":"Esporte","opt_sport_running":"Corrida","opt_sport_cycling":"Ciclismo","opt_sport_swimming":"Natação","opt_sport_strength":"Musculação","opt_sport_desk":"Trabalho sentado","f_minutes":"Minutos disponíveis","f_stiffness":"Rigidez (1–10)","f_j_ankles":"Tornozelos","f_j_hips":"Quadril","f_j_thoracic":"Coluna torácica","f_j_shoulders":"Ombros","f_j_wrists":"Punhos","f_j_neck":"Pescoço","r_sport":"Esporte","r_joints":"Articulações","r_totalMinutes":"Minutos totais","r_drills":"Exercícios","r_breathing":"Respiração","r_caution":"Cuidado"},"es":{"subtitle":"Arcos de rango articular que convierten tu deporte, zonas rígidas y minutos en una rutina tranquila de movilidad.","heroTitle":"Arcos de rango articular","heroText":"Cada arco es una articulación pidiendo un poco más de espacio: tobillos, cadera, columna, hombros.","formTitle":"Planifícalo","run":"Calcular","demo":"Cargar demo","result":"Resultado","waiting":"Tu plan aparecerá aquí.","disclaimerTitle":"Límites honestos","disclaimer":"Educación general de movilidad: no es consejo médico, fisioterapia ni rehabilitación. Nunca fuerces dolor agudo, pinzante o irradiado; una lesión reciente, cirugía o rigidez persistente necesita un profesional cualificado.","footer":"ARA 1718 · solo local en 127.0.0.1:17180 · sin cuenta, sin telemetría","f_sport":"Deporte","opt_sport_running":"Carrera","opt_sport_cycling":"Ciclismo","opt_sport_swimming":"Natación","opt_sport_strength":"Fuerza","opt_sport_desk":"Trabajo de escritorio","f_minutes":"Minutos disponibles","f_stiffness":"Rigidez (1–10)","f_j_ankles":"Tobillos","f_j_hips":"Cadera","f_j_thoracic":"Columna torácica","f_j_shoulders":"Hombros","f_j_wrists":"Muñecas","f_j_neck":"Cuello","r_sport":"Deporte","r_joints":"Articulaciones","r_totalMinutes":"Minutos totales","r_drills":"Ejercicios","r_breathing":"Respiración","r_caution":"Precaución"}};
var lang = localStorage.getItem("ara1718-lang") || "en";
if (!I18N[lang]) lang = "en";
function t(k) { return (I18N[lang] && I18N[lang][k]) || I18N.en[k] || k; }
function applyLang(l) {
  lang = l; localStorage.setItem("ara1718-lang", l);
  document.documentElement.lang = l === "pt" ? "pt-BR" : l;
  document.querySelectorAll("[data-i18n]").forEach(function(el) { el.textContent = t(el.getAttribute("data-i18n")); });
  document.querySelectorAll("[data-lang]").forEach(function(b) { b.classList.toggle("active", b.getAttribute("data-lang") === l); });
}
document.querySelectorAll("[data-lang]").forEach(function(b) {
  b.addEventListener("click", function() { applyLang(b.getAttribute("data-lang")); });
});
document.querySelectorAll("input[type=range]").forEach(function(r) {
  r.addEventListener("input", function() { var o = document.getElementById(r.id + "-out"); if (o) o.textContent = r.value; });
});
function esc(s) { return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;"); }
function fmtVal(v) {
  if (Array.isArray(v)) {
    if (!v.length) return "—";
    if (typeof v[0] === "object") return "<ul>" + v.map(function(it) {
      return "<li>" + Object.keys(it).map(function(k) { return esc(it[k]); }).join(" · ") + "</li>";
    }).join("") + "</ul>";
    return esc(v.join(", "));
  }
  if (v && typeof v === "object") return "<ul>" + Object.keys(v).map(function(k) {
    return "<li>" + esc(k) + ": " + esc(v[k]) + "</li>"; }).join("") + "</ul>";
  return esc(v);
}
function render(obj) {
  var html = "";
  Object.keys(obj).forEach(function(k) {
    if (k === "agent") return;
    var big = (k === "score" || k === "totalMinutes") ? ' class="big"' : "";
    html += '<div class="rrow"><b>' + esc(t("r_" + k)) + "</b><div" + big + ">" + fmtVal(obj[k]) + "</div></div>";
  });
  document.getElementById("result").innerHTML = html;
}
function payload() {
  var data = {};
  document.querySelectorAll("#form select").forEach(function(el) { data[el.id] = el.value; });
  document.querySelectorAll("#form input[type=number], #form input[type=range]").forEach(function(el) { data[el.id] = parseFloat(el.value); });
  document.querySelectorAll("#form input[type=checkbox]").forEach(function(el) {
    var g = el.getAttribute("data-group");
    if (g) { if (!data[g]) data[g] = []; if (el.checked) data[g].push(el.getAttribute("data-value")); }
    else data[el.id] = el.checked;
  });
  return data;
}
document.getElementById("form").addEventListener("submit", function(ev) {
  ev.preventDefault();
  fetch("/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(payload()) })
    .then(function(r) { return r.json(); }).then(render)
    .catch(function(e) { document.getElementById("result").textContent = String(e); });
});
document.getElementById("demo-btn").addEventListener("click", function() {
  fetch("/api/demo").then(function(r) { return r.json(); }).then(render);
});
applyLang(lang);
</script></body></html>
"""


def pagina_html():
    return PAGE
