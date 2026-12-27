# D17 (21/12/2026): recolha de dados no site, em todas as páginas.
#   1) Aviso de cookies com 3 categorias (necessários · estatística · marketing). "Aceitar" e "Recusar" no 1.º ecrã, do mesmo
#      tamanho; "Personalizar" abre as categorias. A escolha fica no aparelho (localStorage) 12 meses e muda-se no rodapé ("Cookies").
#   2) Eventos próprios, sem cookies (vão pelo site-sinal para site_events): até onde desce, tempo de cada secção no ecrã,
#      cliques nos botões importantes, passos/campos/erros do formulário (NUNCA o que se escreve), saída da página.
#   3) PostHog Cloud EU (gravações, mapas de calor) só com "estatística" aceite e só no domínio real; todos os campos tapados.
#   4) "O que faltou?": pergunta de um toque a quem vai sair sem reservar (uma vez por visita).
# Regra do Fábio: nada de dados pessoais além do que o cliente escreve para reservar. Nunca fingerprinting nem IP guardado.
import json

from config import POSTHOG_KEY, SLUGS

PRIV = {l: SLUGS['privacy'][l] for l in ('pt', 'en', 'es', 'fr')}
PRICES = [SLUGS['prices'][l] for l in ('pt', 'en', 'es', 'fr')]

TXT = {
 'pt': dict(t='Usamos cookies para melhorar a reserva.',
            p='Os necessários estão sempre ligados. Com a sua autorização, medimos como o site é usado e, mais tarde, as nossas campanhas.',
            priv='Política de privacidade', yes='Aceitar', no='Recusar', more='Personalizar', save='Guardar escolhas', close='Fechar',
            c0='Necessários', c0d='Para o site e a reserva funcionarem. Sempre ligados.',
            c1='Estatística', c1d='Gravações da visita e mapas de calor para melhorarmos o site (PostHog, servidores na UE). O que escreve nos campos nunca é gravado.',
            c2='Marketing', c2d='Medir os nossos anúncios (Meta, Google). Só se liga quando tivermos campanhas.',
            on='Ligado', always='Sempre',
            q='Antes de ir: o que faltou?', thanks='Obrigado. Isto ajuda-nos a melhorar.', wa='Falar connosco no WhatsApp',
            r=[('so_ver', 'Só estava a ver'), ('preco', 'Queria saber o preço antes'), ('falar', 'Prefiro falar com alguém'), ('nao_encontrei', 'Não encontrei o que procurava')]),
 'en': dict(t='We use cookies to improve your booking.',
            p='Essential cookies are always on. With your permission, we measure how the site is used and, later on, our campaigns.',
            priv='Privacy policy', yes='Accept', no='Decline', more='Customise', save='Save choices', close='Close',
            c0='Essential', c0d='Needed for the site and the booking to work. Always on.',
            c1='Statistics', c1d='Visit recordings and heatmaps so we can improve the site (PostHog, servers in the EU). What you type in the fields is never recorded.',
            c2='Marketing', c2d='Measuring our ads (Meta, Google). Only switched on when we run campaigns.',
            on='On', always='Always',
            q='Before you go: what was missing?', thanks='Thank you. This helps us improve.', wa='Talk to us on WhatsApp',
            r=[('so_ver', 'Just looking'), ('preco', 'I wanted to see the price first'), ('falar', "I'd rather talk to someone"), ('nao_encontrei', "I didn't find what I was looking for")]),
 'es': dict(t='Usamos cookies para mejorar la reserva.',
            p='Las necesarias están siempre activas. Con su permiso, medimos cómo se usa el sitio y, más adelante, nuestras campañas.',
            priv='Política de privacidad', yes='Aceptar', no='Rechazar', more='Personalizar', save='Guardar opciones', close='Cerrar',
            c0='Necesarias', c0d='Para que el sitio y la reserva funcionen. Siempre activas.',
            c1='Estadística', c1d='Grabaciones de la visita y mapas de calor para mejorar el sitio (PostHog, servidores en la UE). Lo que escribe en los campos nunca se graba.',
            c2='Marketing', c2d='Medir nuestros anuncios (Meta, Google). Solo se activa cuando tengamos campañas.',
            on='Activo', always='Siempre',
            q='Antes de irse: ¿qué le faltó?', thanks='Gracias. Esto nos ayuda a mejorar.', wa='Hablar con nosotros por WhatsApp',
            r=[('so_ver', 'Solo estaba mirando'), ('preco', 'Quería saber el precio antes'), ('falar', 'Prefiero hablar con alguien'), ('nao_encontrei', 'No encontré lo que buscaba')]),
 'fr': dict(t='Nous utilisons des cookies pour améliorer votre réservation.',
            p='Les cookies nécessaires sont toujours actifs. Avec votre accord, nous mesurons l’usage du site et, plus tard, nos campagnes.',
            priv='Politique de confidentialité', yes='Accepter', no='Refuser', more='Personnaliser', save='Enregistrer mes choix', close='Fermer',
            c0='Nécessaires', c0d='Pour que le site et la réservation fonctionnent. Toujours actifs.',
            c1='Statistiques', c1d='Enregistrements de visite et cartes de chaleur pour améliorer le site (PostHog, serveurs dans l’UE). Ce que vous saisissez n’est jamais enregistré.',
            c2='Marketing', c2d='Mesurer nos publicités (Meta, Google). Activé seulement lorsque nous aurons des campagnes.',
            on='Activé', always='Toujours',
            q='Avant de partir : que vous a-t-il manqué ?', thanks='Merci. Cela nous aide à nous améliorer.', wa='Nous écrire sur WhatsApp',
            r=[('so_ver', 'Je regardais simplement'), ('preco', 'Je voulais connaître le prix avant'), ('falar', 'Je préfère parler à quelqu’un'), ('nao_encontrei', 'Je n’ai pas trouvé ce que je cherchais')]),
}

