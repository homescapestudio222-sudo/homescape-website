{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const hd=$('header');$('#mb')?.addEventListener('click',()=>{const o=hd.classList.toggle('open');$('#mb').setAttribute('aria-expanded',o)});
// lightbox
const d=$('#lb'),di=$('#lbi'),dc=$('#lbc');
document.addEventListener('click',e=>{const f=e.target.closest('figure[data-src]');if(!f||!d)return;di.src=f.dataset.src;di.alt=f.dataset.cap||'';dc.textContent=f.dataset.cap||'';d.showModal()});
$('#lbx')?.addEventListener('click',()=>d.close());d?.addEventListener('click',e=>{if(e.target===d)d.close()});
// filters
$$('.chips button').forEach(b=>b.addEventListener('click',()=>{const r=b.dataset.r;$$('.chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.gal figure').forEach(f=>f.hidden=!(r==='all'||f.dataset.room===r))}));
// only one video plays at a time
$$('video').forEach(v=>v.addEventListener('play',()=>$$('video').forEach(o=>{if(o!==v)o.pause()})));
// WhatsApp lead forms
$$('form.lead').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const g=n=>(f.elements[n]?.value||'').trim();
const t=`Hi Home Scape, I want a FREE site visit & 3D design.\nName: ${g('name')}\nPhone: ${g('phone')}\nHome: ${g('type')} ${g('bhk')}\nArea: ${g('area')}`;
try{const b=new URLSearchParams({name:g('name'),phone:g('phone'),type:g('type'),bhk:g('bhk'),area:g('area'),page:location.pathname});const L='https://script.google.com/macros/s/AKfycbyas2Tu7lKXMBNMiR489OogTQaM6VZExTQjqi5HsST7SXv_tIJGsKH_kJvAQYjgcw6Z/exec';if(!(navigator.sendBeacon&&navigator.sendBeacon(L,b)))fetch(L,{method:'POST',mode:'no-cors',body:b,keepalive:true})}catch(_){}
const go=()=>{location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(t)};
if(window.gtag){let d=0;const once=()=>{if(!d){d=1;go()}};gtag('event','generate_lead',{form:'site_visit',area:g('area'),event_callback:once,transport_type:'beacon'});setTimeout(once,800)}else go()}));
// Google Analytics: call & WhatsApp clicks
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a||!window.gtag)return;const h=a.getAttribute('href')||'';
if(h.startsWith('tel:'))gtag('event','phone_click',{link_url:h,page:location.pathname,transport_type:'beacon'});
else if(h.includes('wa.me/'))gtag('event','whatsapp_click',{link_url:'wa.me',page:location.pathname,transport_type:'beacon'})},true);
// hero slideshow
const sl=$$('.slides img');if(sl.length>1&&!matchMedia('(prefers-reduced-motion:reduce)').matches){let k=0;sl[0].classList.add('on');setInterval(()=>{sl[k].classList.remove('on');k=(k+1)%sl.length;sl[k].classList.add('on')},5000)}else if(sl[0])sl[0].classList.add('on');
}
// ===== motion =====
(()=>{const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;const $$=s=>[...document.querySelectorAll(s)];
const hd=document.querySelector('header');const onS=()=>hd&&hd.classList.toggle('scrolled',scrollY>30);addEventListener('scroll',onS,{passive:true});onS();
if(rm)return;document.documentElement.classList.add('js');
const h1=document.querySelector('.hero h1');if(h1){let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const s=document.createElement('span');s.className='w';s.style.animationDelay=(.15+i++*.09)+'s';s.textContent=t;f.append(s)});c.replaceWith(f)}else if(c.nodeType===1)walk(c)})};walk(h1)}
const sel='.hl-mosaic figure,.hl-usp>div,.hl-card,.hl-room,.hl-steps>div,.hl-ocard,.hl-fest,.hl-h,.hl-book .wrap>div,.o-usp>div,.o-steps>*,.o-card,.band .head,.rooms>a,.pgrid>a,.gal figure,.svc article,.why>div,.vids>*,.faq details,.split>*,.strip>div,.steps>*,.revs>*,.ep-i,.ep-head';
$$(sel).forEach(e=>{if(e.closest('.hero'))return;e.classList.add('reveal');const k=[...e.parentElement.children].indexOf(e)%6;e.style.transitionDelay=(k*.08)+'s'});
const cnt=e=>{const to=parseFloat(e.dataset.count),dec=+(e.dataset.dec||0);if(!to){e.textContent=to.toFixed(dec);return}const t0=performance.now(),d=1400;const st=n=>{const p=Math.min(1,(n-t0)/d),v=to*(1-Math.pow(1-p,3));e.textContent=v.toFixed(dec);if(p<1)requestAnimationFrame(st)};requestAnimationFrame(st)};
const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');x.target.querySelectorAll('[data-count]').forEach(cnt);io.unobserve(x.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
$$('.reveal').forEach(e=>io.observe(e));
})();
// cost calculator
document.querySelectorAll('.calc').forEach(c=>{const R=JSON.parse(c.dataset.rates),st={size:'2BHK',finish:'Basic'},out=c.querySelector('.c-val'),wa=c.querySelector('.c-wa');
const txt=()=>{const r=(R[st.size]||{})[st.finish];if(!r)return'Custom quote';return r[1]?`₹${r[0]} – ${r[1]} Lakh`:`₹${r[0]} Lakh +`};
const upd=()=>{const t=txt();out.textContent=t;out.animate&&out.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:350,easing:'ease-out'});
wa.href='https://wa.me/'+c.dataset.wa+'?text='+encodeURIComponent(`Hi Home Scape, I used your cost calculator.\nHome: ${st.size}\nFinish: ${st.finish}\nEstimate shown: ${t}\nPlease share my exact quote and book a FREE site visit.`)};
c.querySelectorAll('.c-opts').forEach(g=>g.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));st[g.dataset.k]=b.dataset.v;upd()}));upd()});
// 3D album filter + timeline line
(function(){const c=document.querySelector('.chips3d');if(c){const figs=[...document.querySelectorAll('.d3g figure')];c.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;c.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;figs.forEach((g,i)=>{const show=f==='*'||g.dataset.g===f;g.classList.toggle('hide',!show);if(show){g.classList.remove('pop');void g.offsetWidth;g.style.animationDelay=Math.min(i%12,11)*35+'ms';g.classList.add('pop')}})})}
const tl=document.querySelector('.tl');if(tl&&'IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){tl.classList.add('in');io.disconnect()}}),{threshold:.3});io.observe(tl)}else if(tl)tl.classList.add('in')})();
