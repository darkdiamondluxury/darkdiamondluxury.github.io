# Página "Avaliar" (D10): o cliente deixa estrelas + nome + comentário, sem login.
# Tudo entra "por aprovar" (função submit_review); o site só mostra as aprovadas (função get_reviews).
import json

PT = {
    'title': 'Avaliar a viagem', 'crumb': 'Avaliar',
    'h1': 'Como correu a sua viagem?',
    'lead': 'A sua opinião ajuda outros clientes a escolher e ajuda-nos a melhorar. Demora um minuto.',
    'h': 'A sua avaliação', 'stars_q': 'Quantas estrelas?', 'star': 'estrela', 'stars': 'estrelas',
    'name': 'O seu nome', 'comment': 'O que achou? (opcional)', 'send': 'Enviar avaliação',
    'err_stars': 'Escolha de 1 a 5 estrelas.', 'err_name': 'Escreva o seu nome.', 'err_net': 'Não foi possível enviar. Tente outra vez daqui a pouco.',
    'ok': 'Obrigado. A sua avaliação foi recebida e aparece aqui depois de aprovada.',
    'list_h': 'O que dizem os clientes', 'empty': 'Ainda não há avaliações publicadas.',
    'note': 'As avaliações são moderadas para remover spam e conteúdo impróprio.',
    'privacy': 'Publicamos o nome como o escrever, as estrelas e o comentário. Não pedimos email nem telefone.',
}
EN = {
    'title': 'Review your trip', 'crumb': 'Review',
    'h1': 'How was your trip?',
    'lead': 'Your opinion helps other travellers choose and helps us improve. It takes a minute.',
    'h': 'Your review', 'stars_q': 'How many stars?', 'star': 'star', 'stars': 'stars',
    'name': 'Your name', 'comment': 'What did you think? (optional)', 'send': 'Send review',
    'err_stars': 'Choose from 1 to 5 stars.', 'err_name': 'Write your name.', 'err_net': 'We could not send it. Please try again in a moment.',
    'ok': 'Thank you. Your review has been received and will appear here once approved.',
    'list_h': 'What our clients say', 'empty': 'No reviews published yet.',
    'note': 'Reviews are moderated to remove spam and inappropriate content.',
    'privacy': 'We publish your name as you write it, the stars and the comment. We do not ask for email or phone.',
}
ES = {
    'title': 'Valorar el viaje', 'crumb': 'Valorar',
    'h1': '¿Qué tal fue su viaje?',
    'lead': 'Su opinión ayuda a otros viajeros a elegir y nos ayuda a mejorar. Es un minuto.',
    'h': 'Su valoración', 'stars_q': '¿Cuántas estrellas?', 'star': 'estrella', 'stars': 'estrellas',
    'name': 'Su nombre', 'comment': '¿Qué le pareció? (opcional)', 'send': 'Enviar valoración',
    'err_stars': 'Elija de 1 a 5 estrellas.', 'err_name': 'Escriba su nombre.', 'err_net': 'No se pudo enviar. Inténtelo de nuevo en un momento.',
    'ok': 'Gracias. Hemos recibido su valoración y aparecerá aquí una vez aprobada.',
    'list_h': 'Lo que dicen los clientes', 'empty': 'Aún no hay valoraciones publicadas.',
    'note': 'Las valoraciones se moderan para eliminar spam y contenido inapropiado.',
    'privacy': 'Publicamos el nombre tal como lo escriba, las estrellas y el comentario. No pedimos email ni teléfono.',
}
FR = {
    'title': 'Donner votre avis', 'crumb': 'Avis',
    'h1': 'Comment s’est passé votre trajet ?',
    'lead': 'Votre avis aide d’autres voyageurs à choisir et nous aide à progresser. Cela prend une minute.',
    'h': 'Votre avis', 'stars_q': 'Combien d’étoiles ?', 'star': 'étoile', 'stars': 'étoiles',
    'name': 'Votre nom', 'comment': 'Qu’en avez-vous pensé ? (facultatif)', 'send': 'Envoyer l’avis',
    'err_stars': 'Choisissez de 1 à 5 étoiles.', 'err_name': 'Écrivez votre nom.', 'err_net': 'L’envoi a échoué. Réessayez dans un instant.',
    'ok': 'Merci. Votre avis a bien été reçu et apparaîtra ici après validation.',
    'list_h': 'Ce que disent nos clients', 'empty': 'Aucun avis publié pour le moment.',
    'note': 'Les avis sont modérés pour retirer le spam et les contenus inappropriés.',
    'privacy': 'Nous publions votre nom tel que vous l’écrivez, les étoiles et le commentaire. Ni email ni téléphone.',
}
T = {'pt': PT, 'en': EN, 'es': ES, 'fr': FR}