CSS = """<style>
.ck,.fq{position:fixed;z-index:90;left:16px;right:16px;bottom:16px;max-width:520px;background:#141311;color:#EEEADF;border-radius:16px;
 box-shadow:0 18px 48px rgba(0,0,0,.45);font:15px/1.5 "Jost",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;padding:20px 20px 18px}
/* o aviso fica em cima, por baixo do menu: em baixo tapava o campo do destino e o botão (27/12). z-index abaixo do menu, para o menu abrir por cima */
.ck{z-index:45;top:calc(80px + env(safe-area-inset-top));bottom:auto;left:auto;width:min(440px,calc(100vw - 32px));max-height:calc(100svh - 96px);overflow:auto}
.ck[hidden],.fq[hidden],.ck [hidden]{display:none!important}
.ck h2,.fq h2{font-family:inherit;font-weight:600;font-size:17px;line-height:1.35;margin:0 0 6px;color:#EEEADF;letter-spacing:0;text-transform:none}
.ck p{margin:0;color:#CFC9BB;font-size:14px}
.ck a{color:#E3C68C;text-underline-offset:.18em}
.ck-b{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.ck-b button,.ck-save{font-family:inherit;font-weight:600;font-size:15px;line-height:1;min-height:46px;border-radius:999px;cursor:pointer;padding:0 16px}
.ck-yes,.ck-save{background:#C9A25E;color:#0b0a08;border:1px solid #C9A25E}
.ck-no{background:transparent;color:#EEEADF;border:1.5px solid #CFC9BB}
.ck-yes:hover,.ck-save:hover{background:#D6B373}.ck-no:hover{background:rgba(255,255,255,.06)}
.ck-more{display:block;margin:12px auto 0;background:none;border:0;color:#E3C68C;font-family:inherit;font-size:14px;text-decoration:underline;text-underline-offset:.2em;cursor:pointer;padding:6px}
.ck-cats{margin-top:14px;display:grid;gap:8px}
.ck-cat{display:grid;grid-template-columns:1fr auto;gap:2px 14px;align-items:center;background:rgba(255,255,255,.05);border-radius:12px;padding:12px 14px}
.ck-cat b{font-weight:600;font-size:15px}.ck-cat small{grid-column:1;color:#B5AFA0;font-size:13px;line-height:1.45}
.ck-cat .sw{grid-row:1/3;grid-column:2}
.ck-cat input{appearance:none;-webkit-appearance:none;width:44px;height:26px;border-radius:999px;background:#3a3833;position:relative;cursor:pointer;margin:0;transition:background .2s}
.ck-cat input::after{content:"";position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#EEEADF;transition:transform .2s cubic-bezier(.23,1,.32,1)}
.ck-cat input:checked{background:#C9A25E}.ck-cat input:checked::after{transform:translateX(18px)}
.ck-cat input:disabled{opacity:.7;cursor:default}
.ck-save{width:100%;margin-top:14px}
.ck :focus-visible,.fq :focus-visible{outline:2px solid #E3C68C;outline-offset:2px}
.fq{max-width:380px;left:auto}
.fq-x{position:absolute;top:8px;right:8px;width:40px;height:40px;border:0;background:none;color:#B5AFA0;font-size:22px;cursor:pointer;border-radius:50%}
.fq-r{display:grid;gap:8px;margin-top:12px}
.fq-r button{text-align:left;font-family:inherit;font-size:15px;line-height:1.35;color:#EEEADF;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:12px 14px;cursor:pointer;min-height:46px}
.fq-r button:hover{background:rgba(201,162,94,.16);border-color:#C9A25E}
.fq p{margin:6px 0 0;color:#CFC9BB}.fq p a{color:#E3C68C}
@media (max-width:600px){.fq{left:10px;right:10px;bottom:10px;max-width:none;padding:18px 16px 16px}
 .ck{left:10px;right:10px;top:calc(70px + env(safe-area-inset-top));width:auto;max-width:none;padding:14px 16px 8px;max-height:calc(100svh - 82px)}
 .ck h2{font-size:16px;margin-bottom:4px}.ck p{font-size:13.5px;line-height:1.42}.ck-b{margin-top:12px}.ck-b button{min-height:44px}.ck-more{margin:2px auto 0;min-height:40px}}
@media (prefers-reduced-motion:no-preference){.ck,.fq{animation:ckIn .45s cubic-bezier(.23,1,.32,1) both}.ck{animation-name:ckDown}@keyframes ckDown{from{opacity:0;transform:translateY(-14px)}to{opacity:1;transform:none}}
 @keyframes ckIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}}
</style>"""

