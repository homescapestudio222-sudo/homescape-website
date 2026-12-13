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
location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(t)}));
// hero slideshow
const sl=$$('.slides img');if(sl.length>1&&!matchMedia('(prefers-reduced-motion:reduce)').matches){let k=0;sl[0].classList.add('on');setInterval(()=>{sl[k].classList.remove('on');k=(k+1)%sl.length;sl[k].classList.add('on')},5000)}else if(sl[0])sl[0].classList.add('on');
}