def page_data(lang):
    t = T[lang]
    return dict(title=f"{t['title']} · Dark Diamond Luxury", desc=t['lead'], crumb=t['crumb'], h1=t['h1'], lead=t['lead'],
                blocks=[dict(type='reviews')])


def reviews_html(lang, rpc_base, key, esc):
    t = T[lang]
    star_btns = ''.join(
        f'<button type="button" data-g="stars" data-v="{n}" aria-pressed="false" aria-label="{n} {t["star"] if n == 1 else t["stars"]}">★</button>'
        for n in range(1, 6))
    js_t = {k: t[k] for k in ('err_stars', 'err_name', 'err_net', 'ok', 'empty')}
    return f'''<section class="ctab pf-sec" id="avaliar"><div class="wrap pf-wrap">
<div><h2 class="display">{t['h']}</h2><p>{t['privacy']}</p></div>
<form class="pf" id="rv" novalidate>
  <p class="pf-q" id="rvq">{t['stars_q']}</p><div class="rv-pick" role="group" aria-labelledby="rvq">{star_btns}</div>
  <div class="pf-fields">
    <label class="wide"><span>{t['name']}</span><input id="rvName" autocomplete="name" maxlength="80" required></label>
    <label class="wide"><span>{t['comment']}</span><textarea id="rvText" maxlength="1500" rows="4"></textarea></label>
  </div>
  <div class="hp" aria-hidden="true" style="position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden"><label for="rvWeb">Website</label><input id="rvWeb" name="website" type="text" tabindex="-1" autocomplete="off"></div>
  <p class="pf-err" id="rvErr" role="alert"></p>
  <div class="actions"><button class="btn dark" type="submit" id="rvSend">{t['send']}</button></div>
</form>
</div></section>
<section class="sec"><div class="wrap split"><h2 class="display">{t['list_h']}</h2><div class="body">
<div class="rv-list" id="rvList" aria-live="polite"></div>
<p class="muted">{t['note']}</p>
</div></div></section>
<script>
(()=>{{const T={json.dumps(js_t, ensure_ascii=False)},U={json.dumps(rpc_base)},K={json.dumps(key)},L={json.dumps(lang)};
const H={{'apikey':K,'Authorization':'Bearer '+K,'Content-Type':'application/json'}};
const f=document.getElementById('rv'),err=document.getElementById('rvErr'),send=document.getElementById('rvSend'),list=document.getElementById('rvList');
let stars=0;
const sb=[...f.querySelectorAll('[data-g="stars"]')],paint=n=>sb.forEach(x=>x.classList.toggle('on',+x.dataset.v<=n));
f.addEventListener('click',e=>{{const b=e.target.closest('[data-g="stars"]');if(!b)return;stars=+b.dataset.v;
  sb.forEach(x=>x.setAttribute('aria-pressed',x===b));paint(stars);}});
sb.forEach(x=>{{x.addEventListener('mouseenter',()=>paint(+x.dataset.v));x.addEventListener('mouseleave',()=>paint(stars));}});
f.addEventListener('submit',async e=>{{e.preventDefault();err.textContent='';
  const name=document.getElementById('rvName').value.trim(),comment=document.getElementById('rvText').value.trim();
  if(!stars){{err.textContent=T.err_stars;return}} if(!name){{err.textContent=T.err_name;return}}
  send.disabled=true;
  try{{const r=await fetch(U+'submit_review',{{method:'POST',headers:H,body:JSON.stringify({{p:{{rating:String(stars),name,comment,lang:L,website:document.getElementById('rvWeb').value}}}})}});
    if(!r.ok){{let m=T.err_net;try{{const j=await r.json();if(j&&j.message&&r.status<500)m=j.message}}catch(_){{}}throw new Error(m)}}
    f.innerHTML='<p class="rv-ok">'+T.ok+'</p>';
  }}catch(x){{err.textContent=x.message||T.err_net;send.disabled=false}}}});
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
const fmt=new Intl.DateTimeFormat(L==='en'?'en-GB':L,{{month:'long',year:'numeric'}});
fetch(U+'get_reviews',{{method:'POST',headers:H,body:'{{}}'}}).then(r=>r.ok?r.json():[]).then(rows=>{{
  if(!rows.length){{list.innerHTML='<p>'+T.empty+'</p>';return}}
  list.innerHTML=rows.map(r=>'<figure class="rv"><p class="rv-s" aria-label="'+r.rating+'/5">'+'★'.repeat(r.rating)+'<span>'+'★'.repeat(5-r.rating)+'</span></p>'
    +(r.comment?'<blockquote>'+esc(r.comment)+'</blockquote>':'')
    +'<figcaption>'+esc(r.name)+' · '+fmt.format(new Date(r.month))+'</figcaption></figure>').join('');
}}).catch(()=>{{list.innerHTML='<p>'+T.empty+'</p>'}});
}})();
</script>'''