# O JavaScript corre no fim da página, depois do GOAT (ddlSinal já existe).
JS = """<script>
(function(){
var T=%(txt)s, PRIV=%(priv)s, PRICES=%(prices)s, PHK=%(phk)s, WA='351932666254';
var lang=(document.documentElement.lang||'pt').slice(0,2); if(!T[lang]) lang='en'; var t=T[lang];
var LIVE=/darkdiamondluxury[.]pt$/.test(location.hostname), TEAM=false, DEBUG=/[?&]ddldebug=1/.test(location.search);
try{TEAM=!!localStorage.getItem('ddl_equipa')}catch(e){}
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};

/* ---------- 2) eventos próprios (sem cookies; só quando o site-sinal está ativo) ---------- */
var Q=[], P=location.pathname;
function flush(){ if(!Q.length) return; var e=Q.splice(0,40); if(DEBUG) console.log('[ddl] eventos',JSON.stringify(e));
  try{ window.ddlSinal&&window.ddlSinal({ev:'evs',e:e}); }catch(x){} if(Q.length) flush(); }
window.ddlEv=function(k,d){ Q.push({k:k,p:P,d:d||{}}); if(Q.length>=20) flush(); };
window.__ddlQ=Q;
setInterval(flush,15000);
/* até onde desce: 25/50/75/100 %% */
var depth=0, marks=[25,50,75,100];
function onScroll(){ var h=document.documentElement.scrollHeight-innerHeight; var pc=h<=0?100:Math.round((scrollY/h)*100); if(pc>depth) depth=pc;
  while(marks.length&&depth>=marks[0]){ window.ddlEv('scroll',{d:marks.shift()}); } }
addEventListener('scroll',onScroll,{passive:true}); setTimeout(onScroll,1500);
/* tempo de cada secção no ecrã (metade da secção visível, ou a ocupar metade do ecrã) */
var secs=[], vis=new Map();
function secName(s){ return (s.id||String(s.className||'').split(' ')[0]||'seccao').slice(0,30); }
function tick(){ var now=Date.now(); vis.forEach(function(v,s){ if(v.on&&v.from){ v.ms+=now-v.from; v.from=now; } }); }
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(en){ var now=Date.now(); en.forEach(function(x){ var v=vis.get(x.target); if(!v) return;
    var on=x.isIntersecting&&(x.intersectionRatio>=.5||x.intersectionRect.height>=innerHeight*.5);
    if(on&&!v.on){ v.on=true; v.from=now; } else if(!on&&v.on){ v.ms+=now-v.from; v.on=false; v.from=0; } }); },{threshold:[0,.25,.5,.75,1]});
  setTimeout(function(){ document.querySelectorAll('main section').forEach(function(s){ if(s.parentElement.closest('section')) return; vis.set(s,{ms:0,on:false,from:0}); io.observe(s); }); },300);
  document.addEventListener('visibilitychange',function(){ var now=Date.now(); vis.forEach(function(v){ if(v.on){ if(document.hidden){ v.ms+=now-v.from; v.from=0; } else v.from=now; } }); });
}
/* cliques nos botões importantes */
document.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('a,button,summary'); if(!a) return;
  var h=a.getAttribute('href')||'', b=null, x=null;
  if(h.indexOf('tel:')===0) b='telefone'; else if(h.indexOf('wa.me')>-1) b='whatsapp'; else if(h.indexOf('mailto:')===0) b='email';
  else if(a.closest('.lang')){ b='lingua'; x=a.getAttribute('hreflang'); }
  else if(a.hasAttribute('data-xp')){ b='experiencia_reservar'; x=a.getAttribute('data-xp'); }
  else if(a.closest('.xp-card')){ b='experiencia'; x=(h.split('#')[0].split('/').filter(Boolean).pop()||'').slice(0,30); }
  else if(h.indexOf('#reservar')>-1||a.closest('.nav')&&a.classList.contains('btn')) b='reservar';
  else if(PRICES.some(function(p){return h.indexOf(p)===0})) b='destinos_condicoes';
  else if(a.closest('.dest')&&h) { b='destino'; x=(h.split('#')[0].split('/').filter(Boolean).pop()||'').slice(0,30); }
  else if(a.closest('.faq')&&a.tagName==='SUMMARY') b='faq';
  else if(a.closest('.menu')&&a.tagName==='SUMMARY') b='menu';
  if(b){ var d={b:b}; if(x&&/^[a-z0-9_.-]{1,30}$/i.test(x)) d.x=x; window.ddlEv('clique',d); } },true);
/* campos: só quanto tempo e se mudou; nunca o que se escreveu */
var fIn={};
document.addEventListener('focusin',function(e){ var el=e.target; if(!el.id||!/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)||el.closest('.ck,[data-noev]')) return; fIn[el.id]={t:Date.now(),v:el.value}; });
document.addEventListener('focusout',function(e){ var el=e.target, f=el&&fIn[el.id]; if(!f) return; delete fIn[el.id];
  var ms=Date.now()-f.t; if(ms<300) return; window.ddlEv('campo',{f:el.id.slice(0,30),ms:ms,ch:el.value!==f.v}); });
/* saída da página */
var t0=Date.now(), gone=false;
function leave(){ if(gone) return; gone=true; tick(); vis.forEach(function(v,s){ if(v.ms>=500) window.ddlEv('seccao',{s:secName(s),ms:v.ms}); });
  window.ddlEv('saida',{ms:Date.now()-t0,d:depth}); flush(); }
addEventListener('pagehide',leave);
document.addEventListener('visibilitychange',function(){ if(document.hidden) flush(); });

/* ---------- 1) aviso de cookies ---------- */
var KEY='ddl_consent', C=null;
try{ C=JSON.parse(localStorage.getItem(KEY)||'null'); if(C&&(C.v!==1||Date.now()-C.t>365*864e5)) C=null; }catch(e){ C=null; }
window.ddlConsent=C||{st:false,mk:false};
function store(st,mk,how){ C={v:1,st:!!st,mk:!!mk,t:Date.now()}; window.ddlConsent=C; try{ localStorage.setItem(KEY,JSON.stringify(C)); }catch(e){}
  window.ddlEv('consentimento',{a:how,st:C.st,mk:C.mk}); flush();
  try{ document.dispatchEvent(new CustomEvent('ddl:consent',{detail:C})); }catch(e){}
  if(C.st) ph(); else phOff(); close(); }
var box=document.createElement('section'); box.className='ck'; box.hidden=true; box.setAttribute('role','dialog'); box.setAttribute('aria-labelledby','ckT'); box.setAttribute('aria-describedby','ckP');
box.innerHTML='<h2 id="ckT">'+esc(t.t)+'</h2><p id="ckP">'+esc(t.p)+' <a href="'+PRIV[lang]+'">'+esc(t.priv)+'</a></p>'
 +'<div class="ck-cats" id="ckCats" hidden>'
 +'<div class="ck-cat"><b>'+esc(t.c0)+'</b><small>'+esc(t.c0d)+'</small><span class="sw"><input type="checkbox" checked disabled aria-label="'+esc(t.c0)+' · '+esc(t.always)+'"></span></div>'
 +'<label class="ck-cat"><b>'+esc(t.c1)+'</b><small>'+esc(t.c1d)+'</small><span class="sw"><input type="checkbox" id="ckSt" aria-label="'+esc(t.c1)+'"></span></label>'
 +'<label class="ck-cat"><b>'+esc(t.c2)+'</b><small>'+esc(t.c2d)+'</small><span class="sw"><input type="checkbox" id="ckMk" aria-label="'+esc(t.c2)+'"></span></label>'
 +'<button type="button" class="ck-save" id="ckSave">'+esc(t.save)+'</button></div>'
 +'<div class="ck-b" id="ckB"><button type="button" class="ck-no" id="ckNo">'+esc(t.no)+'</button><button type="button" class="ck-yes" id="ckYes">'+esc(t.yes)+'</button></div>'
 +'<button type="button" class="ck-more" id="ckMore" aria-expanded="false" aria-controls="ckCats">'+esc(t.more)+'</button>';
function $(id){ return document.getElementById(id); }
function open(full){ if(!box.isConnected) document.body.appendChild(box); box.hidden=false;
  $('ckSt').checked=!!(C&&C.st); $('ckMk').checked=!!(C&&C.mk); showCats(!!full); }
function showCats(on){ $('ckCats').hidden=!on; $('ckMore').hidden=on; $('ckMore').setAttribute('aria-expanded',on); if(on) $('ckSt').focus(); }
function close(){ box.hidden=true; }
box.addEventListener('click',function(e){ var id=e.target.id;
  if(id==='ckYes') store(true,true,'tudo'); else if(id==='ckNo') store(false,false,'nada');
  else if(id==='ckMore') showCats(true); else if(id==='ckSave') store($('ckSt').checked,$('ckMk').checked,'escolha'); });
document.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('[data-ddl-cookies]'); if(a){ e.preventDefault(); open(true); } });
if(!C) setTimeout(function(){ open(false); },600);

/* ---------- 3) PostHog EU, só com estatística aceite ---------- */
function ph(){ if(!PHK||(!LIVE&&!DEBUG)||TEAM||(navigator.webdriver&&!DEBUG)) { if(DEBUG) console.log('[ddl] posthog não carrega aqui'); return; }
  if(window.posthog&&window.posthog.__loaded){ try{ posthog.opt_in_capturing(); posthog.startSessionRecording&&posthog.startSessionRecording(); }catch(e){} return; }
  !function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset get_distinct_id startSessionRecording stopSessionRecording".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
  posthog.init(PHK,{api_host:'https://eu.i.posthog.com',ui_host:'https://eu.posthog.com',person_profiles:'identified_only',
    persistence:'localStorage+cookie',capture_pageview:true,capture_pageleave:true,enable_heatmaps:true,disable_surveys:true,
    mask_all_element_attributes:false,mask_personal_data_properties:true,
    session_recording:{maskAllInputs:true,maskTextSelector:'.sp-sum, #spL7, .sp-fields, #spBillWrap, [data-ph-mask]'},
    loaded:function(p){ try{ var sid=sessionStorage.getItem('ddl_sid'); if(sid) p.register({ddl_sid:sid}); }catch(e){} }});
}
function phOff(){ try{ if(window.posthog&&posthog.opt_out_capturing){ posthog.opt_out_capturing(); posthog.reset&&posthog.reset(); } }catch(e){}
  try{ Object.keys(localStorage).forEach(function(k){ if(/^ph_/.test(k)) localStorage.removeItem(k); });
    document.cookie.split(';').forEach(function(c){ var n=c.split('=')[0].trim(); if(/^ph_/.test(n)) document.cookie=n+'=;Max-Age=0;path=/;domain=.'+location.hostname.replace(/^www[.]/,''); }); }catch(e){} }
if(C&&C.st) ph();

/* ---------- 4) "O que faltou?" a quem vai sair sem reservar ---------- */
var asked=false; try{ asked=!!sessionStorage.getItem('ddl_faltou'); }catch(e){}
function done(){ try{ return !!sessionStorage.getItem('ddl_feito'); }catch(e){ return false; } }
var _sig=window.ddlSinal; window.ddlSinal=function(b){ if(b&&b.ev==='feito'){ try{ sessionStorage.setItem('ddl_feito','1'); }catch(e){} } return _sig&&_sig(b); };
var start=Date.now(); try{ var s0=+sessionStorage.getItem('ddl_t0'); if(s0) start=s0; else sessionStorage.setItem('ddl_t0',String(start)); }catch(e){}
function ask(why){ if(asked||done()||document.querySelector('.sp-step[data-s="7"].on')||!box.hidden&&box.isConnected||Date.now()-start<20000) return; if(!LIVE&&!DEBUG) return;
  asked=true; try{ sessionStorage.setItem('ddl_faltou','1'); }catch(e){}
  var f=document.createElement('section'); f.className='fq'; f.setAttribute('role','dialog'); f.setAttribute('aria-labelledby','fqT');
  f.innerHTML='<button type="button" class="fq-x" aria-label="'+esc(t.close)+'">×</button><h2 id="fqT">'+esc(t.q)+'</h2><div class="fq-r">'
    +t.r.map(function(r){ return '<button type="button" data-r="'+r[0]+'">'+esc(r[1])+'</button>'; }).join('')+'</div>';
  document.body.appendChild(f); var first=f.querySelector('[data-r]'); if(first) first.focus({preventScroll:true});
  window.ddlEv('faltou',{r:'mostrada',w:why});
  f.addEventListener('click',function(e){ if(e.target.classList.contains('fq-x')){ window.ddlEv('faltou',{r:'fechou'}); flush(); f.remove(); return; }
    var b=e.target.closest('[data-r]'); if(!b) return; var r=b.getAttribute('data-r'); window.ddlEv('faltou',{r:r}); flush();
    f.innerHTML='<button type="button" class="fq-x" aria-label="'+esc(t.close)+'">×</button><h2 id="fqT" tabindex="-1">'+esc(t.thanks)+'</h2>'
      +(r==='falar'?'<p><a href="https://wa.me/'+WA+'" target="_blank" rel="noopener">'+esc(t.wa)+'</a></p>':'');
    f.querySelector('#fqT').focus({preventScroll:true}); if(r!=='falar') setTimeout(function(){ f.remove(); },3500); });
  f.addEventListener('keydown',function(e){ if(e.key==='Escape'){ window.ddlEv('faltou',{r:'fechou'}); f.remove(); } }); }
/* computador: o rato sai pelo topo da janela; telemóvel: sobe depressa depois de ter descido bastante */
document.addEventListener('mouseout',function(e){ if(!e.relatedTarget&&e.clientY<=0) ask('topo'); });
var ly=scrollY, lt=Date.now();
addEventListener('scroll',function(){ var now=Date.now(), dy=scrollY-ly, dt=now-lt; if(dt>80){ if(window.ddlIsMobile&&ddlIsMobile()&&dy<-900*dt/1000&&depth>=40) ask('subiu'); ly=scrollY; lt=now; } },{passive:true});
})();
</script>"""


def data_block():
    return CSS + JS % dict(txt=json.dumps(TXT, ensure_ascii=False), priv=json.dumps(PRIV), prices=json.dumps(PRICES), phk=json.dumps(POSTHOG_KEY))