def home_html(lang, rpc_base, key):
    """Secção da página inicial: as aprovadas mais recentes. Fica escondida enquanto não houver nenhuma."""
    from chrome import url
    t = T[lang]
    more_btn = {'pt': 'Mais avaliações', 'en': 'More reviews', 'es': 'Más valoraciones', 'fr': "Plus d'avis"}[lang]  # só no telemóvel: 2 à vista, o resto a pedido
    more = {'pt': 'Ver todas e deixar a sua', 'en': 'See all and leave yours', 'es': 'Ver todas y dejar la suya', 'fr': 'Tout voir et laisser le vôtre'}[lang]
    return f'''<section class="revs" id="avaliacoes" aria-labelledby="rv-h" hidden>
    <div class="revs-in">
      <h2 class="display" id="rv-h">{t['list_h']}</h2>
      <div class="revs-list" id="revsList"></div>
      <button type="button" class="btn revs-more" id="revsMore" hidden>{more_btn}</button>
      <p class="revs-note">{t['note']} <a href="{url('reviews', lang)}">{more}</a></p>
    </div>
  </section>
  <script>
  (()=>{{const U={json.dumps(rpc_base)},K={json.dumps(key)},L={json.dumps(lang)};
  const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]);
  const fmt=new Intl.DateTimeFormat(L==='en'?'en-GB':L,{{month:'long',year:'numeric'}});
  fetch(U+'get_reviews',{{method:'POST',headers:{{'apikey':K,'Authorization':'Bearer '+K,'Content-Type':'application/json'}},body:'{{}}'}})
   .then(r=>r.ok?r.json():[]).then(rows=>{{rows=rows.filter(r=>r.comment).slice(0,6);if(!rows.length)return;
    document.getElementById('revsList').innerHTML=rows.map(r=>'<figure class="rev"><p class="rev-s" aria-label="'+r.rating+'/5">'+'★'.repeat(r.rating)+'<span>'+'★'.repeat(5-r.rating)+'</span></p><blockquote>'+esc(r.comment)+'</blockquote><figcaption>'+esc(r.name)+' · '+fmt.format(new Date(r.month))+'</figcaption></figure>').join('');
    const mb=document.getElementById('revsMore');if(rows.length>2){{mb.hidden=false;mb.addEventListener('click',()=>{{document.getElementById('revsList').classList.add('all');}});}}
    document.getElementById('avaliacoes').hidden=false;}}).catch(()=>{{}});
  }})();
  </script>'''
