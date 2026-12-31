#!/usr/bin/env python3
"""Builds the Home Scape Interiors site from data.json. Run: python3 build.py"""
import json, html, os
_dir = os.path.dirname(os.path.abspath(__file__))
D = {}
for _n in ['settings','photos','videos','designs','reviews']:
    D.update(json.load(open(os.path.join(_dir,'content',_n+'.json'))))
E = html.escape
PH, WA = D['phone'], D['phone_raw']
SITE = 'https://homescapeinteriors.in/'
WALINK = f"https://wa.me/{WA}?text=" + "Hi%20Home%20Scape%2C%20I%20want%20a%20free%20site%20visit%20and%203D%20design"

ROOMS = [
 dict(k='living', slug='living-room-interiors', name='Living room', nav='Living room & TV unit', img='living-foyer',
  h1='Living room interior design in Bangalore', kn='ಲಿವಿಂಗ್ ರೂಮ್ ಇಂಟೀರಿಯರ್',
  intro='The living room is the first thing guests see. We plan the TV wall, false ceiling, lighting, foyer storage and wall finishes together, so the whole room looks finished – not pieced together.',
  items=['TV units and back-lit TV walls','False ceiling with cove and profile lights','Wall panelling, wallpaper and feature walls','Foyer shoe racks and crockery units','Partitions and display shelves'],
  faq=[('How much does a living room interior cost?','It depends on the size of the room and the items you choose – TV unit, ceiling, panelling, lighting. After a free site visit we give an item-wise quotation so you see the cost of each item.'),('Can you do only the TV unit?','Yes. You can start with one item and add the rest later.')]),
 dict(k='kitchen', slug='modular-kitchen-bangalore', name='Modular kitchen', nav='Modular kitchen', img='modular-kitchen',
  h1='Modular kitchen designers in Bangalore', kn='ಮಾಡ್ಯುಲರ್ ಕಿಚನ್',
  intro='We design kitchens around how you cook – where the stove, sink and fridge go, how much storage you need, and what is easy to clean. L-shaped, U-shaped, parallel and straight kitchens for apartments and independent houses.',
  items=['L, U, parallel and straight layouts','Handle-less drawers and soft-close fittings','Tall units, pantry pull-outs and corner solutions','Glass and tinted-glass upper shutters','Chimney, hob and profile lighting work'],
  faq=[('Which material is best for a modular kitchen?','We explain the options – plywood grades, laminate, acrylic and other finishes – with their prices in the quotation, so you choose what fits your budget.'),('Do you do kitchens for independent houses?','Yes – apartments, independent houses and villas.')]),
 dict(k='bedroom', slug='bedroom-wardrobe-design', name='Bedroom & wardrobes', nav='Bedroom & wardrobes', img='bedroom-false-ceiling',
  h1='Bedroom and wardrobe design in Bangalore', kn='ಬೆಡ್‌ರೂಮ್ & ವಾರ್ಡ್ರೋಬ್',
  intro='Wardrobes made to the exact size of your wall, with lofts up to the ceiling. Master bedrooms, kids rooms and guest rooms – with beds, dressing units, study tables and ceiling designs.',
  items=['Sliding and hinged wardrobes with lofts','Storage beds and headboard panels','Dressing units with lit mirrors','Kids room wardrobes and study tables','Bedroom false ceilings and lighting'],
  faq=[('Sliding or hinged wardrobe – which is better?','Sliding saves space in smaller rooms; hinged gives full access inside. We suggest the right one after seeing your room.'),('Can you design a kids room?','Yes – playful wardrobes, study tables and safe, rounded details.')]),
 dict(k='pooja', slug='pooja-unit-design', name='Pooja unit', nav='Pooja unit & pooja room', img='pooja-unit-backlit',
  h1='Pooja unit and pooja room design in Bangalore', kn='ಪೂಜಾ ಯೂನಿಟ್ / ದೇವರ ಮನೆ',
  intro='A calm, beautiful place for daily prayer. Wall-mounted pooja units for apartments and full pooja rooms for independent houses – with glass doors, back-lit panels, marble and soft lighting.',
  items=['Wall-mounted pooja units for flats','Pooja rooms with glass or carved doors','Back-lit marble and stone panels','Bell, diya and storage drawers','Warm, soft lighting'],
  faq=[('Can a pooja unit fit in a small flat?','Yes – a wall-mounted unit needs very little space and can be placed in the living or dining area.'),('Do you follow Vastu?','Tell us your preferences at the site visit and we plan the direction and placement with you.')]),
 dict(k='bath', slug='bathroom-utility-interiors', name='Bathroom & utility', nav='Bathroom & utility', img='bathroom-vanity',
  h1='Bathroom vanity and utility area interiors', kn='ಬಾತ್‌ರೂಮ್ & ಯುಟಿಲಿಟಿ',
  intro='Small spaces that get used every day. Vanity units with LED mirrors, wash-area counters, utility storage and wall tiles – planned so they stay neat and easy to clean.',
  items=['Vanity units with LED mirrors','Utility counters with granite tops','Washing machine and storage units','Designer wall tiles','Balcony and wash-area storage'],
  faq=[('Do you use water-resistant materials?','Yes – for bathrooms and utility areas we use materials suited to wet areas, explained in the quotation.')]),
]
RMAP = {r['k']: r for r in ROOMS}

def head(title, desc, path, img='og'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0CDBS3CDVG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-0CDBS3CDVG');</script><script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','4613715742244913');fbq('track','PageView');document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';if(/wa\.me|whatsapp|^tel:/i.test(h))fbq('track','Contact');}},true);document.addEventListener('submit',function(){{fbq('track','Lead');}},true);</script><noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=4613715742244913&ev=PageView&noscript=1"/></noscript>
<title>{E(title)}</title>
<meta name="claude:search" content="Multi-page website for Home Scape Interiors, an interior design studio in Bangalore. Pages for completed project photos, videos, 3D designs, services, client reviews and rooms such as kitchen, bedroom and pooja unit, with a free site visit enquiry form that opens WhatsApp. Clean white layout with big photos and the brand's coral, blue and gold.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{'' if path=='index.html' else path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}img/{img}.jpg"><meta property="og:type" content="website">
<link rel="icon" href="img/icon.png">
<link rel="artifact-thumbnail" href="img/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Noto+Serif:ital,wght@0,400;0,500;1,400&family=Noto+Sans+Kannada:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v=20261221a">
'''

def schema():
    s = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"Home Scape Interiors","description":"Interior designers in Yelahanka and Bangalore – modular kitchens, wardrobes, full home interiors with free 3D design. With EPIC Architect Design Studio.","priceRange":"₹₹",
      "alternateName":["Homescape Interiors","Homescape Interior Bangalore","ಹೋಮ್ ಸ್ಕೇಪ್ ಇಂಟೀರಿಯರ್ಸ್"],
      "url":SITE,"logo":SITE+"img/logo.png","image":SITE+"img/og.jpg","telephone":"+91-"+WA[2:],
      "address":{"@type":"PostalAddress","streetAddress":"4th Cross Main, Kogilu Main Road, Near Sangita Mobiles, Kogilu","addressLocality":"Yelahanka, Bengaluru","addressRegion":"Karnataka","postalCode":"560064","addressCountry":"IN"},
      "areaServed":[{"@type":"Place","name":n} for n in ["Yelahanka","Yelahanka New Town","Kogilu","Jakkur","Hebbal","Thanisandra","Vidyaranyapura","Bagalur","Sahakara Nagar","Devanahalli","North Bangalore","Kalyan Nagar","Whitefield","Vijayanagar","Attiguppe","Jayanagar","Electronic City","South Bangalore","East Bangalore","West Bangalore"]]+[{"@type":"City","name":"Bengaluru"}],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":str(D["google_rating"]),"reviewCount":str(D["google_count"]),"bestRating":"5"},
      "geo":{"@type":"GeoCoordinates","latitude":13.1042022,"longitude":77.6162741},
      "hasMap":"https://www.google.com/maps?cid=1378356161994664532",
      "sameAs":["https://www.instagram.com/"+D['instagram']+"/"]+([D['facebook']] if D.get('facebook') else [])+([D['youtube']] if D.get('youtube') else [])}
    return '<script type="application/ld+json">'+json.dumps(s,ensure_ascii=False)+'</script>\n'

# ---------- FESTIVE THEME: New Year + Sankranti (auto-hides after 16 Jan 2027) ----------
_toran_svg=('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="34" viewBox="0 0 64 34">'
 '<path d="M0 4 Q32 14 64 4" stroke="#7a9a3a" stroke-width="2" fill="none"/>'
 '<g><circle cx="10" cy="9" r="5.5" fill="#f59e0b"/><circle cx="10" cy="9" r="2.4" fill="#ea7a0c"/>'
 '<circle cx="32" cy="12" r="5.5" fill="#fbbf24"/><circle cx="32" cy="12" r="2.4" fill="#f59e0b"/>'
 '<circle cx="54" cy="9" r="5.5" fill="#f59e0b"/><circle cx="54" cy="9" r="2.4" fill="#ea7a0c"/></g>'
 '<path d="M21 11 q2 12 0 21 q-5-9 0-21z" fill="#4d7c2a"/><path d="M43 11 q2 12 0 21 q-5-9 0-21z" fill="#5b8f30"/></svg>')
import urllib.parse as _u
_toran='data:image/svg+xml,'+_u.quote(_toran_svg)
_kite=('<svg viewBox="0 0 60 110" aria-hidden="true"><path d="M30 2 L56 38 L30 74 L4 38Z" fill="{c1}"/><path d="M30 2 L30 74 M4 38 L56 38" stroke="#fff" stroke-width="1.6" opacity=".8"/>'
 '<path d="M30 2 L56 38 L30 38Z" fill="{c2}"/><path d="M30 74 q-8 10 0 18 q8 8 0 16" stroke="#8a5a2b" stroke-width="1.4" fill="none"/>'
 '<path d="M24 86 l6 3 l-6 3z M36 98 l-6 3 l6 3z" fill="{c2}"/></svg>')
FEST=f'''<style>
.fx-toran{{height:30px;background:url("{_toran}") repeat-x left top/64px 34px;position:relative;z-index:61;pointer-events:none}}
.fx-rib{{background:linear-gradient(90deg,#fff7e6,#fdf2d0 40%,#eef6e4);color:#5a3b17;font:600 13px/1.35 "Plus Jakarta Sans",Inter,sans-serif;text-align:center;padding:7px 12px 8px;border-bottom:1px solid #f2e2b8}}
.fx-rib b{{color:#b45309}} .fx-rib a{{color:#3f6212;text-decoration:underline;margin-left:6px}} .fx-rib .kn{{font-family:"Noto Sans Kannada",sans-serif}}
.fx-rib .fx-cd{{display:inline-block;background:#fff;border:1px solid #f1d9a6;border-radius:20px;padding:1px 9px;margin-left:6px;font-variant-numeric:tabular-nums;color:#7c2d12}}
.fx-kite{{position:absolute;z-index:59;pointer-events:none;width:44px;opacity:.92;animation:fxsway 5s ease-in-out infinite;transform-origin:50% 0}}
.fx-kite.k1{{top:200px;left:47%}} .fx-kite.k2{{top:300px;left:53%;width:32px;animation-duration:6.5s;animation-delay:-2s}}
@keyframes fxsway{{0%,100%{{transform:rotate(-8deg) translateY(0)}}50%{{transform:rotate(7deg) translateY(10px)}}}}
@media(max-width:900px){{.fx-kite.k2{{display:none}}.fx-kite.k1{{width:34px;top:240px;left:auto;right:7%}}.fx-rib{{font-size:12px}}}}
@media(prefers-reduced-motion:reduce){{.fx-kite{{animation:none}}}}
#fx-cf{{position:fixed;inset:0;z-index:9999;pointer-events:none}}
.fx-off .fx-toran,.fx-off .fx-rib,.fx-off .fx-kite{{display:none!important}}
</style>
<div class="fx-toran" aria-hidden="true"></div>
<div class="fx-rib">🪁 <b>Happy New Year 2027</b> · <span class="kn">ಸಂಕ್ರಾಂತಿ ಹಬ್ಬದ ಶುಭಾಶಯಗಳು</span> · Up to 10% OFF till Sankranti (15 Jan)<span class="fx-cd" id="fx-cd"></span><a href="offer.html">See offer →</a></div>
<span class="fx-kite k1">{_kite.format(c1="#f97316",c2="#facc15")}</span><span class="fx-kite k2">{_kite.format(c1="#16a34a",c2="#ec4899")}</span>
<script>(function(){{var end=new Date("2027-01-15T23:59:59+05:30").getTime(),now=Date.now();
if(now>end+86400000){{document.documentElement.classList.add("fx-off");return}}
var el=document.getElementById("fx-cd");function t(){{var s=Math.max(0,end-Date.now())/1000,d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);if(el)el.textContent=d>0?(d+"d "+h+"h left"):(h+"h "+m+"m left")}}t();setInterval(t,60000);
var seen=false;try{{seen=sessionStorage.getItem("fxcf")}}catch(e){{}}
if(seen||matchMedia("(prefers-reduced-motion: reduce)").matches)return;try{{sessionStorage.setItem("fxcf","1")}}catch(e){{}}
var c=document.createElement("canvas");c.id="fx-cf";document.body.appendChild(c);var x=c.getContext("2d"),W=c.width=innerWidth,H=c.height=innerHeight,
cols=["#f59e0b","#f97316","#16a34a","#ec4899","#facc15","#0ea5e9"],P=[];for(var i=0;i<110;i++)P.push({{x:Math.random()*W,y:-20-Math.random()*H*.5,r:4+Math.random()*5,v:2+Math.random()*3,a:Math.random()*6,s:.05+Math.random()*.1,c:cols[i%6]}});
var t0=performance.now();(function f(n){{var k=(n-t0)/1000;x.clearRect(0,0,W,H);x.globalAlpha=k>2.4?Math.max(0,1-(k-2.4)/0.8):1;
P.forEach(function(p){{p.y+=p.v;p.a+=p.s;p.x+=Math.sin(p.a)*1.2;x.fillStyle=p.c;x.save();x.translate(p.x,p.y);x.rotate(p.a);x.fillRect(-p.r/2,-p.r/4,p.r,p.r/2);x.restore()}});
if(k<3.2)requestAnimationFrame(f);else c.remove()}})(t0)}})();</script>'''

# ---------- FULL SANKRANTI + NEW YEAR THEME (scoped to html.fx; auto-off after 16 Jan 2027) ----------
def _svg(s): return 'data:image/svg+xml,'+_u.quote(s)
_dots=_svg('<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44"><g fill="#e9b949" opacity=".28"><circle cx="2" cy="2" r="1.6"/><circle cx="24" cy="24" r="1.6"/></g><path d="M24 14 q4 10 0 20 q-4-10 0-20z M14 24 q10 4 20 0 q-10-4-20 0z" fill="none" stroke="#e7a83b" stroke-width=".7" opacity=".22"/></svg>')
_kolam=_svg('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="16"><path d="M0 8 Q6 0 12 8 T24 8 T36 8 T48 8" fill="none" stroke="#c2410c" stroke-width="1.6"/><path d="M0 8 Q6 16 12 8 T24 8 T36 8 T48 8" fill="none" stroke="#f59e0b" stroke-width="1.6"/><circle cx="12" cy="8" r="1.8" fill="#9f1239"/><circle cx="36" cy="8" r="1.8" fill="#16a34a"/></svg>')
_flower=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100"><g>'+''.join(f'<ellipse rx="9" ry="24" cy="-22" fill="{c}" transform="rotate({a})"/>' for a,c in zip(range(0,360,45),['#f59e0b','#dc2626','#f59e0b','#16a34a','#f59e0b','#dc2626','#f59e0b','#16a34a']))+
 '</g><circle r="15" fill="#fde68a"/><circle r="8" fill="#9f1239"/>'+''.join(f'<circle cx="{round(40*__import__("math").cos(a/57.3),1)}" cy="{round(40*__import__("math").sin(a/57.3),1)}" r="3" fill="#7c2d12"/>' for a in range(0,360,30))+'</svg>')
_flowerU=_svg(_flower)
_cane=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 400" preserveAspectRatio="xMidYMax meet"><g>'
 +''.join(f'<rect x="24" y="{y}" width="12" height="46" rx="4" fill="#6b2d5c"/><rect x="24" y="{y+44}" width="12" height="4" fill="#3b1530"/>' for y in range(60,400,48))+
 '<path d="M30 70 C10 40 0 20 2 0 C14 20 22 40 30 70z" fill="#3f7d20"/><path d="M30 70 C50 40 58 18 56 2 C44 22 36 42 30 70z" fill="#5a9e2f"/><path d="M30 64 C26 30 30 10 34 0 C36 22 34 44 30 64z" fill="#4d8b27"/></g></svg>')
_caneU=_svg(_cane)
_plate=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 170">'
 '<ellipse cx="130" cy="140" rx="118" ry="24" fill="#b45309"/><ellipse cx="130" cy="134" rx="112" ry="20" fill="#d97706"/>'
 '<ellipse cx="130" cy="130" rx="100" ry="15" fill="#3f7d20"/>'
 '<path d="M58 128 q72 -70 144 0z" fill="#f5deb3"/>'
 +''.join(f'<ellipse cx="{70+ (i*37)%130}" cy="{100+(i*13)%26}" rx="2.2" ry="1.2" fill="#fff"/>' for i in range(40))
 +'<rect x="96" y="86" width="22" height="18" rx="3" fill="#a16207"/><rect x="128" y="80" width="26" height="20" rx="3" fill="#92400e"/><rect x="150" y="96" width="18" height="14" rx="3" fill="#a16207"/>'
 '<path d="M80 104 l12 -16 l12 16z" fill="#fff7ed" stroke="#e5c9a8"/><path d="M168 106 l9 -14 l9 14z" fill="#fff7ed" stroke="#e5c9a8"/>'
 '<g transform="rotate(-24 40 60)"><rect x="34" y="10" width="9" height="110" rx="3" fill="#6b2d5c"/></g><g transform="rotate(20 222 60)"><rect x="216" y="10" width="9" height="110" rx="3" fill="#6b2d5c"/></g>'
 '</svg>')
FEST2=f'''<script>(function(){{if(Date.now()<new Date("2027-01-17T00:00:00+05:30").getTime())document.documentElement.classList.add("fx")}})()</script>
<style>
html.fx{{--acc:#9b1d3d;--acc-d:#6e1029}}
html.fx body{{background-color:#fffaf0;background-image:url("{_dots}")}}
html.fx header{{border-bottom:0;box-shadow:0 1px 0 #f3e3bf}}
html.fx header::after{{content:"";position:absolute;left:0;right:0;bottom:-8px;height:8px;background:url("{_kolam}") repeat-x 0 0/48px 8px;pointer-events:none}}
html.fx .hl-hero h1 span{{color:#fbbf24}}
html.fx .hl-hero::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:22px;z-index:3;background:url("{_kolam}") repeat-x 0 0/66px 22px;pointer-events:none}}
html.fx .hl-hero .fx-cane{{position:absolute;bottom:0;z-index:2;width:70px;height:62%;background:url("{_caneU}") no-repeat bottom/contain;pointer-events:none;opacity:.95}}
html.fx .hl-hero .fx-cane.l{{left:6px}} html.fx .hl-hero .fx-cane.r{{right:6px;transform:scaleX(-1)}}
@media(max-width:900px){{html.fx .hl-hero .fx-cane{{width:40px;height:40%}}}}
html.fx .hl-badge{{background:linear-gradient(90deg,#9b1d3d,#c2410c)!important;color:#fff!important;border:0}}
html.fx section h2{{position:relative}}
html.fx .hl-sec h2::after,html.fx .band h2::after,html.fx .hl-usp h2::after{{content:"";display:block;width:120px;height:22px;margin:10px 0 0;background:url("{_kolam}") repeat-x 0 50%/40px 14px}}
html.fx .hl-sec h2::before{{content:"";display:inline-block;width:26px;height:26px;margin-right:10px;vertical-align:-4px;background:url("{_flowerU}") no-repeat center/contain}}
html.fx .hl-card,html.fx .hl-room,html.fx .pcard,html.fx .case{{border-top:3px solid #f59e0b!important}}
html.fx .hl-ocard{{background:linear-gradient(160deg,rgba(155,29,61,.92),rgba(110,16,41,.9))!important;border-color:#f2b84b!important}}
html.fx footer{{position:relative;background:#3a1420}}
html.fx footer::before{{content:"";position:absolute;left:0;right:0;top:0;height:14px;background:url("{_kolam}") repeat-x 0 0/48px 14px}}
.fx-foot{{display:none}} html.fx .fx-foot{{display:block;text-align:center;color:#fde68a;font:600 14px/1.5 "Plus Jakarta Sans",sans-serif;padding:10px 0 0}}
html.fx .fx-foot .kn{{font-family:"Noto Sans Kannada",sans-serif}}
.fx-habba{{display:none}}
html.fx .fx-habba{{display:block;padding:56px max(5vw,16px);background:radial-gradient(circle at 15% 20%,#fff3c4,transparent 40%),radial-gradient(circle at 85% 80%,#ffe1c7,transparent 40%),#fffaf0;position:relative;overflow:hidden}}
.fx-habba .in{{max-width:1180px;margin:0 auto;display:grid;grid-template-columns:1.1fr .9fr;gap:36px;align-items:center;position:relative;z-index:2;border:2px dashed #f2b84b;border-radius:22px;padding:34px;background:rgba(255,255,255,.72)}}
.fx-habba .rangoli{{position:absolute;width:260px;height:260px;opacity:.16;background:url("{_flowerU}") no-repeat center/contain;animation:fxspin 60s linear infinite}}
.fx-habba .rangoli.a{{top:-60px;left:-60px}} .fx-habba .rangoli.b{{bottom:-70px;right:-50px;width:300px;height:300px}}
@keyframes fxspin{{to{{transform:rotate(360deg)}}}}
.fx-habba .kick{{display:inline-block;background:#9b1d3d;color:#fff;font:700 12px/1 "Plus Jakarta Sans",sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:8px 12px;border-radius:30px}}
.fx-habba h2{{font:800 clamp(30px,4.4vw,52px)/1.05 "Plus Jakarta Sans",sans-serif;color:#3a1420;margin:14px 0 6px}}
.fx-habba h2 em{{font-style:normal;color:#c2410c}}
.fx-habba .say{{font:700 clamp(20px,2.6vw,28px)/1.35 "Noto Sans Kannada",sans-serif;color:#9b1d3d;margin:6px 0 14px}}
.fx-habba p{{color:#5b4636;font-size:16px;line-height:1.6;margin:0 0 16px}}
.fx-habba .big{{display:flex;align-items:baseline;gap:10px;margin:6px 0 18px}} .fx-habba .big b{{font:800 64px/1 "Plus Jakarta Sans",sans-serif;color:#c2410c}} .fx-habba .big span{{font-weight:700;color:#3a1420}}
.fx-habba .cd{{display:flex;gap:10px;margin:0 0 20px}} .fx-habba .cd div{{background:#3a1420;color:#fde68a;border-radius:12px;padding:10px 12px;min-width:66px;text-align:center;font:800 24px/1 "Plus Jakarta Sans",sans-serif}} .fx-habba .cd small{{display:block;font:600 11px/1.6 sans-serif;color:#f5d0a9;text-transform:uppercase;letter-spacing:.08em}}
.fx-habba .acts{{display:flex;flex-wrap:wrap;gap:12px}} .fx-habba .acts a{{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:30px;font-weight:700;text-decoration:none}}
.fx-habba .acts .a1{{background:#9b1d3d;color:#fff}} .fx-habba .acts .a2{{border:2px solid #9b1d3d;color:#9b1d3d}}
.fx-habba .art{{position:relative;text-align:center}} .fx-habba .art img{{width:100%;max-width:420px;height:auto}}
.fx-habba .tc{{font-size:12px;color:#8a7360;margin-top:14px}}
@media(max-width:860px){{.fx-habba .in{{grid-template-columns:1fr;padding:22px}}.fx-habba .art{{order:-1}}.fx-habba .art img{{max-width:280px}}.fx-habba .big b{{font-size:48px}}}}
</style>'''
_plateU=_svg(_plate)
HABBA=f'''<section class="fx-habba" aria-label="Sankranti and New Year offer"><span class="rangoli a"></span><span class="rangoli b"></span>
<div class="in"><div>
<span class="kick">Sankranti &amp; New Year 2027</span>
<h2>ಸಂಕ್ರಾಂತಿ <em>ಹಬ್ಬದ</em> ಶುಭಾಶಯಗಳು</h2>
<div class="say">ಎಳ್ಳು ಬೆಲ್ಲ ತಿಂದು ಒಳ್ಳೆ ಮಾತಾಡಿ 🪁</div>
<p>Start the new year in a home that feels new. Book your interiors this festive season with Home Scape Interiors – free site visit, free 3D design after quotation approval, and a 10-year written warranty.</p>
<div class="big"><b>10%</b><span>OFF on your overall interior project*</span></div>
<div class="cd" id="fx-cd2"><div><span>–</span><small>Days</small></div><div><span>–</span><small>Hours</small></div><div><span>–</span><small>Mins</small></div></div>
<div class="acts"><a class="a1" href="#book">Book free site visit</a><a class="a2" href="quote.html">Get instant quotation</a></div>
<div class="tc">*Offer valid till Sankranti, 15 Jan 2027. Discount of up to 10% depends on final project scope and value, confirmed in your quotation.</div>
</div><div class="art"><img src="{_plateU}" alt="Ellu bella plate with sugarcane – Sankranti" width="420" height="275"></div></div>
<script>(function(){{var e=new Date("2027-01-15T23:59:59+05:30").getTime(),b=document.querySelectorAll("#fx-cd2 span");function t(){{var s=Math.max(0,e-Date.now())/1000;b[0].textContent=Math.floor(s/86400);b[1].textContent=Math.floor(s%86400/3600);b[2].textContent=Math.floor(s%3600/60)}}if(b.length){{t();setInterval(t,30000)}}}})();</script>
</section>'''

# ---------- greenery: money-plant vines + Sankranti meaning ----------
import math as _m, random as _r
def _vine(h,seed,flip=False):
    _r.seed(seed);pts=[];x=40;out=[]
    leaves=''
    for i,y in enumerate(range(0,h,26)):
        x=40+14*_m.sin(y/45+seed);pts.append((x,y))
        if y>10:
            s=1 if i%2 else -1;lx=x+s*16;ang=s*(35+_r.randint(-10,10))
            sc=0.8+_r.random()*0.5;c=_r.choice(['#3f7d20','#4d8f2a','#5ea33a','#6fb04a'])
            leaves+=(f'<g transform="translate({lx:.1f},{y+6}) rotate({ang}) scale({sc:.2f})">'
                     f'<path d="M0 -14 C-12 -22 -20 -4 0 12 C20 -4 12 -22 0 -14Z" fill="{c}"/><path d="M0 -12 L0 10" stroke="#2f5d17" stroke-width="1"/></g>')
    d='M'+' L'.join(f'{x:.1f} {y}' for x,y in pts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 {h}" width="80" height="{h}"><path d="{d}" stroke="#4a6b23" stroke-width="2.4" fill="none"/>{leaves}</svg>')
_V1=_svg(_vine(320,1));_V2=_svg(_vine(220,2));_V3=_svg(_vine(150,3))
_pot=_svg('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 150"><path d="M30 100 h60 l-8 46 h-44z" fill="#b45309"/><rect x="26" y="94" width="68" height="10" rx="3" fill="#92400e"/>'
 '<path d="M40 112 h40" stroke="#fde68a" stroke-width="3"/><path d="M44 124 h32" stroke="#fde68a" stroke-width="2"/>'
 +''.join(f'<g transform="translate({60+30*_m.cos(a)},{70-34*abs(_m.sin(a))}) rotate({_m.degrees(a)-90})"><path d="M0 -12 C-11 -20 -18 -4 0 11 C18 -4 11 -20 0 -12Z" fill="{c}"/></g>' for a,c in zip([0.3,0.7,1.1,1.5,1.9,2.3,2.8,1.3,1.7],['#3f7d20','#5ea33a','#4d8f2a','#6fb04a','#3f7d20','#5ea33a','#4d8f2a','#6fb04a','#3f7d20']))+
 '<path d="M60 96 C58 80 50 70 40 62 M60 96 C64 78 72 68 84 60 M60 96 L60 50" stroke="#2f5d17" stroke-width="2" fill="none"/></svg>')
FEST3=f'''<style>
.fx-vines,.fx-meaning,.fx-pot{{display:none}}
html.fx .fx-vines{{display:block;position:absolute;top:0;left:0;right:0;height:0;z-index:1;pointer-events:none}}
html.fx .fx-vines i{{position:absolute;top:0;width:80px;background-repeat:no-repeat;background-size:contain;transform-origin:50% 0;animation:fxvine 7s ease-in-out infinite}}
html.fx .fx-vines i:nth-child(1){{left:2%;height:320px;background-image:url("{_V1}")}}
html.fx .fx-vines i:nth-child(2){{left:8%;height:220px;background-image:url("{_V2}");animation-delay:-2s}}
html.fx .fx-vines i:nth-child(3){{display:none;left:42%;height:150px;background-image:url("{_V3}");animation-delay:-4s}}
html.fx .fx-vines i:nth-child(4){{display:none;right:30%;height:220px;background-image:url("{_V2}");animation-delay:-1s}}
html.fx .fx-vines i:nth-child(5){{right:1%;height:300px;background-image:url("{_V1}");animation-delay:-3s}}
@keyframes fxvine{{0%,100%{{transform:rotate(-2deg)}}50%{{transform:rotate(2.5deg)}}}}
@media(max-width:900px){{html.fx .fx-vines i:nth-child(2),html.fx .fx-vines i:nth-child(3),html.fx .fx-vines i:nth-child(4){{display:none}} html.fx .fx-vines i{{width:42px}} html.fx .fx-vines i:nth-child(1){{left:-8px;height:170px}} html.fx .fx-vines i:nth-child(5){{right:-8px;height:150px}}}}
@media(prefers-reduced-motion:reduce){{html.fx .fx-vines i{{animation:none}}}}
html.fx .hl-hero::before{{background:radial-gradient(circle at 78% 8%,rgba(255,196,90,.38),transparent 32%),linear-gradient(90deg,rgba(32,18,10,.78),rgba(32,18,10,.35) 60%,rgba(32,18,10,.12))}}
html.fx .fx-pot{{display:block;position:absolute;bottom:18px;z-index:3;width:92px;height:116px;background:url("{_pot}") no-repeat bottom/contain;pointer-events:none}}
html.fx .fx-pot.l{{left:62px}} html.fx .fx-pot.r{{right:62px}}
@media(max-width:900px){{html.fx .fx-pot{{display:none}}}}
html.fx .hl-sec,html.fx .hl-usp,html.fx .band{{position:relative}}
html.fx .hl-sec::after{{content:"";position:absolute;top:-6px;right:2%;width:62px;height:180px;background:url("{_V2}") no-repeat top/contain;pointer-events:none;opacity:.9}}
html.fx .hl-alt::after{{left:2%;right:auto}}
@media(max-width:900px){{html.fx .hl-sec::after{{width:40px;height:120px}}}}
html.fx .fx-meaning{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:1180px;margin:22px auto 0;position:relative;z-index:2}}
.fx-meaning>div{{background:#fff;border:1px solid #f1d9a6;border-top:4px solid #3f7d20;border-radius:16px;padding:18px}}
.fx-meaning b{{display:block;font:800 17px/1.3 "Plus Jakarta Sans",sans-serif;color:#3a1420;margin:6px 0 4px}}
.fx-meaning .e{{font-size:28px}} .fx-meaning p{{margin:0;color:#5b4636;font-size:14.5px;line-height:1.55}} .fx-meaning .k{{font:600 14px/1.5 "Noto Sans Kannada",sans-serif;color:#9b1d3d;margin-bottom:4px}}
@media(max-width:860px){{html.fx .fx-meaning{{grid-template-columns:1fr}}}}
</style>'''
MEANING='''<div class="fx-meaning">
<div><span class="e">☀️</span><b>Uttarayana – a new light</b><div class="k">ಸೂರ್ಯನ ಉತ್ತರಾಯಣ ಆರಂಭ</div><p>Sankranti marks the sun moving into Makara and beginning its northward journey – a time for fresh starts. The best time to begin a new home.</p></div>
<div><span class="e">🌾</span><b>Harvest &amp; gratitude</b><div class="k">ಸುಗ್ಗಿಯ ಹಬ್ಬ</div><p>The harvest festival celebrates the reward of hard work. We put the same care into every home we build – from 3D design to handover.</p></div>
<div><span class="e">🍬</span><b>Ellu-bella – sweetness &amp; trust</b><div class="k">ಎಳ್ಳು ಬೆಲ್ಲ ತಿಂದು ಒಳ್ಳೆ ಮಾತಾಡಿ</div><p>Sharing ellu-bella means speaking sweetly and honestly. For us that means clear item-wise quotations and a 10-year written warranty.</p></div>
</div>'''

# ---------- hero lockup + diyas + rangoli (Sankranti Sambhrama) ----------
def _diya():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 70"><defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient></defs>'
     '<circle cx="40" cy="22" r="22" fill="url(#g)"/><path d="M40 8 C46 18 46 26 40 30 C34 26 34 18 40 8Z" fill="#ffb300"/><path d="M40 16 C43 22 43 26 40 28 C37 26 37 22 40 16Z" fill="#fff3c4"/>'
     '<path d="M8 36 Q40 72 72 36 Q60 44 40 44 Q20 44 8 36Z" fill="#b45309"/><path d="M8 36 Q40 48 72 36" stroke="#7c2d12" stroke-width="2" fill="none"/>'
     '<circle cx="24" cy="48" r="2" fill="#fde68a"/><circle cx="40" cy="52" r="2" fill="#fde68a"/><circle cx="56" cy="48" r="2" fill="#fde68a"/></svg>')
def _kolamC():
    g=''
    for i,(r,c) in enumerate([(92,'#fde68a'),(70,'#f59e0b'),(50,'#dc2626'),(30,'#16a34a')]):
        n=8+4*i
        for k in range(n):
            a=2*_m.pi*k/n;x=100+r*_m.cos(a);y=100+r*_m.sin(a)
            g+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{6+i}" ry="{11+i}" fill="{c}" transform="rotate({_m.degrees(a)+90:.0f} {x:.1f} {y:.1f})" opacity=".95"/>'
    g+='<circle cx="100" cy="100" r="16" fill="#9b1d3d"/><circle cx="100" cy="100" r="7" fill="#fde68a"/>'
    g+=''.join(f'<circle cx="{100+104*_m.cos(2*_m.pi*k/24):.1f}" cy="{100+104*_m.sin(2*_m.pi*k/24):.1f}" r="2.6" fill="#fff"/>' for k in range(24))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -10 220 220">{g}</svg>'
_DIYA=_svg(_diya());_KOLAM=_svg(_kolamC())
FEST4=f'''<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&display=swap" rel="stylesheet">
<style>
.fx-lock,.fx-diyas,.fx-kolam{{display:none}}
html.fx .hl-hero .hl-badge{{display:none}}
html.fx .fx-lock{{display:block;margin:0 0 14px}}
.fx-lock .s{{font:400 clamp(44px,5.6vw,76px)/.95 "Great Vibes",cursive;color:#fcd34d;text-shadow:0 2px 12px rgba(0,0,0,.45)}}
.fx-lock .kn{{display:block;font:700 clamp(16px,1.8vw,20px)/1.3 "Noto Sans Kannada",sans-serif;color:#fff;letter-spacing:.02em;margin:2px 0 10px}}
.fx-lock .rb{{position:relative;display:inline-block;background:linear-gradient(90deg,#f59e0b,#fbbf24);color:#3a1420;font:800 13px/1 "Plus Jakarta Sans",sans-serif;letter-spacing:.1em;padding:9px 18px;margin-left:12px}}
.fx-lock .rb::before,.fx-lock .rb::after{{content:"";position:absolute;top:0;border:15px solid #d97706;border-width:15px 10px}}
.fx-lock .rb::before{{left:-14px;border-left-color:transparent}} .fx-lock .rb::after{{right:-14px;border-right-color:transparent}}
html.fx .fx-diyas{{display:flex;gap:18px;position:absolute;left:max(5vw,16px);bottom:26px;z-index:3;pointer-events:none}}
.fx-diyas i{{width:54px;height:48px;background:url("{_DIYA}") no-repeat center/contain;animation:fxflick 1.6s ease-in-out infinite}}
.fx-diyas i:nth-child(2){{animation-delay:-.5s}} .fx-diyas i:nth-child(3){{animation-delay:-1s}}
@keyframes fxflick{{0%,100%{{filter:brightness(1)}}50%{{filter:brightness(1.25)}}}}
html.fx .fx-kolam{{display:block;position:absolute;left:50%;bottom:-120px;width:300px;height:300px;margin-left:-150px;z-index:2;background:url("{_KOLAM}") no-repeat center/contain;opacity:.9;pointer-events:none;animation:fxspin 90s linear infinite}}
@media(max-width:900px){{html.fx .fx-kolam{{width:200px;height:200px;margin-left:-100px;bottom:-90px}} html.fx .fx-diyas{{display:none}}}}
@media(prefers-reduced-motion:reduce){{.fx-diyas i,html.fx .fx-kolam{{animation:none}}}}
html.fx body .hl-stats{{background:linear-gradient(90deg,#6e1029,#9b1d3d 50%,#3f5f1f)!important;color:#fff!important}} html.fx body .hl-stats span{{color:#fff!important}}
html.fx body .hl-stats b{{color:#fcd34d!important}}
</style>'''
LOCK='<div class="fx-lock"><div class="s">Sankranti Sambhrama</div><span class="kn">ಸಂಕ್ರಾಂತಿ ಸಂಭ್ರಮ · ಹೊಸ ವರ್ಷ 2027</span><span class="rb">1 – 15 JAN 2027 · UP TO 10% OFF</span></div>'

def header(cur):
    def a(href,label):
        return f'<a href="{href}"{" aria-current=page" if href==cur else ""}>{label}</a>'
    rooms = ''.join(f'<li>{a(r["slug"]+".html",r["nav"])}</li>' for r in ROOMS)
    return f'''</head>
<body>
{FEST2}
{FEST3}
{FEST4}
{FEST}
<div class="top"><span>Interior designers in Yelahanka &amp; Bangalore · <span class="kn">ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್</span></span><a class="top-offer" href="offer.html">✦ New Year &amp; Sankranti Offer – Up to 10% OFF →</a><a href="tel:+{WA}">Call {PH}</a></div>
<header><div class="wrap">
<a class="brand" href="index.html" aria-label="Home Scape Interiors – home"><img class="b" src="img/logo.png" alt="Home Scape Interiors" width="182" height="50"><img class="w" src="img/logo-white.png" alt="Home Scape Interiors" width="182" height="50"></a>
<button id="mb" aria-label="Menu" aria-expanded="false">☰</button>
<ul class="menu">
<li>{a('index.html#rooms','Rooms ▾')}<ul>{rooms}</ul></li>
<li>{a('projects.html','Projects ▾')}<ul><li>{a('projects.html','All completed projects')}</li><li>{a('photos.html','Completed project photos')}</li><li>{a('videos.html','Completed project videos')}</li><li>{a('3d-designs.html','Our 3D designs')}</li><li>{a('case-studies.html','Project budgets &amp; scope')}</li></ul></li>
<li>{a('services.html','Services')}</li>
<li>{a('quote.html','Instant quotation')}</li><li>{a('plan-3d.html','Free 3D from plan')}</li>
<li>{a('reviews.html','Reviews')}</li>
<li>{a('index.html#contact','Contact')}</li>
</ul>
<a class="btn p" href="index.html#contact">Book free site visit</a>
</div></header>
'''

def form(title='Book a FREE site visit'):
    return f'''<form class="formcard lead" data-wa="{WA}">
<h3>{title}</h3><p class="sub">Free 3D design included. We reply on WhatsApp.</p>
<label>Your name<input name="name" required autocomplete="name"></label>
<label>Phone number<input name="phone" type="tel" inputmode="tel" required autocomplete="tel"></label>
<div class="two"><label>Home type<select name="type"><option>Apartment</option><option>Independent house</option><option>Villa</option></select></label>
<label>Size<select name="bhk"><option>1BHK</option><option selected>2BHK</option><option>3BHK</option><option>4BHK+</option></select></label></div>
<label>Area in Bangalore<input name="area" required placeholder="e.g. Hebbal, Jayanagar"></label>
<button class="btn p" type="submit">Get free site visit</button>
<small>Opens WhatsApp with your details – just press send.</small>
</form>'''

def contact():
    return f'''<section class="band cta" id="contact"><div class="wrap">
<div><h2>Let's design your home</h2>
<p class="lead">Free site visit anywhere in Bangalore. See your home in 3D before work starts – then decide.</p>
<p class="kn" style="font-weight:700;font-size:19px;color:var(--acc)">ನಾವು ಬೆಂಗಳೂರಲ್ಲೇ ಇದ್ದೀವಿ – ಒಂದು ಕಾಲ್ ಮಾಡಿ.</p>
<dl><div><dt>Phone & WhatsApp</dt><dd><a href="tel:+{WA}">{PH}</a></dd></div>
<div><dt>Studio</dt><dd>{E(D['address'])}</dd></div>
<div><dt>Instagram</dt><dd><a href="https://www.instagram.com/{D['instagram']}/">@{D['instagram']}</a></dd></div><div><dt>YouTube</dt><dd><a href="{D.get('youtube','')}">Home Scape Interiors</a></dd></div>
<div><dt>Facebook</dt><dd><a href="{D.get('facebook','')}">Home Scape Interiors</a></dd></div>
<div><dt>Directions</dt><dd><a href="{D['google_reviews_url']}">Open in Google Maps</a></dd></div></dl></div>
{form()}
</div></section>
'''

def footer():
    rooms=''.join(f'<li><a href="{r["slug"]}.html">{r["nav"]}</a></li>' for r in ROOMS)
    return f'''<footer><div class="fx-foot">🪁 <span class="kn">ಸಂಕ್ರಾಂತಿ ಹಬ್ಬದ ಶುಭಾಶಯಗಳು</span> &amp; Happy New Year 2027 – from the Home Scape family 🌾</div><div class="wrap">
<div><img src="img/logo-white.png" alt="Home Scape Interiors" width="190" height="52"><p>Home interiors for apartments, independent houses and villas across Bangalore. Free site visit and free 3D design.</p><p class="kn">ಹೋಮ್ ಸ್ಕೇಪ್ ಇಂಟೀರಿಯರ್ಸ್</p><a href="services.html#epic"><img class="foot-epic" src="img/epic-logo.png" alt="EPIC Architect Design Studio" width="120" height="92" loading="lazy"></a></div>
<div><h4>Rooms</h4><ul>{rooms}</ul></div>
<div><h4>Our work</h4><ul><li><a href="projects.html">Completed projects</a></li><li><a href="photos.html">Project photos</a></li><li><a href="videos.html">Project videos</a></li><li><a href="3d-designs.html">Our 3D designs</a></li><li><a href="services.html">Services</a></li><li><a href="reviews.html">Reviews</a></li><li><a href="services.html#epic">Design &amp; supervision (EPIC)</a></li><li><a href="interior-designers-bangalore.html">Areas we serve</a></li><li><a href="house-design-architects-north-bangalore.html">Home design – North Bangalore</a></li><li><a href="interior-designers-kogilu.html">Kogilu</a> · <a href="interior-designers-yelahanka.html">Yelahanka</a> · <a href="interior-designers-hebbal.html">Hebbal</a> · <a href="interior-designers-jakkur.html">Jakkur</a></li><li><a href="interior-designers-whitefield.html">Whitefield</a> · <a href="interior-designers-kalyan-nagar.html">Kalyan Nagar</a> · <a href="interior-designers-jayanagar.html">Jayanagar</a> · <a href="interior-designers-electronic-city.html">Electronic City</a> · <a href="interior-designers-vijayanagar.html">Vijayanagar</a></li><li><a href="office-interiors-bangalore.html">Office interiors</a></li><li><a href="quote.html">Instant quotation</a></li><li><a href="plan-3d.html">Floor plan to 3D</a></li><li><a href="free-3d.html">Send plan to designer</a></li><li><a href="studio-visit.html">Visit our studio</a></li><li><a href="index.html#warranty">10-year warranty</a></li><li><a href="interior-design-cost-bangalore.html">Interior cost guide</a></li><li><a href="guides.html">Home interior guides</a></li><li><a href="case-studies.html">Project budgets &amp; scope</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:+{WA}">{PH}</a></li><li><a href="{WALINK}">WhatsApp us</a></li><li><a href="https://www.instagram.com/{D['instagram']}/">Instagram</a></li><li><a href="{D.get('facebook','')}">Facebook</a></li><li><a href="{D.get('youtube','')}">YouTube</a></li><li>{E(D['address'])}</li></ul></div>
<div class="base"><span>© 2026 Home Scape Interiors, Bengaluru</span><span>Partner studio: EPIC Architect Design Studio</span></div>
</div></footer>
<a class="fab" aria-label="Chat on WhatsApp" href="{WALINK}"><svg viewBox="0 0 32 32"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.6.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.1-.3-.2-.6-.3z"/></svg></a>
<nav class="mbar" aria-label="Quick contact"><a href="tel:+{WA}">Call now</a><a href="{WALINK}">WhatsApp</a></nav>
<dialog id="lb"><button id="lbx" aria-label="Close">×</button><img id="lbi" alt=""><p id="lbc"></p></dialog>
<script src="site.js?v=20261221a"></script>
</body>
</html>
'''

def fig(p):
    c=E(p['t']); s=E(p['src']); return f'<figure data-src="{s}" data-cap="{c}" data-room="{p["room"]}"><img loading="lazy" src="{s}" alt="{c} – Home Scape Interiors Bangalore"><figcaption>{c}</figcaption></figure>'

def vid(v):
    po=f' poster="{E(v["poster"])}"' if v.get('poster') else ''
    return f'<article class="vid"><video controls preload="{"none" if po else "metadata"}" playsinline{po}><source src="{E(v["src"])}" type="video/mp4"></video><div><h3>{E(v["t"])}</h3><p>{E(v.get("d",""))}</p></div></article>'

def rev(r):
    pic = f'<img src="{E(r["photo"])}" alt="">' if r.get('photo') else f'<span class="av">{E(r["name"][:1])}</span>'
    proj = f'<img loading="lazy" src="{E(r["project"])}" alt="Project of {E(r["name"])}">' if r.get('project') else ''
    return f'<article class="rev"><div class="who">{pic}<div><b>{E(r["name"])}</b><small>{E(r.get("area",""))}</small></div></div><div class="stars" aria-label="{r.get("stars",5)} stars">{"★"*int(r.get("stars",5))}</div><p>{E(r["text"])}</p>{proj}</article>'

def rating_box():
    return f'<div class="rating"><b>{D["google_rating"]}</b><div><div class="stars" aria-hidden="true">★★★★★</div><div>Rated {D["google_rating"]} out of 5 from {D["google_count"]} reviews on Google</div></div><a class="btn g" style="margin-left:auto" href="{D["google_reviews_url"]}">Read Google reviews</a></div>'

def faq(items):
    return ''.join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(items))

STEPS='''<div class="steps">
<div><h3>Call or WhatsApp</h3><p>Tell us your home type, size and what you want done.</p></div>
<div><h3>Free site visit</h3><p>We come to your home anywhere in Bangalore and take measurements.</p></div>
<div><h3>Free 3D design</h3><p>See every room in 3D and change anything before work starts.</p></div>
<div><h3>Clear quotation</h3><p>Item-wise rates, materials and finishes in writing – easy to compare.</p></div>
<div><h3>Work & handover</h3><p>Our team makes and fits everything and hands over a finished home.</p></div>
</div>'''

TIMELINE='''<section class="band"><div class="wrap"><div class="head"><div><h2>From 3D to your home – 6 steps</h2><p class="lead">One team, from the first visit to handover. ಡಿಸೈನ್‌ನಿಂದ ಹ್ಯಾಂಡೋವರ್‌ವರೆಗೆ ಒಂದೇ ತಂಡ.</p></div></div>
<ol class="tl">
<li><b>01</b><h3>Free site visit</h3><p>We measure every wall and understand how your family uses the home.</p></li>
<li><b>02</b><h3>3D design</h3><p>Every room in 3D – colours, materials, lights. Change anything, free.</p></li>
<li><b>03</b><h3>Clear quotation</h3><p>Item-wise: size, material and rate for each unit. No hidden extras.</p></li>
<li><b>04</b><h3>Factory cutting</h3><p>Panels are cut and edge-banded on machines for clean, straight edges.</p></li>
<li><b>05</b><h3>Site work</h3><p>Our carpenters fit everything, with site supervision and regular updates.</p></li>
<li><b>06</b><h3>Handover + warranty</h3><p>Deep cleaning, a final check with you, and a written warranty.</p></li>
</ol></div></section>'''
MATERIALS='''<section class="band soft"><div class="wrap"><div class="head"><div><h2>What goes into your home</h2><p class="lead">The material decides how long your interiors last. This is what we use as standard – written in your quotation.</p></div></div>
<div class="mat">
<article><span>Kitchen</span><h3>Century Club Prime plywood</h3><p>Kitchens face water and heat every day, so every kitchen cabinet is made in Century Club Prime plywood.</p></article>
<article><span>Wall panelling</span><h3>12 mm plywood</h3><p>Strong, flat panelling for TV walls, bed backs and feature walls that stays straight for years.</p></article>
<article><span>Wardrobes & storage</span><h3>MR commercial plywood</h3><p>Moisture-resistant plywood for wardrobes, lofts and storage in dry areas.</p></article>
<article><span>Finish</span><h3>Laminates, acrylic & more</h3><p>Choose laminates, high-gloss acrylic or textured finishes – you see them in your 3D first.</p></article>
<article><span>Precision</span><h3>Machine-cut panels</h3><p>Factory cutting and edge-banding give clean edges and a perfect fit on site.</p></article>
<article><span>Peace of mind</span><h3>Written warranty</h3><p>Every project is handed over with a written warranty certificate.</p></article>
</div></div></section>'''

SERVICES=[('modular-kitchen','Modular kitchens','Layouts planned around how you cook.',['L, U & parallel kitchens','Tall units & pull-outs','Chimney & hob work'],'modular-kitchen-bangalore.html'),
('bedroom-false-ceiling','Wardrobes & bedrooms','Made to the exact size of your wall.',['Sliding & hinged wardrobes','Storage beds','Kids rooms'],'bedroom-wardrobe-design.html'),
('living-foyer','Living room & TV units','TV walls, panelling and foyer storage.',['Back-lit TV walls','Wall panelling','Crockery & shoe units'],'living-room-interiors.html'),
('pooja-unit-backlit','Pooja units & rooms','A calm, beautiful place for prayer.',['Wall-mounted units','Glass-door pooja rooms','Back-lit marble'],'pooja-unit-design.html'),
('kids-bedroom','False ceiling & lighting','Ceilings that change how a room feels.',['Gypsum ceilings','Cove & profile lights','Fan-centre designs'],'services.html#ceiling'),
('bathroom-vanity','Full home turnkey','One team from design to handover.',['Design & 3D','Carpentry & ceiling','Painting & finishing'],'services.html#turnkey')]

def svc_cards(n=6):
    return '<div class="svc">'+''.join(f'<article><img loading="lazy" src="img/{i}.jpg" alt="{E(t)}"><div><h3>{E(t)}</h3><p>{E(p)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in l)}</ul><p style="margin:12px 0 0"><a class="more" href="{h}">Explore →</a></p></div></article>' for i,t,p,l,h in SERVICES[:n])+'</div>'

def page_hero(img,crumb,h1,lead,kn=''):
    return f'<section class="ph"><img src="img/{img}.jpg" alt=""><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / {crumb}</div><h1>{E(h1)}</h1>{f"<p class=kn style=font-weight:700;font-size:20px;color:#f3d9c9>{kn}</p>" if kn else ""}<p class="lead">{E(lead)}</p></div></section>\n'

pages={}

# ---------- HOME ----------
gal = ''.join(fig(p) for p in D['photos'][:8])
rooms_tiles = ''.join(f'<a href="{r["slug"]}.html"><img loading="lazy" src="img/{r["img"]}.jpg" alt="{r["name"]} interiors"><span>{r["name"]}<small>See designs →</small></span></a>' for r in ROOMS)
revs = ''.join(rev(r) for r in D['reviews'][:3])
home_faq=[('Do you give a free site visit and 3D design?','Yes. We visit your home anywhere in Bangalore, take measurements and prepare a 3D design free of cost, so you can see the look before work starts.'),
('Which areas of Bangalore do you work in?','All over Bangalore. Our studio is on Kogilu Main Road, Yelahanka, and our team visits homes across the city – North, South, East and West Bangalore.'),
('How much does home interior cost in Bangalore?','There is no fixed package price – the cost depends on the size of your home, the rooms you choose and the materials and finishes – from smart-budget homes up to luxury interiors. After a free site visit we give a clear item-wise quotation.'),
('Do you do only kitchens, or the full home?','Both. You can do one item such as a modular kitchen or wardrobe, or the full home: kitchen, wardrobes, TV unit, pooja unit, false ceiling, lighting and finishing.'),
('How do I get a quotation?',f'Call or WhatsApp {PH}. We visit, measure, share the 3D design and give a clear item-wise quotation that you can compare with others.')]
IG='\n<section class="band"><div class="wrap">\n<div class="head"><div><h2>Follow our work on Instagram</h2><p class="lead">New projects, reels and before-and-afters every week.</p></div><a class="btn p" href="https://www.instagram.com/{ig}/">Follow @{ig}</a></div>\n<div class="ig">{tiles}</div>\n</div></section>\n'
pages['index.html'] = head('Home Scape Interiors – Interior Designers Near You in Bangalore','Home Scape Interiors – interior designers near you in Bangalore. Free site visit and free 3D design. Modular kitchens, wardrobes, pooja units, false ceilings and full home interiors.','index.html') + schema() + \
'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in home_faq]})+'</script>\n' + header('index.html') + f'''
<section class="hero"><div class="slides"><img src="img/living-foyer.jpg" alt="Living room interior with cove-lit false ceiling by Home Scape Interiors" fetchpriority="high"><img src="img/modular-kitchen.jpg" alt="" loading="lazy"><img src="img/bedroom-false-ceiling.jpg" alt="" loading="lazy"><img src="img/kids-bedroom.jpg" alt="" loading="lazy"></div><div class="wrap band">
<div><h1>Interior designers <em>near you</em> in Bangalore</h1>
<p class="kn">ನಾವು ಬೆಂಗಳೂರಲ್ಲೇ ಇದ್ದೀವಿ – ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್, ಫ್ರೀ 3D ಡಿಸೈನ್</p>
<p class="lead">Beautiful, practical interiors for apartments, independent houses and villas. We come to your home, design it in 3D for free, and you decide only when you love it.</p>
<ul class="ticks"><li>Free site visit</li><li>Free 3D design</li><li>Item-wise quotation</li><li>Architect + interiors in one team</li></ul></div>
{form()}
</div></section>
<div class="strip">
<div><span class="dot" style="background:#e4605e">1</span><div><b>Free site visit</b><span>Anywhere in Bangalore</span></div></div>
<div><span class="dot" style="background:var(--blue)">3D</span><div><b>Free 3D design</b><span>See it before we build</span></div></div>
<div><span class="dot" style="background:var(--gold)">₹</span><div><b>Item-wise quote</b><span>Easy to compare</span></div></div>
<div><span class="dot" style="background:#2e2824">★</span><div><b>{D["google_rating"]} on Google</b><span>{D["google_count"]} reviews</span></div></div>
</div>
<!--STATS-->


<section class="areas-band"><div class="marq" aria-label="Areas we serve"><div><span>Yelahanka</span><span>Hebbal</span><span>Jakkur</span><span>Vidyaranyapura</span><span>Sahakar Nagar</span><span>Thanisandra</span><span>Hennur</span><span>RT Nagar</span><span>Jayanagar</span><span>JP Nagar</span><span>Rajajinagar</span><span>Malleshwaram</span><span>Indiranagar</span><span>Whitefield</span><span>Electronic City</span><span>Devanahalli</span><span>Bagalur</span><span>Kogilu</span><span>Yelahanka</span><span>Hebbal</span><span>Jakkur</span><span>Vidyaranyapura</span><span>Sahakar Nagar</span><span>Thanisandra</span><span>Hennur</span><span>RT Nagar</span><span>Jayanagar</span><span>JP Nagar</span><span>Rajajinagar</span><span>Malleshwaram</span><span>Indiranagar</span><span>Whitefield</span><span>Electronic City</span><span>Devanahalli</span><span>Bagalur</span><span>Kogilu</span></div></div></section>
<section class="band" id="rooms"><div class="wrap">
<div class="head"><div><h2>Design ideas for every room</h2><p class="lead">Pick a room to see our finished work and what we can do for you.</p></div></div>
<div class="rooms">{rooms_tiles}</div>
</div></section>
<!--EPIC_HOME-->

<section class="band soft"><div class="wrap">
<div class="head"><div><h2>Completed project photos</h2><p class="lead">Real homes we have finished in Bangalore – no stock photos.</p></div><a class="more" href="photos.html">See all photos →</a></div>
<div class="gal">{gal}</div>
</div></section>

<section class="band dark"><div class="wrap">
<div class="head"><div><h2>Completed project videos</h2><p class="lead">Walk through finished homes – before and after.</p></div><a class="more" href="videos.html">All videos →</a></div>
<div class="vids">{''.join(vid(v) for v in D['videos'][:3])}</div>
</div></section>

<section class="band"><div class="wrap split">
<img loading="lazy" src="img/bedroom-false-ceiling.jpg" alt="Bedroom with false ceiling and wardrobe">
<div><h2>See your home in 3D – free</h2><p class="lead">Before any work starts, we design your rooms in 3D – colours, materials, lights and storage. Change anything until it feels right. Then we build exactly what you saw.</p>
<ul class="list"><li>Every room planned to your measurements</li><li>Choose finishes and colours on screen</li><li>No cost, no commitment</li></ul>
<p style="margin-top:24px"><a class="btn p" href="3d-designs.html">View completed 3D designs</a></p></div>
</div></section>


<section class="band"><div class="wrap">
<div class="head"><div><h2>Why families choose <em>Home Scape</em></h2><p class="lead">Simple promises we keep on every home.</p></div></div>
<div class="why">
<div><h3>We come to you</h3><p>Free site visit anywhere in Bangalore – we measure and listen before we design.</p></div>
<div><h3>See it before you pay</h3><p>Free 3D design of your rooms. Change colours, finishes and layout until you love it.</p></div>
<div><h3>No hidden costs</h3><p>Item-wise quotation with materials written down, so you can compare line by line.</p></div>
<div><h3>One team, start to finish</h3><p>Design, carpentry, ceiling, lighting and finishing handled by one team and one contact.</p></div>
<div><h3>Visit our studio</h3><p>Come to our studio on Kogilu Main Road, Yelahanka and talk to the designers in person.</p></div>
<div><h3>Architect partner</h3><p>Building new? EPIC Architect Design Studio plans the house and interiors together.</p></div>
</div></div></section>
<section class="band soft"><div class="wrap">
<div class="head"><div><h2>How it works</h2><p class="lead kn">ಮೊದಲು ನೋಡಿ, ಆಮೇಲೆ ನಿರ್ಧಾರ ಮಾಡಿ.</p></div></div>
{STEPS}
</div></section>

<section class="band"><div class="wrap">
<div class="head"><div><h2>Our services</h2><p class="lead">One item or the full home – designed, made and fitted by one team.</p></div><a class="more" href="services.html">All services →</a></div>
{svc_cards()}
</div></section>


<section class="band soft"><div class="wrap">
<div class="head"><div><h2>Finishes you can choose</h2><p class="lead">We show you samples at the site visit and in the 3D design. Each finish is priced separately in the quotation.</p></div></div>
<div class="mats">
<div><i style="background:linear-gradient(135deg,#e9e1d6,#d8cbb9)"></i><h3>Laminate</h3><p>Hard-wearing, many colours and wood textures. Value for money.</p></div>
<div><i style="background:linear-gradient(135deg,#ffffff,#e6e2dc)"></i><h3>Acrylic gloss</h3><p>Mirror-like shine for modern kitchens and wardrobes.</p></div>
<div><i style="background:linear-gradient(135deg,#5b5f63,#2f3235)"></i><h3>Tinted glass</h3><p>Glass shutters with aluminium profile for uppers and display.</p></div>
<div><i style="background:linear-gradient(135deg,#b88a5c,#8a6038)"></i><h3>Veneer</h3><p>Real wood look for premium living rooms and doors.</p></div>
<div><i style="background:linear-gradient(135deg,#efe7dc,#d6c3a5)"></i><h3>Marble & stone panels</h3><p>Back-lit feature walls for pooja and TV units.</p></div>
<div><i style="background:linear-gradient(90deg,#2b2622 0 40%,#ffd88a 40% 46%,#2b2622 46%)"></i><h3>Profile lighting</h3><p>LED profiles in ceilings, shelves and kitchen counters.</p></div>
</div></div></section>
<section class="band"><div class="wrap">
<div class="head"><div><h2>What our clients say</h2></div><a class="more" href="reviews.html">All reviews →</a></div>
{rating_box()}
{f'<div class="revs">{revs}</div>' if revs else ''}
</div></section>

<section class="band soft"><div class="wrap faq">
<h2>Questions people ask</h2>{faq(home_faq)}
</div></section>
'''+IG.format(ig=D['instagram'],tiles=''.join(f'<a href="https://www.instagram.com/{D["instagram"]}/"><img loading="lazy" src="{E(p["src"])}" alt=""></a>' for p in D['photos'][2:8])) + contact() + footer()

# ---------- PHOTOS ----------
chips = '<div class="chips" role="group" aria-label="Filter by room"><button data-r="all" aria-pressed="true">All</button>' + ''.join(f'<button data-r="{r["k"]}" aria-pressed="false">{r["name"]}</button>' for r in ROOMS) + '</div>'
pages['photos.html'] = head('Completed Project Photos – Home Scape Interiors Bangalore','Photos of completed home interiors by Home Scape Interiors in Bangalore – living rooms, modular kitchens, bedrooms, wardrobes, pooja units and more.','photos.html') + header('photos.html') + \
 page_hero('modular-kitchen','Completed project photos','Completed project photos','Real homes we have designed and finished across Bangalore. Tap a photo to see it bigger.') + \
 f'<section class="band"><div class="wrap">{chips}<div class="gal">{"".join(fig(p) for p in D["photos"])}</div></div></section>' + contact() + footer()

# ---------- VIDEOS ----------
pages['videos.html'] = head('Completed Project Videos – Home Scape Interiors Bangalore','Video walkthroughs of completed home interiors by Home Scape Interiors in Bangalore – before and after, modular kitchens and full homes.','videos.html') + header('videos.html') + \
 page_hero('kids-bedroom','Completed project videos','Completed project videos','Walk through homes we have finished – before and after, kitchens and full homes.') + \
 f'<section class="band dark"><div class="wrap"><div class="vids">{"".join(vid(v) for v in D["videos"])}</div><p class="lead" style="margin-top:28px">More videos on <a href="{D.get('youtube','')}" style="font-weight:600">YouTube</a> and Instagram: <a href="https://www.instagram.com/{D["instagram"]}/" style="font-weight:600">@{D["instagram"]}</a></p></div></section>' + contact() + footer()

# ---------- 3D ----------
# Auto: every image in 3d/ (and its subfolders) is shown; subfolder name = caption. A PDF in 3d/ = portfolio button.
import glob as _g, urllib.parse as _u
_d3dir=os.path.join(_dir,'3d')
_auto=[]; _pdf_auto=''
if os.path.isdir(_d3dir):
    for _f in sorted(_g.glob(os.path.join(_d3dir,'**','*'),recursive=True),key=lambda x:x.lower()):
        _rel=os.path.relpath(_f,_dir).replace(os.sep,'/')
        _ext=_f.lower().rsplit('.',1)[-1]
        if _ext in ('jpg','jpeg','png','webp'):
            _cap=os.path.basename(os.path.dirname(_f)); _cap='' if _cap in ('3d','albums') else _cap
            _bn=os.path.basename(_f)
            if ' -- ' in _bn: _cap=_bn.split(' -- ')[0].strip()
            _auto.append({'src':'/'.join(_u.quote(x) for x in _rel.split('/')),'t':_cap})
        elif _ext=='pdf' and not _pdf_auto:
            _pdf_auto='/'.join(_u.quote(x) for x in _rel.split('/'))
D['designs3d']=list(D.get('designs3d') or [])+_auto
if not D.get('design_pdf') and _pdf_auto: D['design_pdf']=_pdf_auto
_ALB={}
for x in D['designs3d']: _ALB.setdefault(x.get('t') or '3D designs',[]).append(x)
_order=sorted(_ALB, key=lambda k:-len(_ALB[k]))
def _fig(x,g): return f'<figure data-g="{E(g)}" data-src="{E(x["src"])}" data-cap="{E(g)}"><img loading="lazy" src="{E(x["src"])}" alt="{E(g)} – 3D interior design by Home Scape Interiors"></figure>'
if D['designs3d']:
    chips='<div class="chips3d" role="tablist"><button class="on" data-f="*">All <span>{}</span></button>'.format(len(D['designs3d']))+''.join(f'<button data-f="{E(g)}">{E(g)} <span>{len(_ALB[g])}</span></button>' for g in _order)+'</div>'
    d3 = chips+'<div class="d3 d3g">'+''.join(_fig(x,g) for g in _order for x in _ALB[g])+'</div>'
else:
    d3 = '<div class="empty"><h3>3D designs are being added</h3><p>Our latest 3D designs will appear here soon.</p><a class="btn p" href="#contact">Get my free 3D design</a></div>'
pdf = f'<a class="btn p" href="{E(D["design_pdf"])}">Download 3D design portfolio (PDF)</a>' if D.get('design_pdf') else ''
_heroimgs=[_ALB[g][min(1,len(_ALB[g])-1)]['src'] for g in _order][:8]
_hero3d=('<section class="ph ph3d"><div class="slides">'+''.join(f'<img src="{E(u)}" alt="">' for u in _heroimgs)+'</div><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / Our 3D designs</div><h1>Our 3D designs</h1><p class="lead">'+f'{len(D["designs3d"])} 3D designs from {len(_ALB)} homes – every home we do starts as a 3D design, free for you. See it on screen before anything is built.'+'</p><p class="kn" style="font-weight:700;font-size:19px;color:#f3d9c9">ಕೆಲಸ ಶುರು ಮಾಡೋ ಮುಂಚೆನೇ ನಿಮ್ಮ ಮನೆ 3D‌ನಲ್ಲಿ ನೋಡಿ</p></div></section>\n') if D['designs3d'] else page_hero('bedroom-false-ceiling','Our 3D designs','Our 3D designs','Every home we do starts as a 3D design – free for you.')
pages['3d-designs.html'] = head('Our 3D Interior Designs – Home Scape Interiors Bangalore','3D interior designs by Home Scape Interiors and EPIC Architect Design Studio, Bangalore – apartments, villas, kitchens, bedrooms and pooja units. Free 3D design before work starts.','3d-designs.html') + header('3d-designs.html') + _hero3d + \
 f'<section class="band"><div class="wrap"><div class="head"><div><h2>3D design gallery</h2><p class="lead">Pick a home to see its rooms. Tap any picture to see it big.</p></div>{pdf}</div>{d3}</div></section>' + \
 '<section class="band soft"><div class="wrap split"><div><h2>Want your home in 3D?</h2><p class="lead">Send us your floor plan or book a free site visit. We design every room in 3D – colours, materials, lights and storage – and you change anything until it feels right.</p><p style="margin-top:20px"><a class="btn p" href="#contact">Get my free 3D design</a></p></div><div>'+STEPS+'</div></div></section>' + contact() + footer()

if D['designs3d']:
    _first=D['designs3d'][0]['src']
    _pick=[_ALB[g][k]['src'] for k in range(3) for g in _order if k<len(_ALB[g])][:18]
    _imgs=''.join(f'<a href="3d-designs.html"><img loading="lazy" src="{E(u)}" alt="3D interior design"></a>' for u in _pick)
    _strip=f'<div class="run3d" aria-label="Our latest 3D designs"><div class="track">{_imgs}{_imgs}</div></div>'
    _ix=pages['index.html']
    _ix=_ix.replace('<img loading="lazy" src="img/bedroom-false-ceiling.jpg" alt="Bedroom with false ceiling and wardrobe">',f'<img loading="lazy" src="{E(_first)}" alt="3D design by Home Scape Interiors">',1)
    _btn='<a class="btn p" href="3d-designs.html">See all {} 3D designs</a>'.format(len(D['designs3d']))+(f' <a class="btn g" href="{E(D["design_pdf"])}">Download 3D portfolio (PDF)</a>' if D.get('design_pdf') else '')
    _ix=_ix.replace('<p style="margin-top:24px"><a class="btn p" href="3d-designs.html">View completed 3D designs</a></p></div>\n</div></section>',f'<p style="margin-top:24px">{_btn}</p></div>\n</div>{_strip}</section>'+TIMELINE+MATERIALS,1)
    pages['index.html']=_ix

EPIC_ITEMS=[('2D plans & working drawings','Furniture layouts, elevations and measured drawings your carpenter can build from.'),
('3D designs','Realistic 3D views of every room, so you approve the look before any work starts.'),
('Site supervision','Regular site visits to check measurements, quality and finishing while work is going on.'),
('Paint selection','Colour schemes, finishes and brands chosen for each wall and room.'),
('Electrical selection','Light points, switches, fittings and lighting design planned with the furniture layout.'),
('A to Z interior selection','Laminates, tiles, stone, hardware, handles, lights and fittings – we help you choose everything.')]
def epic_section(short=False):
    items=''.join(f'<div class="ep-i reveal"><span>{i+1:02d}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i,(t,d) in enumerate(EPIC_ITEMS))
    more='' if not short else '<p style="margin-top:22px"><a class="btn g" href="services.html#epic">Know more</a></p>'
    return f'''<section class="band epic-sec" id="epic"><div class="wrap">
<div class="ep-head reveal"><img src="img/epic-logo.png" alt="EPIC Architect Design Studio" width="200" height="153" loading="lazy">
<div><p class="eyebrow">Design &amp; supervision package</p><h2>Buying the materials yourself? <em>We'll design and guide it.</em></h2>
<p class="lead">With our partner studio <b>EPIC Architect Design Studio</b>, you get the full design and expert guidance – while you purchase the materials directly. Ideal if you have your own carpenter or want full control of the budget.</p></div></div>
<div class="ep-grid">{items}</div>
<p class="kn" style="font-weight:700;margin-top:26px">ಎಪಿಕ್ ಆರ್ಕಿಟೆಕ್ಟ್ ಡಿಸೈನ್ ಸ್ಟುಡಿಯೋ – 2D, 3D, ಸೈಟ್ ಸೂಪರ್ವಿಷನ್, ಪೇಂಟ್ & ಎಲೆಕ್ಟ್ರಿಕಲ್ ಸೆಲೆಕ್ಷನ್</p>{more}
</div></section>'''
# ---------- SERVICES ----------
svc_detail = ''.join(f'''<section class="band{' soft' if i%2 else ''}" id="{r['k']}"><div class="wrap split">
{'<img loading="lazy" src="img/'+r['img']+'.jpg" alt="'+r['name']+'">' if i%2==0 else ''}
<div><h2>{r['name']}</h2><p class="lead">{E(r['intro'])}</p><ul class="list">{''.join(f'<li>{E(x)}</li>' for x in r['items'])}</ul><p style="margin-top:22px"><a class="btn g" href="{r['slug']}.html">See {r['name'].lower()} designs</a></p></div>
{'<img loading="lazy" src="img/'+r['img']+'.jpg" alt="'+r['name']+'">' if i%2 else ''}
</div></section>''' for i,r in enumerate(ROOMS))
extra = '''<section class="band dark" id="ceiling"><div class="wrap split"><div><h2>False ceiling & lighting</h2><p class="lead">Gypsum ceilings with cove lights, LED profiles and fan-centre designs – planned with the room layout so the light falls where you need it.</p></div>
<div id="turnkey"><h2>Full home turnkey</h2><p class="lead">One team from design to handover: 3D design, carpentry, ceiling, electrical points for lighting, painting and finishing. One quotation, one point of contact.</p></div></div></section>
'''
pages['services.html'] = head('Interior Design Services in Bangalore – Home Scape Interiors','Modular kitchens, wardrobes, TV units, pooja units, false ceilings, bathroom vanities and full home turnkey interiors in Bangalore. Free site visit and 3D design.','services.html') + header('services.html') + \
 page_hero('living-foyer','Services','Our services','Everything your home needs – from one wardrobe to complete turnkey interiors.') + \
 f'<section class="band soft"><div class="wrap"><h2>How we work</h2>{STEPS}</div></section>' + svc_detail + extra + epic_section() + contact() + footer()
pages['index.html']=pages['index.html'].replace('<!--EPIC_HOME-->',epic_section(True))

# ---------- REVIEWS ----------
if D['reviews']:
    rv = '<div class="revs">'+''.join(rev(r) for r in D['reviews'])+'</div>'
else:
    rv = '<div class="empty" style="margin-top:20px"><h3>Client stories coming soon</h3><p>We are adding photos and words from the families whose homes we have finished. Until then, read what clients say about us on Google.</p></div>'
pages['reviews.html'] = head('Client Reviews – Home Scape Interiors Bangalore',f'Read client reviews of Home Scape Interiors – rated {D["google_rating"]} on Google. Homes finished across Bangalore.','reviews.html') + header('reviews.html') + \
 page_hero('pooja-unit-backlit','Reviews','What our clients say','Real families, real homes. Rated '+D['google_rating']+' on Google.') + \
 f'<section class="band"><div class="wrap">{rating_box()}{rv}</div></section>' + contact() + footer()

# ---------- ROOM PAGES ----------
for r in ROOMS:
    ph = [p for p in D['photos'] if p['room']==r['k']]
    g = f'<div class="gal">{"".join(fig(p) for p in ph)}</div>' if ph else ''
    pages[r['slug']+'.html'] = head(f"{r['h1']} – Home Scape Interiors", f"{r['h1']}. {r['intro'][:120]} Free site visit and free 3D design.", r['slug']+'.html', r['img']) + schema() + \
     '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in r['faq']]})+'</script>\n' + header(r['slug']+'.html') + \
     page_hero(r['img'], r['name'], r['h1'], r['intro'], r['kn']) + f'''
<section class="band"><div class="wrap split"><div><h2>What we do</h2><ul class="list">{''.join(f'<li>{E(x)}</li>' for x in r['items'])}</ul>
<p style="margin-top:24px"><a class="btn p" href="#contact">Free site visit for my {r['name'].lower()}</a></p></div>
<img loading="lazy" src="img/{r['img']}.jpg" alt="{E(r['name'])} design by Home Scape Interiors"></div></section>
{f'<section class="band soft"><div class="wrap"><div class="head"><div><h2>{r["name"]} projects</h2><p class="lead">Finished work from homes in Bangalore.</p></div><a class="more" href="photos.html">All photos →</a></div>{g}</div></section>' if g else ''}
<section class="band"><div class="wrap"><h2>How it works</h2>{STEPS}</div></section>
<section class="band soft"><div class="wrap faq"><h2>Questions</h2>{faq(r['faq'])}</div></section>
<section class="band"><div class="wrap"><h2>Other rooms</h2><div class="rooms">{''.join(f'<a href="{o["slug"]}.html"><img loading="lazy" src="img/{o["img"]}.jpg" alt=""><span>{o["name"]}<small>See designs →</small></span></a>' for o in ROOMS if o is not r)}</div></div></section>
''' + contact() + footer()

out_dir=os.path.dirname(os.path.abspath(__file__))

# ---------- OFFER LANDING PAGE ----------
_ofr_rooms=[('living','Living room'),('kitchen','Modular kitchen'),('bedroom','Bedroom & wardrobes'),('pooja','Pooja unit'),('bath','Bathroom & utility')]
def _ofr_slides(room):
    ph=[p for p in D['photos'] if p['room']==room] or D['photos'][:3]
    return ''.join(f'<figure data-src="{E(p["src"])}" data-cap="{E(p["t"])}"><img loading="lazy" src="{E(p["src"])}" alt="{E(p["t"])} – Home Scape Interiors"><figcaption>{E(p["t"])}</figcaption></figure>' for p in ph)
_ofr_tabs=''.join(f'<button type="button" role="tab" aria-selected="{"true" if i==0 else "false"}" data-t="{k}">{n}</button>' for i,(k,n) in enumerate(_ofr_rooms))
_ofr_panes=''.join(f'<div class="o-track" data-p="{k}"{"" if i==0 else " hidden"}>{_ofr_slides(k)}</div>' for i,(k,n) in enumerate(_ofr_rooms))
_ofr_revs=''.join(rev(r) for r in D['reviews'][:3])
pages['offer.html']=head('New Year & Sankranti Offer – Up to 10% OFF Home Interiors | Home Scape Interiors','New Year & Sankranti offer: up to 10% off your overall interior project with Home Scape Interiors, Bangalore. Free site visit, free 3D design, item-wise quotation and complimentary furniture lighting. Studio in Kogilu, Yelahanka.','offer.html')+schema()+header('offer.html')+f"""
<section class="o-hero"><div class="slides"><img src="img/living-foyer.jpg" alt="Living room interior by Home Scape Interiors" fetchpriority="high"><img src="img/bedroom-false-ceiling.jpg" alt="" loading="lazy"><img src="img/modular-kitchen.jpg" alt="" loading="lazy"><img src="img/tv-wall-panel.jpg" alt="" loading="lazy"></div>
<div class="wrap o-grid"><div class="o-copy">
<span class="o-badge"><i></i>New Year &amp; Sankranti Offer · Up to 10% OFF</span>
<h1>Your Bangalore home.<br><em>Designed, built</em> &amp; handed over.</h1>
<p class="kn">ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ ಹಬ್ಬದ ಪ್ರಯುಕ್ತ – ಪೂರ್ತಿ ಪ್ರಾಜೆಕ್ಟ್ ಮೇಲೆ 10% ವರೆಗೆ ರಿಯಾಯಿತಿ</p>
<p class="lead">End-to-end interiors for apartments and independent houses – one team from 3D design to installation, without you running around.</p>
<div class="o-cta"><a class="btn p" href="#book">Book free 3D design</a><a class="btn w" href="tel:+{WA}">Call {PH}</a></div>
</div>{form('Claim up to 10% OFF')}</div></section>

<section class="o-usp"><div class="wrap">
<div><span class="o-ic">⌂</span><b>Free site visit</b><small>Anywhere in Bangalore</small></div>
<div><span class="o-ic">◈</span><b>Free 3D design</b><small>See it before we build</small></div>
<div><span class="o-ic">₹</span><b>Item-wise quotation</b><small>Clear, easy to compare</small></div>
<div><span class="o-ic">✦</span><b>Furniture lighting</b><small>Complimentary with our units</small></div>
<div><span class="o-ic">★</span><b>{D["google_rating"]} on Google</b><small>Real client reviews</small></div>
</div></section>

<section class="o-offer" id="offer"><div class="wrap">
<div class="o-card">
<span class="o-tag">New Year &amp; Sankranti Festive Offer</span>
<div class="o-big"><small>Up to</small><b>10<sup>%</sup> OFF</b><span>on your overall interior project</span><p class="kn">ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ ಹಬ್ಬದ ಆಫರ್</p></div>
<div class="o-items">
<div><b>FREE</b><span>3D design of every room</span></div><i>+</i>
<div><b>FREE</b><span>Site visit &amp; measurement</span></div><i>+</i>
<div><b>FREE</b><span>Furniture lighting, channels &amp; profiles</span></div>
</div>
<p class="o-more">Also included: transportation, installation and deep cleaning before handover.</p>
<p class="o-tc">*Offer valid till Sankranti. Discount of up to 10% depends on the final project scope and value, confirmed in your quotation.</p>
<a class="btn w" href="#book">Book now →</a>
</div></div></section>

<section class="band" id="designs"><div class="wrap">
<div class="head"><div><h2>Designs from homes we have finished</h2><p class="lead">Real Home Scape projects in Bangalore – pick a room.</p></div></div>
<div class="o-tabs" role="tablist">{_ofr_tabs}</div>
{_ofr_panes}
</div></section>

<section class="band soft"><div class="wrap">
<div class="head"><div><h2>How it works</h2><p class="lead">Four simple steps from first call to handover.</p></div></div>
<div class="o-steps">
<div><span>01</span><h3>Call or WhatsApp</h3><p>Tell us your home type, size and rooms.</p></div>
<div><span>02</span><h3>Free site visit</h3><p>Our designer measures your home.</p></div>
<div><span>03</span><h3>Free 3D design</h3><p>See every room and change anything.</p></div>
<div><span>04</span><h3>Build &amp; handover</h3><p>Factory work, installation and deep cleaning.</p></div>
</div></div></section>

<section class="band"><div class="wrap">
<div class="head"><div><h2>What our clients say</h2><p class="lead">Rated {D["google_rating"]} on Google.</p></div><a class="more" href="reviews.html">All reviews →</a></div>
<div class="revs">{_ofr_revs}</div>
</div></section>

<section class="band o-final" id="book"><div class="wrap o-grid">
<div><h2>Book before Sankranti – <em>up to 10% OFF</em></h2>
<p class="kn">30 ಸೆಕೆಂಡ್ ಫಾರ್ಮ್ ತುಂಬಿ – ನಮ್ಮ ಡಿಸೈನರ್ ನಿಮಗೆ ಕಾಲ್ ಮಾಡ್ತಾರೆ.</p>
<p class="lead">Studio on Kogilu Main Road, Yelahanka. We visit homes across Bangalore.</p></div>
{form('Book your FREE site visit')}
</div></section>
<script>document.querySelectorAll('.o-tabs').forEach(t=>t.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;t.querySelectorAll('button').forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('.o-track').forEach(p=>p.hidden=p.dataset.p!==b.dataset.t)}}))</script>
"""+footer()
for n,s in pages.items(): open(os.path.join(out_dir,n),'w').write(s)
# sitemap + robots
open(os.path.join(out_dir,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{"" if n=="index.html" else n}</loc></url>' for n in pages)+'</urlset>\n')
open(os.path.join(out_dir,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\n\n# AI search & answer engines are welcome\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\nUser-agent: ChatGPT-User\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: Claude-SearchBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\nUser-agent: Bingbot\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
print('built', len(pages), 'pages')

# ---------- PROJECTS (auto from projects/<folder>/) ----------
import re, glob, shutil, urllib.parse
IMG_EXT=('.jpg','.jpeg','.png','.webp'); VID_EXT=('.mp4','.webm','.mov','.m4v')
def slugify(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-') or 'project'
meta={}
for f in glob.glob(os.path.join(_dir,'content','projects','*.json')):
    try:
        m=json.load(open(f)); meta[m.get('folder','').strip().lower()]=m
    except Exception as e: print('skip',f,e)
try:
    from PIL import Image, ImageOps
except Exception: Image=None
projects=[]
pdir=os.path.join(_dir,'projects')
for d in sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []:
    full=os.path.join(pdir,d)
    if not os.path.isdir(full): continue
    files=sorted(os.listdir(full), key=lambda x:x.lower())
    imgs=[x for x in files if x.lower().endswith(IMG_EXT)]
    vids=[x for x in files if x.lower().endswith(VID_EXT)]
    if not imgs and not vids: continue
    m=meta.get(d.strip().lower(),{})
    slug=slugify(d); gen=os.path.join(_dir,'_gen',slug); os.makedirs(gen,exist_ok=True)
    out=[]
    for i,x in enumerate(imgs):
        dst=os.path.join(gen,f'{i+1:03d}.jpg')
        if not os.path.exists(dst):
            if Image:
                try:
                    im=ImageOps.exif_transpose(Image.open(os.path.join(full,x))).convert('RGB'); im.thumbnail((1600,1600)); im.save(dst,quality=80,progressive=True)
                except Exception as e: print('img fail',x,e); continue
            else: shutil.copy(os.path.join(full,x),dst)
        out.append(f'_gen/{slug}/{i+1:03d}.jpg')
    vv=['projects/'+urllib.parse.quote(d)+'/'+urllib.parse.quote(x) for x in vids]
    cover=m.get('cover') or (out[0] if out else '')
    projects.append(dict(slug=slug,title=m.get('title') or d,area=m.get('area',''),kind=m.get('type',''),desc=m.get('description',''),cover=cover,imgs=out,vids=vv,order=m.get('order',0)))
projects.sort(key=lambda p:(-int(p['order'] or 0),p['title']))

def pcard(p):
    sub=' · '.join(x for x in [p['kind'],p['area']] if x)
    return f'<a class="pcard" href="project-{p["slug"]}.html"><img loading="lazy" src="{E(p["cover"])}" alt="{E(p["title"])}"><div><h3>{E(p["title"])}</h3><p>{E(sub)}</p><small>{len(p["imgs"])} photos{f" · {len(p["vids"])} videos" if p["vids"] else ""}</small></div></a>'

plist = '<div class="pgrid">'+''.join(pcard(p) for p in projects)+'</div>' if projects else '<div class="empty"><h3>Projects are being added</h3><p>Full photo and video stories of our finished homes will appear here soon.</p></div>'
pages_p={}
pages_p['projects.html']=head('Completed Projects – Home Scape Interiors Bangalore','Completed home interior projects by Home Scape Interiors across Bangalore – photos and videos of each home.','projects.html')+header('projects.html')+page_hero('kids-bedroom' if True else '','Completed projects','Completed projects','Each home, its own story – photos and videos from start to finish.')+f'<section class="band"><div class="wrap">{plist}</div></section>'+contact()+footer()
for p in projects:
    sub=' · '.join(x for x in [p['kind'],p['area']] if x)
    gal=''.join(f'<figure data-src="{s}" data-cap="{E(p["title"])}" data-room=""><img loading="lazy" src="{s}" alt="{E(p["title"])} – photo {i+1}"></figure>' for i,s in enumerate(p['imgs']))
    vids=''.join(f'<article class="vid"><video controls preload="metadata" playsinline><source src="{v}"></video></article>' for v in p['vids'])
    others=[o for o in projects if o is not p][:3]
    pages_p[f'project-{p["slug"]}.html']=head(f'{p["title"]} – Home Scape Interiors',f'{p["title"]}{(" – "+sub) if sub else ""}. Interior project by Home Scape Interiors, Bangalore. {p["desc"][:120]}',f'project-{p["slug"]}.html')+header('projects.html')+ \
     f'<section class="ph"><img src="{E(p["cover"])}" alt=""><div class="wrap"><div class="crumb"><a href="index.html">Home</a> / <a href="projects.html">Projects</a></div><h1>{E(p["title"])}</h1>{f"<p class=lead>{E(sub)}</p>" if sub else ""}</div></section>'+ \
     (f'<section class="band"><div class="wrap"><p class="lead" style="max-width:75ch">{E(p["desc"])}</p></div></section>' if p['desc'] else '')+ \
     (f'<section class="band soft"><div class="wrap"><h2>Photos</h2><div class="gal pg">{gal}</div></div></section>' if gal else '')+ \
     (f'<section class="band"><div class="wrap"><h2>Videos</h2><div class="vids">{vids}</div></div></section>' if vids else '')+ \
     (f'<section class="band soft"><div class="wrap"><div class="head"><div><h2>More projects</h2></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{"".join(pcard(o) for o in others)}</div></div></section>' if others else '')+contact()+footer()
for n,s in pages_p.items(): open(os.path.join(out_dir,n),'w').write(s)
# add projects strip to home + sitemap
if projects:
    h=open(os.path.join(out_dir,'index.html')).read()
    strip=f'<section class="band"><div class="wrap"><div class="head"><div><h2>Completed projects</h2><p class="lead">Every home, its own story.</p></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{"".join(pcard(p) for p in projects[:6])}</div></div></section>\n'
    h=h.replace('<section class="band soft"><div class="wrap">\n<div class="head"><div><h2>Completed project photos</h2>',strip+'<section class="band soft"><div class="wrap">\n<div class="head"><div><h2>Completed project photos</h2>',1)
    open(os.path.join(out_dir,'index.html'),'w').write(h)
allp=list(pages)+list(pages_p)
open(os.path.join(out_dir,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{"" if n=="index.html" else n}</loc></url>' for n in allp)+'</urlset>\n')
print('projects',len(projects))

# ---------- SEO: AREA + COST PAGES ----------
ZONES=[
 dict(slug='interior-designers-north-bangalore',name='North Bangalore',img='living-foyer',
  areas=['Yelahanka','Kogilu','Hebbal','Jakkur','Thanisandra','Hennur','Sahakara Nagar','Vidyaranyapura','Mattikere','Sultan Palya','RT Nagar','Devanahalli','Bagalur','Jalahalli','Kodigehalli','Hunasamaranahalli'],
  intro='Our studio is on Kogilu Main Road, Yelahanka – so North Bangalore is home ground for us. We reach most sites in North Bangalore within a short drive, which means quicker site visits, faster measurements and closer supervision while work is going on.',
  proj=['luxury-3bhk-apartment','vidyaranyapura-home','mattikere-home','sultan-palya-home'],
  faq=[('Is your office near Yelahanka?','Yes. Our studio is on 4th Cross Main, Kogilu Main Road, near Sangita Mobiles, Kogilu, Yelahanka – you are welcome to visit and see materials.'),
       ('Do you work on new apartments near the airport road?','Yes – new apartments and villas around Hebbal, Thanisandra, Hennur, Devanahalli and Bagalur. We can start planning as soon as you get your keys.')]),
 dict(slug='interior-designers-east-bangalore',name='East Bangalore',img='modular-kitchen',
  areas=['Whitefield','KR Puram','Marathahalli','Mahadevapura','Brookefield','Kadugodi','Varthur','Bellandur','Sarjapur Road','Hoodi','Hoskote','Indiranagar','CV Raman Nagar'],
  intro='From apartments in Whitefield and Marathahalli to independent houses in Hoskote, we design and build complete interiors across East Bangalore – homes as well as offices and commercial spaces.',
  proj=['living-and-study-room-project','living-room-and-tv-unit-project'],
  faq=[('Do you do office and commercial interiors in Whitefield?','Yes. Along with homes, we design offices, studios and commercial spaces – planning, furniture, false ceiling, lighting and finishing.'),
       ('Do you visit Hoskote and Sarjapur Road?','Yes – the free site visit covers these areas too.')]),
 dict(slug='interior-designers-south-bangalore',name='South Bangalore',img='bedroom-false-ceiling',
  areas=['Jayanagar','JP Nagar','BTM Layout','HSR Layout','Koramangala','Banashankari','Basavanagudi','Electronic City','Bannerghatta Road','Kanakapura Road','Hulimavu','Begur','Uttarahalli'],
  intro='We design and execute full home interiors across South Bangalore – modular kitchens, wardrobes, pooja units, false ceilings and complete homes, for apartments, independent houses and villas.',
  proj=[],
  faq=[('Do you take projects in Electronic City and Kanakapura Road?','Yes. We visit homes across South Bangalore for a free site visit and free 3D design.'),
       ('Can you renovate an older independent house in Jayanagar or Basavanagudi?','Yes – we can redo kitchens, wardrobes, ceilings and lighting in older homes, room by room or all together.')]),
 dict(slug='interior-designers-west-bangalore',name='West Bangalore',img='pooja-unit-backlit',
  areas=['Rajajinagar','Malleshwaram','Yeshwanthpur','Vijayanagar','Basaveshwaranagar','Nagarbhavi','Kengeri','RR Nagar','Peenya','Tumkur Road','8th Mile','Nelamangala','Magadi Road'],
  intro='From Malleshwaram and Rajajinagar to the new apartments on Tumkur Road and 8th Mile, we create complete home interiors across West Bangalore with a free site visit and free 3D design.',
  proj=['8th-mile-home'],
  faq=[('Do you work near Tumkur Road and 8th Mile?','Yes – we have completed a home at 8th Mile and take projects all along Tumkur Road.'),
       ('Do you do independent houses in Vijayanagar and Nagarbhavi?','Yes – apartments, independent houses and villas.')]),
]
PBY={p['slug']:p for p in projects}
BLR=[p for p in projects if p['slug'] not in ('davangere-independent-house','hale-kere-home','harapanahalli-home')]
def faqschema(items): return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]},ensure_ascii=False)+'</script>\n'
def chips_html(lst): return '<ul class="list" style="columns:2;max-width:640px">'+''.join(f'<li>{E(a)}</li>' for a in lst)+'</ul>'
COST_LINE='From smart-budget homes to luxury – the cost depends on your home size, rooms and finishes. Get an item-wise quotation in 2 minutes on our website.'
seo={}
zlinks=''.join(f'<a href="{z["slug"]}.html"><img loading="lazy" src="img/{z["img"]}.jpg" alt="Interior designers in {z["name"]}"><span>{z["name"]}<small>{E(", ".join(z["areas"][:4]))} …</small></span></a>' for z in ZONES)
for z in ZONES:
    pp=[PBY[k] for k in z['proj'] if k in PBY] or BLR[:3]
    ptitle='Our projects in '+z['name'] if any(k in PBY for k in z['proj']) else 'Recent projects across Bangalore'
    others=''.join(f'<a href="{o["slug"]}.html"><img loading="lazy" src="img/{o["img"]}.jpg" alt=""><span>{o["name"]}<small>See areas →</small></span></a>' for o in ZONES if o is not z)
    f=z['faq']+[('How much does interior design cost?','The cost depends on your home size, the rooms you choose and the finishes – from smart-budget homes up to luxury. Get an item-wise quotation in 2 minutes on our website. You get an item-wise quotation after the free site visit.'),('Is the site visit really free?','Yes. The site visit, measurements and 3D design are free. You decide after seeing the design and quotation.')]
    seo[z['slug']+'.html']=head(f'Interior Designers in {z["name"]} – Home Scape Interiors',f'Interior designers in {z["name"]} – {", ".join(z["areas"][:5])}. Free site visit, free 3D design and an instant item-wise quotation.',z['slug']+'.html',z['img'])+schema()+faqschema(f)+header('')+ \
     page_hero(z['img'],'Areas we serve',f'Interior designers in {z["name"]}',z['intro'])+f"""
<section class="band"><div class="wrap split"><div><h2>Areas we cover in {z['name']}</h2>{chips_html(z['areas'])}
<p style="margin-top:18px">Don't see your area? We visit homes all over Bengaluru – just call or WhatsApp {PH}.</p>
<p style="margin-top:20px"><a class="btn p" href="#contact">Book a free site visit</a></p></div>
<div><h2>What you get</h2><ul class="list"><li>Free site visit and measurements</li><li>Free 3D design before work starts</li><li>Clear item-wise quotation</li><li>Architect and interior designer in one team (with EPIC Architect Design Studio)</li><li>Written warranty</li><li>{E(COST_LINE)}</li></ul></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><div><h2>{ptitle}</h2></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{''.join(pcard(p) for p in pp)}</div></div></section>
<section class="band"><div class="wrap"><h2>Rooms we design</h2><div class="rooms">{rooms_tiles}</div></div></section>
<section class="band soft"><div class="wrap faq"><h2>Questions from {z['name']} homeowners</h2>{faq(f)}</div></section>
<section class="band"><div class="wrap"><h2>Other areas of Bangalore</h2><div class="rooms">{others}</div></div></section>
"""+contact()+footer()
hub_faq=[('Which areas of Bangalore do you cover?','All of Bengaluru – North, East, South and West. Our studio is in Kogilu, Yelahanka, and our team travels across the city for site visits and execution.'),
 ('How much does home interior cost in Bangalore?','From smart-budget homes up to luxury interiors – the cost depends on home size, rooms and finishes. Get an item-wise quotation in 2 minutes on our website.'),
 ('Do you work outside Bangalore?','Our focus is Bengaluru. For other places, call us and we will tell you honestly whether we can take it up.')]
seo['interior-designers-bangalore.html']=head('Interior Designers in Bangalore – Areas We Serve | Home Scape Interiors','Interior designers in Bangalore serving North, East, South and West Bengaluru. Free site visit, free 3D design and an instant item-wise quotation.','interior-designers-bangalore.html','og')+schema()+faqschema(hub_faq)+header('')+ \
 page_hero('tv-wall-panel','Areas we serve','Interior designers across Bangalore','From our studio in Kogilu, Yelahanka, we design and build homes all over Bengaluru – apartments, independent houses, villas and offices.')+f"""
<section class="band"><div class="wrap"><h2>Choose your area</h2><div class="rooms">{zlinks}</div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><div><h2>Completed projects</h2></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{''.join(pcard(p) for p in BLR[:6])}</div></div></section>
<section class="band"><div class="wrap faq"><h2>Questions</h2>{faq(hub_faq)}</div></section>
"""+contact()+footer()
cost_faq=[('What is the starting cost for full home interiors?','It depends on your home size, the rooms you choose and the finishes. Use our instant quotation page to see an item-wise estimate for your own home in 2 minutes. There is no fixed upper limit – luxury homes are planned to the client\'s budget.'),
 ('Why do two quotations for the same flat look so different?','Because of materials and scope: plywood grade, laminate or acrylic or veneer finish, hardware brand, how many wardrobes and lofts, false ceiling area and lighting. Always compare item by item.'),
 ('Can I do interiors in stages?','Yes. Many clients start with the kitchen and wardrobes and add the TV unit, pooja unit and ceiling later.'),
 ('Do you give a written quotation?','Yes – an item-wise quotation after the free site visit and 3D design, so you know exactly what you are paying for.')]
FACT=[('Home size and rooms','A 2BHK, 3BHK or villa – and whether you do every room or only the kitchen and wardrobes.'),('Materials','Plywood grade, board type and wet-area materials for kitchens and bathrooms.'),('Finishes','Laminate, acrylic, veneer, lacquer and glass – each has a different price and look.'),('Hardware','Hinges, channels, baskets and fittings – standard or premium brands.'),('False ceiling and lighting','Area of ceiling, cove lights, profile lights and fittings.'),('Custom and luxury work','Panelling, backlit units, special stone, wallpaper and loose furniture.')]
seo['interior-design-cost-bangalore.html']=head('Interior Design Cost in Bangalore – Item-wise Rates | Home Scape Interiors','How much do home interiors cost in Bangalore? From smart-budget homes to luxury. What changes the price, and how to get an item-wise quotation.','interior-design-cost-bangalore.html','modular-kitchen')+schema()+faqschema(cost_faq)+header('')+ \
 page_hero('modular-kitchen','Cost guide','Interior design cost in Bangalore','From smart-budget homes to luxury – here is what decides the price. Get your item-wise quotation in 2 minutes.')+f"""
<section class="band"><div class="wrap"><h2>What decides the cost</h2><div class="why">{''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in FACT)}</div>
<p class="lead" style="margin-top:24px;max-width:70ch">Every home is different, so we don't give one fixed rate. After a free site visit we prepare a 3D design and an item-wise quotation that matches your budget.</p>
<p style="margin-top:18px"><a class="btn p" href="quote.html">Get instant quotation</a></p></div></section>
<section class="band soft"><div class="wrap"><h2>Rooms</h2><div class="rooms">{rooms_tiles}</div></div></section>
<section class="band"><div class="wrap faq"><h2>Cost questions</h2>{faq(cost_faq)}</div></section>
<section class="band soft"><div class="wrap"><h2>Areas we serve</h2><div class="rooms">{zlinks}</div></div></section>
"""+contact()+footer()

# ---------- COST CALCULATOR ----------
CALC={'2BHK':{'Basic':(7,9),'Premium':(9,12),'Luxury':(12,None)},
      '3BHK':{'Basic':(8,10),'Premium':(12,15),'Luxury':(15,20)}}
def calc_widget():
    data=json.dumps(CALC)
    return f'''<div class="calc reveal" data-wa="{WA}" data-rates='{E(data)}'>
<div class="c-step"><p class="c-q"><span>1</span> Size of your home</p><div class="c-opts" data-k="size">
<button type="button" aria-pressed="true" data-v="2BHK"><b>2BHK</b><small>Apartment / house</small></button>
<button type="button" aria-pressed="false" data-v="3BHK"><b>3BHK</b><small>Apartment / house</small></button>
<button type="button" aria-pressed="false" data-v="4BHK+"><b>4BHK / Villa</b><small>Custom quote</small></button></div></div>
<div class="c-step"><p class="c-q"><span>2</span> Finish you like</p><div class="c-opts" data-k="finish">
<button type="button" aria-pressed="true" data-v="Basic"><b>Basic</b><small>Smart, durable, value for money</small></button>
<button type="button" aria-pressed="false" data-v="Premium"><b>Premium</b><small>Better finishes, more detailing</small></button>
<button type="button" aria-pressed="false" data-v="Luxury"><b>Luxury</b><small>Theme-based, statement design</small></button></div></div>
<div class="c-out"><p class="c-lbl">Estimated full home interiors</p><p class="c-val" aria-live="polite">₹7 – 9 Lakh</p>
<p class="c-note">Indicative range for complete home interiors. Luxury price depends on the theme. Your exact item-wise quote comes after a FREE site visit and FREE 3D design.</p>
<a class="btn p c-wa" href="#">Get my exact quote on WhatsApp</a></div>
</div>'''
seo['interior-cost-calculator.html']=head('Interior Cost Calculator Bangalore – 2BHK & 3BHK | Home Scape Interiors','Estimate your home interior cost in Bangalore. Get an item-wise quotation in 2 minutes – Basic, Medium, Premium and PU packages. Free site visit and 3D design.','interior-cost-calculator.html','modular-kitchen')+schema()+header('')+ \
 page_hero('living-foyer','Cost calculator','Interior cost calculator','Pick your home size and finish – see your estimated budget in seconds.')+'<section class="calc-cta"><div class="wrap"><div><b>Want an item-wise quotation?</b><span>Kitchen, wardrobes, TV unit, ceiling – sq ft × rate, with PDF</span></div><a class="btn p" href="quote.html">Get instant quotation →</a></div></section>'+ \
 f'<section class="band"><div class="wrap">{calc_widget()}</div></section><section class="band soft"><div class="wrap"><h2>Want the full breakdown?</h2><p class="lead">See what changes the price – materials, finishes, hardware and lighting.</p><p><a class="btn g" href="interior-design-cost-bangalore.html">Read the cost guide</a></p></div></section>'+contact()+footer()

# ---------- HYPER-LOCAL PAGES (North Bangalore, near studio) ----------
LOCAL=[
 ('kogilu','Kogilu','living-foyer','Our studio is right here on Kogilu Main Road (4th Cross Main, near Sangita Mobiles). If your home is in Kogilu, you can walk in, see laminates, hardware and finishes, and meet the designer the same day.','a few minutes',['Kogilu Layout','Kogilu Cross','Agrahara Layout','Bellahalli','Yelahanka New Town']),
 ('yelahanka','Yelahanka','modular-kitchen','Yelahanka is home ground for us – our studio is on Kogilu Main Road. We design new independent houses, BDA layout homes and apartments across Yelahanka Old Town, New Town and Puttenahalli.','about 5–10 minutes',['Yelahanka New Town','Yelahanka Old Town','Puttenahalli','Attur Layout','Doddaballapur Road','Allalasandra']),
 ('hebbal','Hebbal','bedroom-false-ceiling','Hebbal has many new apartments and independent houses. From our Yelahanka studio we reach Hebbal quickly for site visits, measurements and regular supervision during work.','about 20 minutes',['Hebbal Kempapura','Kodigehalli','Sahakara Nagar','Bhadrappa Layout','Ganganagar']),
 ('jakkur','Jakkur','tv-wall-panel','Jakkur sits between our studio and Hebbal. We take up full home interiors for new houses and apartments around Jakkur, Jakkur Plantation and Amruthahalli.','about 10–15 minutes',['Jakkur Plantation','Amruthahalli','Byatarayanapura','GKVK Layout','Shivarama Karanth Nagar']),
 ('thanisandra','Thanisandra','modular-kitchen','Thanisandra and Hennur have a lot of new apartments. We plan modular kitchens, wardrobes and full home interiors so you can move in soon after you get the keys.','about 20 minutes',['Thanisandra Main Road','Hegde Nagar','Rachenahalli','Hennur','Kothanur']),
 ('vidyaranyapura','Vidyaranyapura','bedroom-false-ceiling','We have completed a home in Vidyaranyapura and take up independent houses and apartments across the area – full homes or only the kitchen and wardrobes.','about 15 minutes',['BEL Layout','Doddabettahalli','Singapura','Nanjappa Layout','MS Palya']),
 ('devanahalli','Devanahalli','living-foyer','Many families are building new independent houses and villas around Devanahalli and the airport road. We plan interiors early so carpentry, electrical and false ceiling fit together.','about 20–25 minutes',['Devanahalli Town','Airport Road','Chikkajala','Vidyanagar Cross','Sadahalli']),
 ('bagalur','Bagalur','tv-wall-panel','Bagalur is close to our Kogilu studio. We design new independent houses and villa projects around Bagalur and Bagalur Cross.','about 10–15 minutes',['Bagalur Cross','Bagalur Main Road','Kannur','Hunasamaranahalli','Byrathi']),
]
north=[z for z in ZONES if z['name']=='North Bangalore'][0]
local_links=''.join(f'<a href="interior-designers-{k}.html"><span>{n}<small>Interior designers in {n} →</small></span></a>' for k,n,*_ in LOCAL)
for k,n,img,intro,dist,near in LOCAL:
    slug=f'interior-designers-{k}.html'
    f=[(f'Do you have an office near {n}?',f'Yes. Our studio is on 4th Cross Main, Kogilu Main Road, near Sangita Mobiles, Kogilu, Yelahanka – {dist} from {n}. You are welcome to visit and see materials.'),
       (f'How much do home interiors cost in {n}?','The cost depends on home size, rooms and finishes. You get an item-wise quotation after the free site visit and free 3D design.'),
       ('Can I do only the kitchen and wardrobes first?','Yes. Many clients start with the modular kitchen and wardrobes and add the TV unit, pooja unit and false ceiling later.'),
       (f'Do you do new independent houses in {n}?','Yes – most of our work is new independent houses, plus apartments and villas. It helps to meet us before the electrical and false ceiling work starts.'),
       ('Is the site visit really free?','Yes. The site visit, measurements and 3D design are free. You decide after seeing the design and quotation.')]
    if k in ('yelahanka','kogilu'):
        f.insert(0,(f'Who are good interior designers near {n}?',f'Home Scape Interiors is an interior design studio located in {n} area itself – on Kogilu Main Road, Yelahanka, Bengaluru 560064. It is rated {D["google_rating"]} on Google, has completed 77+ homes, and offers a free site visit and free 3D design for homes in {n}.'))
    pp=[PBY[x] for x in north['proj'] if x in PBY] or BLR[:3]
    _t=f'Interior Designers in {n}, Bangalore – Home Scape Interiors' if k not in ('yelahanka','kogilu') else f'Best Interior Designers in {n} – Studio on Kogilu Main Road | Home Scape Interiors'
    seo[slug]=head(_t,f'Interior designers in {n}, Bangalore – studio on Kogilu Main Road, Yelahanka ({dist} away). Free site visit, free 3D design and an instant item-wise quotation.',slug,img)+schema()+faqschema(f)+header('')+ \
     page_hero(img,'North Bangalore',f'Interior designers in {n}',intro)+f"""
<section class="band"><div class="wrap split"><div><h2>Close to you in {n}</h2>
<p class="lead">Our studio is {dist} from {n}. That means quicker site visits, faster measurements and closer supervision while the work is going on.</p>
<h3 style="margin-top:20px">Nearby areas we cover</h3>{chips_html(near)}
<p style="margin-top:20px"><a class="btn p" href="#contact">Book a free site visit in {n}</a></p></div>
<div><h2>What you get</h2><ul class="list"><li>Free site visit and measurements at your {n} home</li><li>Free 3D design before work starts</li><li>Clear item-wise quotation – no hidden cost</li><li>Architect and interior designer in one team (with EPIC Architect Design Studio)</li><li>Site supervision until handover</li><li>Written warranty</li><li>{E(COST_LINE)}</li></ul></div></div></section>
<section class="band soft"><div class="wrap"><h2>How it works</h2><div class="why">
<div><h3>1. Free site visit</h3><p>We visit your {n} home, take measurements and understand how your family uses each room.</p></div>
<div><h3>2. Free 3D design</h3><p>See your kitchen, wardrobes, TV unit and ceiling in 3D before any work starts.</p></div>
<div><h3>3. Item-wise quote</h3><p>Every item, material and finish listed with its price – you choose what fits your budget.</p></div>
<div><h3>4. Build and handover</h3><p>Factory-finished modules, on-site carpentry and supervision until the keys are handed back to you.</p></div></div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><h2>Recent projects in North Bangalore</h2></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{''.join(pcard(p) for p in pp)}</div></div></section>
<section class="band soft"><div class="wrap"><h2>Rooms we design</h2><div class="rooms">{rooms_tiles}</div></div></section>
<section class="band"><div class="wrap faq"><h2>Questions from {n} homeowners</h2>{faq(f)}</div></section>
<section class="band soft"><div class="wrap"><h2>Other nearby areas</h2><div class="rooms local">{local_links}</div>
<p style="margin-top:16px"><a class="more" href="interior-designers-north-bangalore.html">All of North Bangalore →</a></p></div></section>
"""+contact()+footer()
seo['interior-designers-north-bangalore.html']=seo['interior-designers-north-bangalore.html'].replace('<section class="band"><div class="wrap"><h2>Other areas of Bangalore</h2>','<section class="band soft"><div class="wrap"><h2>Near our Kogilu studio</h2><div class="rooms local">'+local_links+'</div></div></section>\n<section class="band"><div class="wrap"><h2>Other areas of Bangalore</h2>',1)

# ---------- HOME DESIGN / ARCHITECT PAGE (North Bangalore) ----------
arch_faq=[('Do you do home design in North Bangalore?','Yes. With our partner studio EPIC Architect Design Studio we plan homes in Yelahanka, Kogilu, Hebbal, Jakkur, Thanisandra, Devanahalli and across North Bangalore – 2D layouts, 3D design and full interior planning.'),
 ('Can you design only, and I get the work done myself?','Yes. EPIC works as a design consultancy – 3D design, 2D drawings, cut lists and site supervision. You can buy materials yourself and we guide the carpenters, or Home Scape Interiors can execute everything.'),
 ('Can I see my home before work starts?','Yes – you see your rooms in realistic 3D before a single board is cut, so changes happen on screen, not on site.'),
 ('Where is your office?','Our studio is on Kogilu Main Road, Yelahanka, Bangalore 560064 – you can visit and see materials.')]
seo['house-design-architects-north-bangalore.html']=head('Home Design & Architects in North Bangalore – 3D & 2D House Design | Home Scape Interiors','Home architecture and house design in North Bangalore – 2D layouts, realistic 3D design, cut lists and site supervision with EPIC Architect Design Studio. Studio in Kogilu, Yelahanka.','house-design-architects-north-bangalore.html','living-foyer')+schema()+faqschema(arch_faq)+header('')+ \
 page_hero('living-foyer','Home design','Home design and architects in North Bangalore','Plan your house properly before you spend on it – 2D layouts, realistic 3D design and site supervision, from our studio in Kogilu, Yelahanka.')+f"""
<section class="band"><div class="wrap split"><div><h2>House design services</h2><ul class="list"><li>2D layout and furniture planning for every room</li><li>Realistic 3D design of your home</li><li>Working drawings and cut lists for carpenters</li><li>Site supervision while work is going on</li><li>Design-only consultancy, or full execution by Home Scape Interiors</li></ul>
<p style="margin-top:20px"><a class="btn p" href="#contact">Book a free site visit</a></p></div>
<div><h2>Why plan with us</h2><ul class="list"><li>Architect and interior designer in one team, with EPIC Architect Design Studio</li><li>Studio in North Bangalore – quick site visits in Yelahanka, Kogilu, Hebbal, Jakkur, Thanisandra and Devanahalli</li><li>You approve the 3D before work starts</li><li>Clear item-wise quotation</li></ul></div></div></section>
<section class="band soft"><div class="wrap"><div class="head"><div><h2>Recent projects</h2></div><a class="more" href="projects.html">All projects →</a></div><div class="pgrid">{''.join(pcard(p) for p in BLR[:3])}</div></div></section>
<section class="band"><div class="wrap faq"><h2>Questions about home design</h2>{faq(arch_faq)}</div></section>
"""+contact()+footer()
seo['interior-designers-north-bangalore.html']=seo['interior-designers-north-bangalore.html'].replace('<h2>What you get</h2>','<p style="margin:0 0 14px"><a href="house-design-architects-north-bangalore.html">Need home design &amp; 3D/2D planning? See our architect services →</a></p><h2>What you get</h2>',1)

# ---------- PRIVACY POLICY ----------
seo['privacy.html']=head('Privacy Policy – Home Scape Interiors','How Home Scape Interiors uses the details you share in our enquiry forms.','privacy.html','og')+header('')+ \
 page_hero('living-foyer','Privacy','Privacy policy','How we use the details you share with us.')+f"""
<section class="band"><div class="wrap" style="max-width:780px">
<h2>What we collect</h2><p>When you fill an enquiry form on our website, Facebook or Instagram, we receive the details you enter – such as your name, phone number, area, home type and budget.</p>
<h2>How we use it</h2><p>We use these details only to contact you about your interior enquiry – to call or WhatsApp you, plan a site visit and share a design and quotation. We do not sell or rent your details to anyone.</p>
<h2>Who can see it</h2><p>Only the Home Scape Interiors team and our partner studio EPIC Architect Design Studio, when needed for your project.</p>
<h2>Your choice</h2><p>If you do not want us to contact you, or want your details deleted, call or WhatsApp {PH} and we will remove them.</p>
<h2>Contact</h2><p>Home Scape Interiors, {E(D['address'])}. Phone / WhatsApp {PH}.</p>
</div></section>
"""+contact()+footer()
# ---------- GUIDES / BLOG ----------
def _art_schema(t,d,slug):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Article","headline":t,"description":d,"datePublished":"2026-12-30","dateModified":"2026-12-30","author":{"@type":"Organization","name":"Home Scape Interiors"},"publisher":{"@type":"Organization","name":"Home Scape Interiors"},"mainEntityOfPage":SITE+slug},ensure_ascii=False)+'</script>\n'
def _cta():
    return '<div class="calc-cta" style="margin:28px 0;border-radius:14px"><div><b>Want the cost for your own home?</b><span>Item-wise quotation in 2 minutes – kitchen, wardrobes, TV unit, ceiling.</span></div><a class="btn p" href="quote.html">Get instant quotation →</a></div>'
GUIDES=[]
def guide(slug,img,title,h1,desc,lead,body,fq):
    GUIDES.append((slug,img,h1,desc))
    seo[slug]=head(title,desc,slug,img)+schema()+_art_schema(h1,desc,slug)+faqschema(fq)+header('')+ \
     page_hero(img,'Guides',h1,lead)+'<section class="band"><div class="wrap" style="max-width:780px">'+body+_cta()+ \
     '<p style="margin-top:18px"><a class="more" href="guides.html">← All guides</a></p></div></section>'+ \
     f'<section class="band soft"><div class="wrap faq"><h2>Questions</h2>{faq(fq)}</div></section>'+contact()+footer()

guide('plywood-vs-particle-board.html','bedroom-false-ceiling',
 'Plywood vs Particle Board for Wardrobes & Kitchen – Bangalore Guide | Home Scape Interiors',
 'Plywood vs particle board – which is better?',
 'Plywood or particle board for wardrobes, kitchens and TV units? Strength, water resistance, life and cost compared, with where each one makes sense in a Bangalore home.',
 'Strength, water, screw-holding, life and budget – and where each board makes sense in your home.',
 '''<h2>The short answer</h2>
<p>For anything near water – the kitchen sink base, bathroom vanity and utility – use good plywood (BWR / BWP grade). For dry areas like wardrobes, lofts and TV units, pre-laminated particle board can work well when the budget is tight, especially for rental homes. For your own house, where you will live for 15–20 years, plywood is the safer choice.</p>
<h2>What is the difference?</h2>
<p><b>Plywood</b> is made by gluing thin wood layers (veneers) with the grain crossed. This gives it strength, good screw-holding and better tolerance to moisture.</p>
<p><b>Particle board</b> is made from wood chips and resin pressed into a sheet. It is flat, smooth and cheaper, and usually comes pre-laminated. It does not like water – once the edge swells, it does not come back.</p>
<h2>Side-by-side comparison</h2>
<table class="tbl" style="width:100%;border-collapse:collapse;margin:14px 0">
<tr><th style="text-align:left;padding:8px;border-bottom:1px solid #ddd">Point</th><th style="text-align:left;padding:8px;border-bottom:1px solid #ddd">Plywood</th><th style="text-align:left;padding:8px;border-bottom:1px solid #ddd">Particle board</th></tr>
<tr><td style="padding:8px">Water / moisture</td><td style="padding:8px">Good (BWR/BWP grade)</td><td style="padding:8px">Poor – swells if water gets in</td></tr>
<tr><td style="padding:8px">Screw & hinge holding</td><td style="padding:8px">Strong, can be re-fixed</td><td style="padding:8px">Weaker, loosens if refitted</td></tr>
<tr><td style="padding:8px">Heavy loads (lofts, shelves)</td><td style="padding:8px">Handles well</td><td style="padding:8px">Can sag on long spans</td></tr>
<tr><td style="padding:8px">Finish</td><td style="padding:8px">Laminate, acrylic, veneer, PU</td><td style="padding:8px">Mostly pre-laminated</td></tr>
<tr><td style="padding:8px">Cost</td><td style="padding:8px">Higher</td><td style="padding:8px">Lower</td></tr>
<tr><td style="padding:8px">Best for</td><td style="padding:8px">Own house, kitchens, wet areas</td><td style="padding:8px">Rental homes, dry areas, tight budgets</td></tr>
</table>
<h2>Where we suggest which board</h2>
<ul class="list"><li><b>Kitchen base units and sink area:</b> always waterproof plywood.</li><li><b>Kitchen wall units:</b> plywood preferred.</li><li><b>Wardrobes and lofts:</b> plywood for your own house; particle board is an option for rental houses.</li><li><b>TV unit and study table:</b> either – depends on budget and design.</li><li><b>Bathroom vanity:</b> waterproof plywood or other wet-area material only.</li></ul>
<h2>Tips when you compare quotations</h2>
<ul class="list"><li>Ask for the board <b>brand, grade and thickness</b> in writing for every item.</li><li>Check that edges are fully edge-banded – open edges let moisture in.</li><li>Compare hardware too: hinges, channels and baskets change the price a lot.</li><li>A lower quote often means a lower board grade – compare item by item, not just the total.</li></ul>''',
 [('Is particle board good for wardrobes?','Yes, for dry areas and budget or rental homes, pre-laminated particle board works. For your own house and heavy lofts, plywood lasts longer.'),
  ('Which plywood is best for a kitchen?','Use waterproof plywood (BWR or BWP grade) for kitchen base units, especially near the sink.'),
  ('Can I mix plywood and particle board in one home?','Yes. Many clients use plywood for the kitchen and wet areas and particle board for some wardrobes and lofts to save money.'),
  ('Do you give both options in a quotation?','Yes. We can prepare a plywood and a particle board quotation side by side so you can compare item by item.')])

guide('laminate-vs-acrylic-kitchen.html','modular-kitchen',
 'Laminate vs Acrylic Kitchen Finish – Which to Choose? | Home Scape Interiors',
 'Laminate vs acrylic – which kitchen finish should you choose?',
 'Laminate or acrylic for your modular kitchen shutters? Looks, scratches, cleaning, life and cost compared for Bangalore homes.',
 'Gloss or matt, scratches, cleaning and budget – a simple guide for your modular kitchen shutters.',
 '''<h2>The short answer</h2>
<p><b>Laminate</b> is tough, easy to maintain and budget-friendly – the right choice for most busy Indian kitchens. <b>Acrylic</b> gives a rich, mirror-like high-gloss look and costs more. Many families use acrylic only for the tall units or wall shutters and laminate for the rest.</p>
<h2>Laminate</h2>
<ul class="list"><li>Available in hundreds of colours, wood and stone textures – matt or gloss.</li><li>Good scratch and heat resistance for daily cooking.</li><li>Easy to clean with a damp cloth.</li><li>Lower cost than acrylic.</li></ul>
<h2>Acrylic</h2>
<ul class="list"><li>Deep, uniform high-gloss finish – looks premium.</li><li>Shows fingerprints and fine scratches more easily.</li><li>Needs a soft cloth for cleaning – no rough scrubbers.</li><li>Costs more than laminate.</li></ul>
<h2>How to choose</h2>
<ul class="list"><li><b>Heavy daily cooking, kids at home:</b> laminate.</li><li><b>Open kitchen that faces the living room:</b> acrylic for a premium look, or a mix.</li><li><b>Tight budget:</b> laminate everywhere, acrylic only on a feature unit.</li></ul>
<h2>Don't forget what is inside</h2>
<p>The finish is only the outside. The board (waterproof plywood near the sink), hinges, channels and baskets decide how long the kitchen really lasts. Ask for these in writing in your quotation.</p>''',
 [('Does acrylic get scratches?','Acrylic can show fine scratches and fingerprints more than laminate. Clean it with a soft cloth.'),
  ('Is laminate good for kitchens?','Yes. Good-quality laminate is durable, scratch resistant and easy to clean, which makes it popular for Indian kitchens.'),
  ('Can I mix laminate and acrylic?','Yes. A common choice is acrylic for tall units or upper shutters and laminate for base units.'),
  ('How do I see the price difference?','Our instant quotation page lets you pick laminate or acrylic for the kitchen and shows the change.')])

guide('kitchen-tandem-vs-ss-baskets.html','modular-kitchen',
 'Tandem Drawers vs SS Baskets in a Modular Kitchen | Home Scape Interiors',
 'Tandem drawers vs SS baskets – what is right for your kitchen?',
 'Tandem boxes or stainless steel baskets for your modular kitchen? Storage, cleaning, life and cost compared – and when each one makes sense.',
 'Storage, cleaning, smooth closing and budget – choose the right kitchen drawer system.',
 '''<h2>The short answer</h2>
<p><b>Tandem drawers</b> (soft-close drawer boxes) look neat, close softly and hold heavy vessels – great for your own home. <b>Stainless steel (SS) baskets</b> are cheaper, airy and easy to wash – a practical choice for rental houses and tight budgets.</p>
<h2>Tandem drawers</h2>
<ul class="list"><li>Closed box drawer with soft-close – no banging.</li><li>Clean, modern look when opened.</li><li>Carry heavy pressure cookers and vessels well.</li><li>Costs more.</li></ul>
<h2>SS baskets</h2>
<ul class="list"><li>Wire baskets that let wet vessels dry.</li><li>Easy to remove and wash.</li><li>Lower cost.</li><li>Small items can fall through gaps – use mats.</li></ul>
<h2>What we usually suggest</h2>
<ul class="list"><li><b>Own house:</b> tandem drawers for the main storage, with a bottle pull-out near the hob.</li><li><b>Rental houses:</b> SS baskets and an SS bottle pull-out – strong and budget-friendly.</li><li><b>Mixed:</b> tandem for cutlery and heavy vessels, baskets for plates and cups.</li></ul>''',
 [('Are tandem drawers worth it?','For your own home, yes – they are smooth, soft-closing and carry heavy vessels. For rental homes SS baskets are often enough.'),
  ('Do SS baskets rust?','Good-grade stainless steel baskets resist rust. Ask for the steel grade in your quotation.'),
  ('Can I change baskets to tandem later?','Usually yes, if the cabinet width matches, but it is cheaper to decide before the kitchen is built.')])

guide('home-interior-checklist-before-keys.html','living-foyer',
 'Home Interior Checklist Before You Get the Keys – Bangalore | Home Scape Interiors',
 'Home interior checklist – what to do before you get the keys',
 'New flat or house in Bangalore? A simple step-by-step interior checklist – measurements, electrical points, 3D design, quotation, warranty and handover.',
 'Planning early saves money and months. Follow this checklist for a smooth move-in.',
 '''<h2>1. Before the keys</h2>
<ul class="list"><li>Get the floor plan from the builder and note carpet area of each room.</li><li>Decide your budget and which rooms come first (kitchen and wardrobes usually first).</li><li>Shortlist 2–3 interior designers and visit their studio and completed homes.</li></ul>
<h2>2. Measurements and design</h2>
<ul class="list"><li>Book a site visit for exact measurements.</li><li>Ask for a 3D design so you can see every room before work starts.</li><li>Finalise electrical points, AC points and false ceiling lights <b>before</b> carpentry.</li></ul>
<h2>3. Quotation – compare properly</h2>
<ul class="list"><li>Insist on an item-wise quotation: size, board, finish and hardware for each item.</li><li>Compare plywood grade, laminate or acrylic, and hardware brand – not just the total.</li><li>Check what is not included: electrical, painting, civil changes, GST.</li></ul>
<h2>4. Agreement and warranty</h2>
<ul class="list"><li>Sign a written agreement with timeline and payment stages.</li><li>Ask for a written warranty and the plywood warranty certificate.</li></ul>
<h2>5. Work and handover</h2>
<ul class="list"><li>Visit the site regularly and check materials match the quotation.</li><li>At handover, check every shutter, drawer, hinge and light.</li><li>Keep the warranty card and contact for after-service.</li></ul>''',
 [('When should I contact an interior designer?','Ideally before you get the keys, so electrical points and false ceiling can be planned with the carpentry.'),
  ('How long does full home interior work take?','It depends on scope. The timeline is written in your agreement after the design and quotation are approved.'),
  ('What should be in an interior quotation?','Each item with its size, board type and grade, finish, hardware and rate – plus what is not included.')])

guide('modular-kitchen-layouts.html','modular-kitchen',
 'Modular Kitchen Layouts – L-shape, U-shape, Parallel, Straight | Home Scape Interiors',
 'Modular kitchen layouts – which shape fits your home?',
 'L-shape, U-shape, parallel or straight – how to choose the right modular kitchen layout for your Bangalore home, with storage and work-triangle tips.',
 'L-shape, U-shape, parallel or straight – pick the layout that suits your room and the way you cook.',
 '''<h2>Start with the work triangle</h2><p>Hob, sink and fridge should form a comfortable triangle, so you are not walking back and forth while cooking. Keep the counter clear between the sink and hob for cutting and preparation.</p>
<h2>L-shaped kitchen</h2><ul class="list"><li>Most common in Bangalore apartments.</li><li>Uses two walls and a corner – good storage with a corner unit.</li><li>Works for small and medium kitchens.</li></ul>
<h2>U-shaped kitchen</h2><ul class="list"><li>Three walls of counter – maximum storage.</li><li>Best for bigger kitchens and families that cook a lot.</li><li>Needs enough width in the middle to open drawers comfortably.</li></ul>
<h2>Parallel (galley) kitchen</h2><ul class="list"><li>Two counters facing each other.</li><li>Great for narrow kitchens – one side for cooking, one for washing.</li><li>Many independent houses use this with a utility area behind.</li></ul>
<h2>Straight (single-wall) kitchen</h2><ul class="list"><li>All units on one wall.</li><li>Ideal for 1BHK and rental homes.</li><li>Add tall units and lofts to get more storage.</li></ul>
<h2>Don't forget</h2><ul class="list"><li>Chimney and hob position before tiling and electricals.</li><li>Waterproof plywood for the sink base.</li><li>Lofts up to the ceiling for rarely used items.</li><li>Light under the wall units for the counter.</li></ul>''',
 [('Which kitchen layout is best for a 2BHK apartment?','Most 2BHK apartments suit an L-shaped or parallel kitchen. The final choice depends on the room size, door and window positions.'),
  ('Can a small kitchen be modular?','Yes. A straight or parallel layout with tall units and lofts gives good storage even in a small kitchen.'),
  ('Do you measure the kitchen before design?','Yes. We measure on the free site visit and then plan the layout in 3D.')])

guide('sliding-vs-hinged-wardrobe.html','bedroom-false-ceiling',
 'Sliding vs Hinged Wardrobe – Which is Better? | Home Scape Interiors',
 'Sliding vs hinged wardrobe – which should you choose?',
 'Sliding or openable (hinged) wardrobe doors? Space, looks, life and cost compared, with tips for lofts and inside storage.',
 'Room size, looks, maintenance and budget – choose the right wardrobe door for each bedroom.',
 '''<h2>The short answer</h2><p><b>Sliding wardrobes</b> save space in front of the wardrobe and look modern – good for compact bedrooms and large wall-to-wall units. <b>Hinged (openable) wardrobes</b> cost less, open fully so you see everything at once, and are easy to repair.</p>
<h2>Sliding wardrobe</h2><ul class="list"><li>No door swing – fits rooms where the cot is close to the wardrobe.</li><li>Clean look for large units, can use glass or mirror shutters.</li><li>Needs good-quality sliding channels (e.g. aluminium profile systems).</li><li>Only one section opens at a time.</li></ul>
<h2>Hinged wardrobe</h2><ul class="list"><li>Lower cost.</li><li>Full opening – easy to see and reach everything.</li><li>Needs about 2 ft free space in front for the doors.</li><li>Soft-close hinges make it quiet and long-lasting.</li></ul>
<h2>Plan the inside too</h2><ul class="list"><li>Hanging space for long and short clothes.</li><li>Drawers for daily wear, a locker if needed.</li><li>Loft above for suitcases and seasonal items.</li><li>Internal light for deep wardrobes.</li></ul>''',
 [('Are sliding wardrobes costly?','Usually more than hinged wardrobes because of the sliding system and shutters. The difference depends on size and finish.'),
  ('Which is better for a small bedroom?','A sliding wardrobe, because the doors do not need space to swing open.'),
  ('Can I add a loft above a sliding wardrobe?','Yes. Lofts can be added with hinged or sliding shutters.')])

guide('false-ceiling-gypsum-pop-pvc.html','bedroom-false-ceiling',
 'False Ceiling Guide – Gypsum vs POP vs PVC vs WPC | Home Scape Interiors',
 'False ceiling – gypsum, POP, PVC or WPC?',
 'Gypsum, POP, PVC or WPC false ceiling? Finish, speed, moisture, cost and where each works best in a Bangalore home.',
 'Which ceiling material to use where – and what to plan before the electrician comes.',
 '''<h2>Gypsum board</h2><ul class="list"><li>Smooth finish, quick to install, less mess on site.</li><li>Most popular for living rooms and bedrooms.</li><li>Not for wet areas.</li></ul>
<h2>POP (plaster of Paris)</h2><ul class="list"><li>Made on site, can be shaped into curves and designs.</li><li>Takes more time and makes more dust.</li></ul>
<h2>PVC panels</h2><ul class="list"><li>Water resistant – used in bathrooms, balconies and utility areas.</li><li>Budget-friendly, but looks less premium in living spaces.</li></ul>
<h2>WPC / wooden panels</h2><ul class="list"><li>Warm wooden look, often combined with gypsum as a feature.</li><li>Good for living, dining and bedroom highlights.</li></ul>
<h2>Plan before you start</h2><ul class="list"><li>Fix the light layout – cove, profile, spot and fan points.</li><li>Keep AC pipes and wiring inside before the ceiling closes.</li><li>Leave enough height – usually the drop is kept small in apartments.</li></ul>''',
 [('Which false ceiling is best for a living room?','Gypsum is the most common choice. Many homes add a wooden or WPC feature over the TV or dining area.'),
  ('Can I put false ceiling in a bathroom?','Use moisture-resistant material such as PVC, not normal gypsum.'),
  ('How is false ceiling charged?','It is usually charged per square foot of ceiling area, with lights and special designs extra. Our instant quotation shows the ceiling separately.')])

guide('rental-house-interiors.html','tv-wall-panel',
 'Interiors for Rental Houses – Budget Plan for Owners | Home Scape Interiors',
 'Interiors for rental houses – what to do and what to skip',
 'Building rental houses? A practical interior plan for owners – which items attract good tenants, which materials last, and how to keep the budget under control.',
 'What tenants actually look for, which materials survive frequent shifting, and where to save.',
 '''<h2>What tenants look for</h2><ul class="list"><li>A working modular kitchen with storage.</li><li>Wardrobes in every bedroom, with lofts.</li><li>A simple TV unit and shoe rack.</li><li>Good lighting and fans.</li></ul>
<h2>Where to spend</h2><ul class="list"><li><b>Kitchen:</b> waterproof plywood for the base units – water damage is the most common complaint.</li><li><b>Hardware:</b> strong hinges and SS baskets that survive daily use.</li></ul>
<h2>Where to save</h2><ul class="list"><li>Pre-laminated particle board for wardrobes and lofts in dry areas.</li><li>Laminate instead of acrylic.</li><li>Simple ceiling – skip heavy false ceiling designs.</li><li>Same design for all units – saves design and production time.</li></ul>
<h2>Plan many houses together</h2><p>When you build several rental houses, one standard design repeated across all units keeps cost and timeline under control. We have done rental projects with 6 and 12 houses at once – see our <a href="case-studies.html">project budgets page</a>.</p>''',
 [('Should I use plywood or particle board in rental houses?','A common choice is plywood for kitchens and particle board for wardrobes and lofts. See our plywood vs particle board guide.'),
  ('Do you do interiors for many rental houses at once?','Yes. We have completed projects with several rental houses in one go, using one standard design.'),
  ('Can you give two options – own house and rental?','Yes. We often quote premium items for the owner’s house and a budget package for the rental units.')])

guide('how-to-compare-interior-quotations.html','living-foyer',
 'How to Compare Interior Quotations – 10-Point Checklist | Home Scape Interiors',
 'How to compare interior quotations – a 10-point checklist',
 'Got 2–3 interior quotations? Use this 10-point checklist to compare board, finish, hardware, sizes, exclusions, warranty and payment terms – not just the total.',
 'The lowest total is not always the cheapest. Compare these 10 points before you sign.',
 '''<ol class="list" style="padding-left:20px"><li><b>Sizes:</b> is every item listed with width × height or sq ft?</li><li><b>Board:</b> plywood or particle board, grade and thickness for each item.</li><li><b>Kitchen sink base:</b> waterproof plywood?</li><li><b>Finish:</b> laminate, acrylic, PU or glass – inside and outside.</li><li><b>Hardware:</b> hinges, channels, baskets, tandem – brand and type.</li><li><b>Lofts and back panels:</b> included or extra?</li><li><b>False ceiling and lights:</b> area, design and fittings.</li><li><b>Exclusions:</b> electrical, painting, civil work, transport, GST.</li><li><b>Warranty:</b> how many years, written, and what it covers.</li><li><b>Payment and timeline:</b> stages linked to work done, timeline written in the agreement.</li></ol>
<h2>Red flags</h2><ul class="list"><li>Only a lump-sum total with no item list.</li><li>"Branded plywood" without naming grade.</li><li>Large advance before design approval.</li></ul>''',
 [('Why is one quotation much cheaper than another?','Usually because of lower board grade, cheaper hardware, smaller scope or items left out. Compare item by item.'),
  ('Do you give an item-wise quotation?','Yes – every item with size, rate and amount. You can also try our instant quotation online.'),
  ('Do you give a written warranty?','Yes. We give a 10-year written warranty with a stamp-paper agreement.')])

guide('2bhk-interior-what-to-include.html','living-foyer',
 '2BHK Interior – What to Include, Room by Room | Home Scape Interiors',
 '2BHK interior – what to include, room by room',
 'Planning 2BHK interiors in Bangalore? A room-by-room list – kitchen, wardrobes, TV unit, pooja, shoe rack, ceiling – plus what you can add later.',
 'A simple room-by-room list so nothing is missed – and what can wait until later.',
 '''<h2>Kitchen</h2><ul class="list"><li>Modular base and wall units, loft, tall unit if space allows.</li><li>Baskets or drawers, bottle pull-out, cutlery tray.</li></ul>
<h2>Bedrooms</h2><ul class="list"><li>Wardrobe with loft in both bedrooms.</li><li>Cot with storage, optional bed back panel.</li><li>Study table or dressing unit if needed.</li></ul>
<h2>Living and dining</h2><ul class="list"><li>TV unit, optional wall panel.</li><li>Shoe rack near the entrance.</li><li>Crockery unit if dining space allows.</li></ul>
<h2>Others</h2><ul class="list"><li>Pooja unit.</li><li>False ceiling with lights in living and bedrooms.</li><li>Utility storage and bathroom vanity.</li></ul>
<h2>Can be added later</h2><ul class="list"><li>Wall panelling and decorative items.</li><li>Crockery unit, study table.</li><li>Extra ceiling design.</li></ul>
<p>Try our <a href="quote.html">instant quotation</a> – choose the items for your 2BHK and see the item-wise estimate.</p>''',
 [('What is a must in 2BHK interiors?','Most families start with the modular kitchen, wardrobes and TV unit. Other items can be added later.'),
  ('How long does 2BHK interior work take?','It depends on the scope. The timeline is written in your agreement after design approval.'),
  ('Can I see my 2BHK in 3D first?','Yes. Upload your floor plan on our website or book a free site visit for a 3D design.')])
_gl=''.join(f'<a href="{s}"><span>{E(h)}<small>{E(d[:110])}… →</small></span></a>' for s,i,h,d in GUIDES)
seo['guides.html']=head('Home Interior Guides – Materials, Kitchens & Planning | Home Scape Interiors','Simple guides for Bangalore homeowners – plywood vs particle board, laminate vs acrylic, kitchen drawers and an interior checklist.','guides.html','og')+schema()+header('')+ \
 page_hero('living-foyer','Guides','Home interior guides','Simple, honest guides to help you plan your home and compare quotations.')+ \
 f'<section class="band"><div class="wrap"><div class="rooms local">{_gl}</div></div></section>'+contact()+footer()
# ---------- CASE STUDIES (real budgets, no client names) ----------
CASES=[
 ('Apartment, Bangalore','3BHK apartment','₹8 Lakh','Acrylic kitchen · premium plywood · laminate',['Acrylic modular kitchen','2 wardrobes','3 cots incl. 1 Murphy bed','2 study tables with storage','Gypsum false ceiling','Entrance partition'],'project-brigade-apartment.html'),
 ('Belagere, Varthur – Bangalore','Own house + 1BHK & 2BHK rental homes','₹22 Lakh','Acrylic kitchen',['Acrylic modular kitchen','3 wardrobes with storage','3 cots','TV unit','Pooja room','Hand-wash area','Shoe boxes','Gypsum false ceiling','Interiors for 1BHK + 2BHK rental houses'],''),
 ('Madavara, Nelamangala','Own house + 1BHK rental home','₹12 Lakh','Acrylic kitchen & wardrobes',['Acrylic modular kitchen','3 wardrobes','3 cots','3 study tables','TV unit','Gypsum false ceiling'],''),
 ('Bangalore','6 × 2BHK rental homes + own house','₹40 Lakh','Acrylic kitchen (own house)',['Rental homes: 2 wardrobes, kitchen & TV unit in each 2BHK','Own house: TV unit, sliding (Aristo) wardrobes, acrylic kitchen','Cots, storage areas, shoe rack','Hand-wash areas, foyer','Gypsum false ceiling'],''),
 ('Ranebennur','Independent house','₹7 Lakh','Acrylic kitchen',['Acrylic modular kitchen','Wardrobe + walk-in wardrobe','Bed back panelling','Foyer entrance with decorative painting'],''),
 ('Bangalore','Home interiors','₹7 Lakh','Acrylic kitchen',['Acrylic modular kitchen','2 compact wardrobes + 1 sliding (Aristo) wardrobe','TV unit','Gypsum false ceiling'],''),
 ('Harihar, Davangere district','Independent house','₹16.75 Lakh','Acrylic kitchen',['Acrylic modular kitchen','4 wardrobes','4 cots','TV unit','Partition','Foyer','Gypsum ceiling in all rooms'],''),
 ('Bangalore','Home interiors','₹7 Lakh','Acrylic kitchen',['Acrylic modular kitchen','2 wardrobes','2 cots','2 study tables','Gypsum + WPC ceiling (about 1,800 sq ft)'],''),
 ('Hallikere, Harapanahalli taluk','Independent house','₹6 Lakh','Laminate kitchen',['Laminate modular kitchen','4 wardrobes','3 lofts','2 cots','TV unit','Shoe rack'],''),
 ('Bangalore','Home interiors','₹15.5 Lakh','Acrylic kitchen',['Acrylic modular kitchen','3 wardrobes','4 cots','TV unit','Partition','Gypsum + wooden ceiling in all rooms'],''),
 ('Bangalore','Home interiors','₹13 Lakh','Acrylic kitchen',['Acrylic modular kitchen','4 wardrobes','Gypsum false ceiling (about 1,300 sq ft)'],''),
 ('Bangalore','Home interiors','₹6 Lakh','Laminate kitchen',['Laminate modular kitchen','4 wardrobes','2 cots','Study table','TV unit'],''),
 ('Mandya city','Home interiors','—','Acrylic kitchen',['Acrylic modular kitchen','Wardrobe + sliding wardrobe','2 cots','Study table','TV unit','Shoe rack','Gypsum + WPC ceiling (about 1,450 sq ft)'],''),
 ('Laggere – Nandini Layout, Bangalore','Independent house','₹21 Lakh','Acrylic kitchen',['Acrylic kitchen + dining table + crockery unit','4 wardrobes, 4 cots, 3 bed back panels','TV unit, pooja room, foyer','Gypsum & aluminium partitions, fish tank','Hidden door','Gypsum ceiling (about 2,150 sq ft)'],''),
 ('Hebbal, Bangalore','3BHK apartment','₹12.5 Lakh','Acrylic kitchen',['Acrylic modular kitchen','2 sliding (Aristo) wardrobes','2 cots with bed-side back panelling','Study table, dressing unit, crockery unit','Sofa back panelling'],'project-luxury-3bhk-apartment.html'),
 ('Whitefield, Bangalore','Office interiors','₹45 Lakh','Commercial fit-out',['Workstations, cabinets','Reception table and rooms','Partitions, play area','Gypsum ceiling','Electrical, painting','AC and ducting'],'project-living-and-study-room-project.html'),
 ('Channagiri taluk, Davangere district','Home interiors','₹2 Lakh','—',['Kitchen','Sliding wardrobe','2 chajja lofts'],''),
 ('Tumakuru','12 rental houses','₹25 Lakh','Plywood kitchens, particle board elsewhere',['12 wardrobes + 12 lofts','12 compact kitchens (plywood)','12 TV units (5×7 ft)'],''),
 ('Hallikere, Harapanahalli taluk','Independent house','₹6 Lakh','Laminate kitchen',['Laminate modular kitchen','2 wardrobes + 2 lofts','Entrance partition with TV unit','Shoe rack'],''),
 ('Davangere','Commercial space','₹4 Lakh','Office fit-out',['Office partitions','Workstations'],''),
 ('Kogilu, Yelahanka – Bangalore','Independent house','₹22 Lakh','Lacquered glass kitchen',['Lacquered glass kitchen','4 sliding (Aristo) wardrobes','4 cots with back panelling & French moulding','TV unit, partitions','Gypsum ceiling (about 1,300 sq ft)'],''),
 ('Bangalore','6 rental houses','₹19 Lakh','Rental package',['4 wardrobes','4 kitchens + 2 compact kitchens','6 TV units'],''),
]
def _case(c):
    loc,typ,bud,mat,items,link=c
    more=f'<p style="margin:10px 0 0"><a class="more" href="{link}">See photos & 3D →</a></p>' if link else ''
    return f'''<div class="case" style="border:1px solid #e7e1d8;border-radius:14px;padding:18px;background:#fff">
<p style="margin:0;font-size:.82rem;color:#8a7f72">{E(loc)}</p><h3 style="margin:4px 0 6px;font-size:1.08rem">{E(typ)}</h3>
<p style="margin:0 0 10px"><b style="font-size:1.2rem">{E(bud)}</b>{' · ' if mat!='—' else ''}<span style="color:#6b6157">{'' if mat=='—' else E(mat)}</span></p>
<ul class="list" style="margin:0;font-size:.92rem">{''.join(f'<li>{E(i)}</li>' for i in items)}</ul>{more}</div>'''
case_faq=[('Are these real project budgets?','Yes. These are completed Home Scape Interiors projects with their actual scope and budget. We do not show client names – only the area.'),
 ('Can I get a similar home in my budget?','Yes. Pick the items you need on our instant quotation page, or book a free site visit and we will plan the scope to your budget.'),
 ('Do you do projects outside Bangalore?','Our studio is in Kogilu, Yelahanka. Along with Bangalore we have completed homes in Davangere, Harihar, Harapanahalli, Ranebennur, Mandya, Tumakuru and Nelamangala.')]
seo['case-studies.html']=head('Interior Project Budgets & Scope – Real Case Studies | Home Scape Interiors','Real completed interior projects with budget and scope – ₹2 Lakh to ₹45 Lakh. Kitchens, wardrobes, ceilings, rental homes and offices in Bangalore and Karnataka.','case-studies.html','living-foyer')+schema()+faqschema(case_faq)+header('')+ \
 page_hero('living-foyer','Case studies','Real projects, real budgets','What our clients actually got for their budget – item by item. Client names are private; we show the area only.')+ \
 '<section class="band"><div class="wrap"><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px">'+''.join(_case(c) for c in CASES)+'</div>'+_cta()+'</div></section>'+ \
 f'<section class="band soft"><div class="wrap faq"><h2>Questions</h2>{faq(case_faq)}</div></section>'+contact()+footer()

# ---------- SEO v2 (Dec 31): Bangalore-wide locality pages + office interiors ----------
CITY_LOCAL=[
 ('whitefield','Whitefield','East Bangalore','interior-designers-east-bangalore','modular-kitchen',
  'Whitefield has new apartments, villas and a lot of offices. We have completed a ₹45 lakh office interior project in Whitefield and take up full home interiors across Whitefield and nearby areas.',
  ['ITPL','Hoodi','Kadugodi','Brookefield','Varthur','Marathahalli','Mahadevapura','Belathur'],
  [('Have you done projects in Whitefield?','Yes. We completed a full office interior project in Whitefield (about ₹45 lakh, design to handover), and we have also done a house with rental homes at Belagere, Varthur.'),
   ('Do you do both homes and offices in Whitefield?','Yes – apartments, villas and independent houses, and also offices and commercial spaces.')]),
 ('kalyan-nagar','Kalyan Nagar','East Bangalore','interior-designers-east-bangalore','bedroom-false-ceiling',
  'Kalyan Nagar, HRBR Layout and Hennur are a short drive from our Kogilu studio. We design full home interiors for apartments and independent houses here – kitchens, wardrobes, TV units, pooja units and false ceilings.',
  ['HRBR Layout','HBR Layout','Hennur','Banaswadi','Kammanahalli','Horamavu','Babusapalya','Kasturi Nagar'],
  [('Is Kalyan Nagar far from your studio?','No – our studio is in Kogilu, Yelahanka, and Kalyan Nagar and Hennur are a short drive away via Hennur Road.'),
   ('Do you work on old independent houses in Kalyan Nagar?','Yes – full renovation or room by room: kitchen, wardrobes, ceilings and lighting.')]),
 ('jayanagar','Jayanagar','South Bangalore','interior-designers-south-bangalore','pooja-unit-backlit',
  'We have completed a home in Jayanagar – full wall TV unit panel, modular kitchen with granite counter, arch crockery unit with fluted glass and a washroom vanity with LED mirror. We take up apartments and independent houses across Jayanagar and South Bangalore.',
  ['JP Nagar','Basavanagudi','Banashankari','BTM Layout','Wilson Garden','Padmanabhanagar','Jayanagar 4th Block','Jayanagar 9th Block'],
  [('Have you done a project in Jayanagar?','Yes – a complete home in Jayanagar with TV unit wall panel, modular kitchen, arch crockery unit and washroom work.'),
   ('Can you renovate older Jayanagar homes?','Yes. Many older homes need a new kitchen, wardrobes and ceilings – we plan around the existing structure.')]),
 ('electronic-city','Electronic City','South Bangalore','interior-designers-south-bangalore','tv-wall-panel',
  'Electronic City and Hosur Road have many new apartments. We plan modular kitchens, wardrobes and complete home interiors so you can move in soon after you get the keys.',
  ['Electronic City Phase 1','Electronic City Phase 2','Hosa Road','Bommasandra','Chandapura','Hebbagodi','Begur','Kudlu Gate'],
  [('Do you come to Electronic City for a site visit?','Yes – the site visit, measurements and 3D design are free, including Electronic City and Hosur Road.'),
   ('Can you finish interiors for a new apartment quickly?','Yes. Factory-finished modules plus on-site carpentry – the timeline depends on scope and is fixed in the quotation.')]),
 ('vijayanagar','Vijayanagar','West Bangalore','interior-designers-west-bangalore','living-foyer',
  'We work across West Bangalore – Vijayanagar, Attiguppe, Nagarbhavi and Basaveshwaranagar – and have completed an independent house in Laggere (Nandini Layout). Apartments, independent houses and villas.',
  ['Attiguppe','MC Layout','Hosahalli','Nagarbhavi','Basaveshwaranagar','Chandra Layout','RPC Layout','Govindaraja Nagar'],
  [('Have you done projects in West Bangalore?','Yes – including a ₹21 lakh independent house at Laggere, Nandini Layout, plus homes at 8th Mile and Nelamangala.'),
   ('Do you do independent houses in Vijayanagar?','Yes – full home interiors for independent houses, apartments and villas.')]),
]
city_links=''.join(f'<a href="interior-designers-{k}.html"><span>{n}<small>Interior designers in {n} →</small></span></a>' for k,n,*_ in CITY_LOCAL)
for k,n,zone,zslug,img,intro,near,extra in CITY_LOCAL:
    slug=f'interior-designers-{k}.html'
    f=extra+[(f'How much do home interiors cost in {n}?','The cost depends on home size, rooms and finishes. You get an item-wise quotation after the free site visit and free 3D design – or try our instant quotation page.'),
       ('Is the site visit really free?','Yes. The site visit, measurements and 3D design are free. You decide after seeing the design and quotation.'),
       ('Where is your studio?',f'Our studio is on 4th Cross Main, Kogilu Main Road, near Sangita Mobiles, Kogilu, Yelahanka, Bengaluru 560064. We visit homes all over Bangalore, including {n}.')]
    seo[slug]=head(f'Interior Designers in {n}, Bangalore – Home Scape Interiors',f'Interior designers in {n}, Bangalore – full home interiors, modular kitchens and wardrobes. Free site visit, free 3D design and an item-wise quotation. Rated {D["google_rating"]} on Google.',slug,img)+schema()+faqschema(f)+header('')+ \
     page_hero(img,zone,f'Interior designers in {n}',intro)+f"""
<section class="band"><div class="wrap split"><div><h2>Areas we cover near {n}</h2>{chips_html(near)}
<p style="margin-top:18px">Anywhere in Bengaluru – call or WhatsApp {PH}.</p>
<p style="margin-top:20px"><a class="btn p" href="#contact">Book a free site visit in {n}</a></p></div>
<div><h2>What you get</h2><ul class="list"><li>Free site visit and measurements at your {n} home</li><li>Free 3D design before work starts</li><li>Clear item-wise quotation – no hidden cost</li><li>Architect and interior designer in one team (with EPIC Architect Design Studio)</li><li>Site supervision until handover</li><li>Written warranty</li></ul></div></div></section>
<section class="band soft"><div class="wrap"><h2>How it works</h2><div class="why">
<div><h3>1. Free site visit</h3><p>We visit your {n} home, take measurements and understand how your family uses each room.</p></div>
<div><h3>2. Free 3D design</h3><p>See your kitchen, wardrobes, TV unit and ceiling in 3D before any work starts.</p></div>
<div><h3>3. Item-wise quote</h3><p>Every item, material and finish listed with its price – you choose what fits your budget.</p></div>
<div><h3>4. Build and handover</h3><p>Factory-finished modules, on-site carpentry and supervision until handover.</p></div></div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><h2>Recent projects</h2></div><a class="more" href="case-studies.html">Project budgets &amp; scope →</a></div><div class="pgrid">{''.join(pcard(p) for p in BLR[:3])}</div></div></section>
<section class="band soft"><div class="wrap"><h2>Rooms we design</h2><div class="rooms">{rooms_tiles}</div></div></section>
<section class="band"><div class="wrap faq"><h2>Questions from {n} homeowners</h2>{faq(f)}</div></section>
<section class="band soft"><div class="wrap"><h2>More areas in Bangalore</h2><div class="rooms local">{city_links}{local_links}</div>
<p style="margin-top:16px"><a class="more" href="{zslug}.html">All of {zone} →</a> · <a class="more" href="interior-designers-bangalore.html">All areas →</a></p></div></section>
"""+contact()+footer()

# office interiors page
off_faq=[('Do you do office interiors in Bangalore?','Yes. We have completed a full office interior project in Whitefield (about ₹45 lakh) and a CA office in Bangalore in December 2026 – cabins, workstations, storage, pantry, pooja unit, false ceiling and lighting.'),
 ('Do you design small offices and home offices?','Yes – CA and doctor offices, small studios, shops and home offices. We plan storage, cabling and lighting so the space works every day.'),
 ('How much does office interior cost?','It depends on the area, number of cabins and workstations and the finishes. You get an item-wise quotation after a free site visit.'),
 ('Can you finish the office without disturbing work for long?','Yes. Modules are made ready in advance and fitted on site, so on-site time is kept short. The timeline is written in the quotation.'),
 ('Who designs the office?','Home Scape Interiors works together with EPIC Architect Design Studio – 2D layout, 3D design, then execution and supervision by one team.')]
seo['office-interiors-bangalore.html']=head('Office Interiors in Bangalore – Office & Commercial Interior Designers | Home Scape Interiors','Office interior designers in Bangalore – cabins, workstations, storage, pantry, false ceiling and lighting. Completed office projects in Whitefield and Bangalore. Free site visit and 3D design.','office-interiors-bangalore.html','tv-wall-panel')+schema()+faqschema(off_faq)+header('')+ \
 page_hero('tv-wall-panel','Offices & commercial','Office interiors in Bangalore','From empty space to a ready workplace – planning, 3D design, carpentry, false ceiling, lighting and handover by one team.')+f"""
<section class="band"><div class="wrap split"><div><h2>Office projects we have done</h2><ul class="list">
<li><b>Whitefield office</b> – complete office interiors, about ₹45 lakh, design to handover</li>
<li><b>CA office, Bangalore</b> – cabins, storage, pooja unit and finishing, handed over in December 2026</li>
<li><b>Commercial space, Davangere</b> – about ₹4 lakh</li></ul>
<p style="margin-top:18px"><a class="more" href="case-studies.html">See project budgets &amp; scope →</a></p>
<p style="margin-top:20px"><a class="btn p" href="#contact">Book a free site visit</a></p></div>
<div><h2>What we do</h2><ul class="list"><li>Space planning and 2D layout</li><li>3D design before work starts</li><li>Cabins, workstations and reception</li><li>Storage, file cabinets and pantry</li><li>False ceiling, lighting and electrical points</li><li>Pooja unit, branding wall and finishing</li><li>Home offices and small studios</li></ul></div></div></section>
<section class="band soft"><div class="wrap faq"><h2>Office interior questions</h2>{faq(off_faq)}</div></section>
"""+contact()+footer()
for n,s2 in seo.items(): open(os.path.join(out_dir,n),'w').write(s2)
allp=allp+list(seo)+['quote.html','plan-3d.html','free-3d.html','studio-visit.html']
open(os.path.join(out_dir,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{"" if n=="index.html" else n}</loc></url>' for n in allp)+'</urlset>\n')
print('seo pages',len(seo))

# ---------- STATS (counters) on home ----------
_ip=os.path.join(out_dir,'index.html'); _h=open(_ip).read()
_np=len([p for p in projects if p['slug'] not in ('davangere-independent-house','hale-kere-home','harapanahalli-home')]) if projects else 0
_cp=D.get('completed_projects') or str(len(projects))
_stats=f'''<section class="stats"><div class="wrap">
<div class="reveal"><b><span data-count="{_cp}">{_cp}</span>+</b><span>Completed projects</span></div>
<div class="reveal"><b><span data-count="{D['google_rating']}" data-dec="1">{D['google_rating']}</span>★</b><span>Google &amp; client rating</span></div>
<div class="reveal"><b>₹<span data-count="0">0</span></b><span>Site visit &amp; 3D design</span></div>
</div></section>'''
_stats+='<section class="calc-cta"><div class="wrap"><div><b>How much will your home cost?</b><span>Get your exact item-wise quotation in 2 minutes</span></div><a class="btn p" href="quote.html">Get instant quotation →</a></div></section>'
open(_ip,'w').write(_h.replace('<!--STATS-->',_stats,1))

# ---------- llms.txt (AEO / GEO) ----------
_llms=f"""# Home Scape Interiors

> Interior designers in Bengaluru (Bangalore), India – {D.get('years_experience','8')}+ years, {D.get('completed_projects','77')}+ completed projects. Studio at {D['address']}. Phone / WhatsApp {PH}. Full home interiors – modular kitchens, wardrobes, TV units, pooja units, false ceilings, bathrooms and offices – for apartments, independent houses and villas across all of Bengaluru. Free site visit and free 3D design. Rated {D['google_rating']} on Google. Partner studio: EPIC Architect Design Studio (2D/3D design, site supervision, paint, electrical and A–Z interior selection).

## Location – Yelahanka, North Bengaluru
Home Scape Interiors is an interior design company based in Yelahanka, Bengaluru. The studio is on 4th Cross Main, Kogilu Main Road, near Sangita Mobiles, Kogilu, Yelahanka, Bengaluru 560064. It serves Yelahanka New Town, Yelahanka Old Town, Kogilu, Jakkur, Hebbal, Thanisandra, Vidyaranyapura, Bagalur, Sahakara Nagar and Devanahalli, as well as the rest of Bengaluru. People searching for "interior designers in Yelahanka", "interior designers near Yelahanka" or "best interior designers in North Bangalore" can contact Home Scape Interiors for a free site visit and free 3D design.

## Current offer
New Year & Sankranti offer: up to 10% off on the overall interior project (final discount depends on project scope), plus free site visit.

## Prices (indicative, full home interiors)
- 2BHK: Basic ₹7–9 lakh, Premium ₹9–12 lakh, Luxury ₹12 lakh+
- 3BHK: Basic ₹8–10 lakh, Premium ₹12–15 lakh, Luxury ₹15–20 lakh (theme-based)
- 4BHK / villa: custom quote after a free site visit

## Key pages
- [Home]({SITE}): overview, free site visit form
- [Services]({SITE}services.html): kitchens, wardrobes, TV units, pooja units, ceilings, turnkey, EPIC design & supervision package
- [Instant item-wise quotation]({SITE}quote.html)
- [Cost calculator]({SITE}interior-cost-calculator.html)
- [Interior design cost in Bangalore]({SITE}interior-design-cost-bangalore.html)
- [Interior designers in Yelahanka]({SITE}interior-designers-yelahanka.html)
- [Interior designers in Kogilu]({SITE}interior-designers-kogilu.html)
- [Interior designers in Hebbal]({SITE}interior-designers-hebbal.html)
- [Areas we serve]({SITE}interior-designers-bangalore.html): North, East, South and West Bengaluru
- [Interior designers in Whitefield]({SITE}interior-designers-whitefield.html)
- [Interior designers in Kalyan Nagar]({SITE}interior-designers-kalyan-nagar.html)
- [Interior designers in Jayanagar]({SITE}interior-designers-jayanagar.html)
- [Interior designers in Electronic City]({SITE}interior-designers-electronic-city.html)
- [Interior designers in Vijayanagar]({SITE}interior-designers-vijayanagar.html)
- [Office interiors in Bangalore]({SITE}office-interiors-bangalore.html): office projects in Whitefield and Bangalore
- [Project budgets & scope]({SITE}case-studies.html): 22 real projects with budgets
- [Completed projects]({SITE}projects.html)
- [Client reviews]({SITE}reviews.html)

## Contact
- Phone / WhatsApp: {PH}
- Instagram: https://www.instagram.com/{D['instagram']}/
- Facebook: {D.get('facebook','')}
- YouTube: {D.get('youtube','')}
"""
open(os.path.join(out_dir,'llms.txt'),'w').write(_llms)

# ================= HOMEPAGE V3 (HomeLane-style, offer-first) =================
import urllib.parse as _uq
def _q(p): return '/'.join(_uq.quote(x) for x in p.split('/'))
_adir=os.path.join(_dir,'3d','albums')
_albums={}
for _f in sorted(os.listdir(_adir)) if os.path.isdir(_adir) else []:
    if ' -- ' in _f and _f.lower().endswith(('.jpg','.jpeg','.png','.webp')):
        _albums.setdefault(_f.split(' -- ')[0],[]).append('3d/albums/'+_f)
def _alb(n,i=0):
    a=_albums.get(n) or []
    return _q(a[min(i,len(a)-1)]) if a else 'img/living-foyer.jpg'
_LT=next((p for p in projects if p['slug']=='luxury-3bhk-apartment'),None)
def _lt(i,fb):
    return _LT['imgs'][i] if _LT and len(_LT['imgs'])>i else fb
_hero_imgs=[_lt(9,_alb('Premium Duplex Home')),_lt(3,_alb('Classic Ivory Bedrooms')),_lt(7,_alb('Modern Kitchen & Bedroom Suite')),_lt(10,_alb('Blush & Walnut Home')),_alb('Premium Duplex Home')]
_hero=''.join(f'<img src="{s}" alt="{"Home interior 3D design by Home Scape Interiors" if i==0 else ""}"{" fetchpriority=high" if i==0 else " loading=lazy"}>' for i,s in enumerate(_hero_imgs))
_skip={'ca-office-interior','harapanahalli-home'}
_ord=['luxury-3bhk-apartment','mattikere-home','prestige-apartment','8th-mile-home','living-and-study-room-project','vidyaranyapura-home','sultan-palya-home','living-room-and-tv-unit-project','davangere-independent-house','hale-kere-home','brigade-apartment']
_hp=sorted([p for p in projects if p['slug'] not in _skip and p.get('cover')],key=lambda p:_ord.index(p['slug']) if p['slug'] in _ord else 99)
def _pc(p):
    sub=' · '.join(x for x in [p['kind'],p['area']] if x) or 'Bangalore'
    return f'<a class="hl-card" href="project-{p["slug"]}.html"><div class="hl-img"><img loading="lazy" src="{E(p["cover"])}" alt="{E(p["title"])} – Home Scape Interiors"></div><h3>{E(p["title"])}</h3><p>{E(sub)} · {len(p["imgs"])} photos</p></a>'
_proj_cards=''.join(_pc(p) for p in _hp)
_alb_cards=''.join(f'<a class="hl-card" href="3d-designs.html"><div class="hl-img"><img loading="lazy" src="{_alb(n)}" alt="{E(n)} – 3D interior design"><span class="hl-chip">3D design</span></div><h3>{E(n)}</h3><p>{len(v)} 3D views</p></a>' for n,v in _albums.items())
_strip_imgs=[_q(v[1] if len(v)>1 else v[0]) for v in _albums.values()]
_strip=''.join(f'<img loading="lazy" src="{s}" alt="">' for s in _strip_imgs*2)
_rooms_h=''.join(f'<a class="hl-room" href="{r["slug"]}.html"><img loading="lazy" src="img/{r["img"]}.jpg" alt="{r["name"]} interiors"><span>{r["name"]}</span></a>' for r in ROOMS)
_revs_h=''.join(rev(r) for r in D['reviews'][:6])
_ico=lambda d:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
_I={'home':'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 'cube':'<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 22V12"/><path d="M21 7l-9 5-9-5"/>',
 'doc':'<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h7"/>',
 'bulb':'<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
 'star':'<path d="M12 2l3 6.5 7 .8-5.2 4.8 1.4 7L12 17.7 5.8 21l1.4-7L2 9.3l7-.8z"/>',
 'truck':'<path d="M1 4h14v12H1z"/><path d="M15 8h4l4 4v4h-8"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>'}
_np3=len(_hp)
_rv=[v for v in D['videos'] if v.get('review')]
_vrev=('<section class="hl-sec hl-alt"><div class="wrap"><div class="hl-h"><div><h2>Hear it from our clients</h2><p>Real homeowners, real homes – in their own words.</p></div><a class="btn" href="videos.html">All videos</a></div><div class="vids">'+''.join(vid(v) for v in _rv[:3])+'</div></div></section>') if _rv else ''
_home3=head('Interior Designers in Bangalore | Home Interiors & Modular Kitchens | Home Scape Interiors','Home Scape Interiors – interior designers serving all of Bangalore (North, South, East & West) from our Yelahanka studio. End-to-end home interiors. New Year & Sankranti offer: up to 10% off, free site visit and free 3D design. Modular kitchens, wardrobes and full home interiors.','index.html')+schema()+ \
'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in home_faq]})+'</script>\n'+header('index.html')+f"""
<section class="hl-hero"><div class="slides">{_hero}</div>
<div class="hl-hero-in">
<div class="hl-hcopy">
<span class="hl-badge"><i></i>New Year &amp; Sankranti Offer · Up to 10% OFF</span>
<h1>Your Bangalore home.<br>Designed, built <span>&amp; delivered.</span></h1>
<p class="hl-sub">End-to-end interiors without running around – one team from free 3D design to installation and handover.</p>
<p class="kn">ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್ · ಫ್ರೀ 3D ಡಿಸೈನ್ · ಪೂರ್ತಿ ಪ್ರಾಜೆಕ್ಟ್ ಮೇಲೆ 10% ವರೆಗೆ ರಿಯಾಯಿತಿ</p>
<div class="hl-ctas"><a class="btn p" href="plan-3d.html">Upload floor plan – See it in 3D →</a><a class="btn w" href="quote.html">Get Instant Quotation</a></div>
</div>
{form('Get your FREE 3D design')}
</div>
<div class="hl-dots" aria-hidden="true"><b></b><b></b><b></b><b></b><b></b></div>
</section>

<div class="hl-ticker" aria-label="Offer"><div><span>Up to 10% OFF on your overall project</span><span>FREE 3D design</span><span>FREE site visit</span><span>Complimentary furniture lighting</span><span>Item-wise quotation</span><span>ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ ಆಫರ್</span><span>Up to 10% OFF on your overall project</span><span>FREE 3D design</span><span>FREE site visit</span><span>Complimentary furniture lighting</span><span>Item-wise quotation</span><span>ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ ಆಫರ್</span></div></div>

<section class="hl-usp"><div class="wrap">
<div>{_ico(_I['home'])}<b>Free site visit</b><span>Anywhere in Bangalore</span></div>
<div>{_ico(_I['cube'])}<b>Free 3D design</b><span>See every room first</span></div>
<div>{_ico(_I['doc'])}<b>Item-wise quotation</b><span>Clear and easy to compare</span></div>
<div>{_ico(_I['bulb'])}<b>Furniture lighting</b><span>Complimentary with our units</span></div>
<div>{_ico(_I['truck'])}<b>Install &amp; deep clean</b><span>Included before handover</span></div>
</div><div class="hl-mid"><a class="btn p" href="#book">Book Free Consultation</a></div></section>

<section class="hl-offer" id="offer"><img src="{_lt(12,_alb('Premium Duplex Home',2))}" alt="" loading="lazy"><div class="hl-offer-in">
<div class="hl-fest"><span>Festive Home Offer</span><h2>New Year <em>&amp;</em> Sankranti</h2><p class="kn">ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ ಹಬ್ಬದ ವಿಶೇಷ ಆಫರ್</p></div>
<div class="hl-ocard"><div class="hl-orow"><div><small>Up to</small><b>10% OFF</b><span>on overall project</span></div><i>+</i><div><small>&nbsp;</small><b>FREE</b><span>3D design</span></div><i>+</i><div><small>&nbsp;</small><b>FREE</b><span>Site visit</span></div></div>
<p>Also enjoy complimentary furniture lighting, channels &amp; profiles.*</p><a class="btn w" href="#book">BOOK NOW</a><small class="hl-tc">*Offer valid till Sankranti. Discount of up to 10% depends on final project scope and value, confirmed in your quotation.</small></div>
</div></section>

<section class="hl-sec"><div class="wrap">
<div class="hl-h"><div><h2>Homes we have delivered</h2><p>Real Home Scape projects – photos from finished homes.</p></div><div class="hl-nav"><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button><a href="projects.html">View all</a></div></div>
<div class="hl-rail">{_proj_cards}</div>
</div></section>


<section class="hl-sec hl-feat"><div class="wrap">
<div class="hl-h"><div><span class="hl-kick">Featured project</span><h2>{E(_LT['title']) if _LT else ''}</h2><p>{E(' · '.join(x for x in [_LT['kind'],_LT['area']] if x)) if _LT else ''} – designed and delivered by Home Scape Interiors.</p></div><a class="btn p" href="project-luxury-3bhk-apartment.html">See full project →</a></div>
<div class="hl-mosaic">{''.join(f'<figure data-src="{E(_lt(i,""))}" data-cap="{E(_LT["title"]) if _LT else ""}"><img loading="lazy" src="{E(_lt(i,""))}" alt="{E(_LT["title"]) if _LT else ""} – interior photo"></figure>' for i in (9,2,7,10,13) if _lt(i,""))}</div>
</div></section>
<section class="hl-sec hl-alt"><div class="wrap">
<div class="hl-h"><div><h2>3D designs made for Bangalore homes</h2><p>Every home gets a free 3D design before work starts – explore our design styles.</p></div><div class="hl-nav"><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button><a href="3d-designs.html">View all</a></div></div>
<div class="hl-rail">{_alb_cards}</div>
</div></section>

<div class="hl-strip" aria-hidden="true"><div>{_strip}</div></div>

<section class="hl-sec"><div class="wrap">
<div class="hl-h"><div><h2>Interiors for every room</h2><p>Modular kitchens, wardrobes, TV units, pooja units and more.</p></div></div>
<div class="hl-rooms">{_rooms_h}</div>
</div></section>

<section class="hl-stats"><div class="wrap">
<div class="reveal"><b><span data-count="{_cp}">{_cp}</span>+</b><span>Completed projects</span></div>
<div class="reveal"><b><span data-count="{D['google_rating']}" data-dec="1">{D['google_rating']}</span>★</b><span>Google rating</span></div>
<div class="reveal"><b><span data-count="{D.get('years_experience','8')}">{D.get('years_experience','8')}</span>+</b><span>Years of experience</span></div>
<div class="reveal"><b>₹<span data-count="0">0</span></b><span>Site visit &amp; 3D design</span></div>
</div></section>

<style>
.hx-steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px;counter-reset:s}}
.hx-steps div{{background:#fff;border:1px solid #e9e2d6;border-radius:18px;padding:18px;position:relative}}
.hx-steps em{{font-style:normal;display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#2f2b27;color:#fff;font-weight:700;margin-bottom:8px}}
.hx-steps h3{{margin:0 0 4px;font-size:18px}}.hx-steps p{{margin:0;color:#6b645b;font-size:14.5px}}
.hx-note{{margin-top:14px;color:#6b645b;font-size:14px}}
.hx-war{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px}}
.hx-war div{{background:#2f2b27;color:#fff;border-radius:20px;padding:22px}}
.hx-war b{{display:block;font-family:"Plus Jakarta Sans",Inter,sans-serif;font-size:34px;line-height:1.1}}
.hx-war span{{display:block;font-weight:600;margin:6px 0 4px}}.hx-war small{{color:#d9cfc2;font-size:14px;line-height:1.45;display:block}}
.hx-cta{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:14px}}
.hx-cta a{{display:block;background:#fff;border:1.5px solid #e9e2d6;border-radius:20px;padding:22px;text-decoration:none;color:inherit}}
.hx-cta a:hover{{border-color:#2f2b27}}.hx-cta i{{font-style:normal;font-size:30px}}.hx-cta h3{{margin:8px 0 4px;font-size:20px}}.hx-cta p{{margin:0 0 12px;color:#6b645b}}.hx-cta u{{font-weight:700;text-decoration:none;color:#2f2b27}}
</style>
<section class="hl-sec"><div class="wrap">
<div class="hl-h"><div><h2>Our process – from first call to handover</h2><p>One team handles everything. You always know what happens next.</p></div></div>
<div class="hx-steps">
<div><em>1</em><h3>Free site visit</h3><p>Our designer visits your home anywhere in Bangalore and takes exact measurements.</p></div>
<div><em>2</em><h3>Layout &amp; item-wise quotation</h3><p>Clear sq ft × rate for every item – kitchen, wardrobes, TV unit, ceiling and more.</p></div>
<div><em>3</em><h3>Free 3D design</h3><p>Once you approve the quotation, see every room in 3D and change anything you like.</p></div>
<div><em>4</em><h3>Agreement &amp; booking</h3><p>Written agreement with item list, payment schedule and 10-year warranty.</p></div>
<div><em>5</em><h3>Production &amp; site work</h3><p>Units are made and fitted, with regular site supervision and updates to you.</p></div>
<div><em>6</em><h3>Installation, cleaning &amp; handover</h3><p>Final fitting, deep cleaning and a walkthrough before we hand over your keys.</p></div>
</div>
<p class="hx-note">Your project timeline is written in your agreement, based on your scope. <span class="kn">ಪ್ರತಿ step ನ ಸಮಯ ನಿಮ್ಮ agreement ಅಲ್ಲೇ ಬರೆದಿರುತ್ತೆ.</span></p>
</div></section>

<section class="hl-sec hl-alt" id="warranty"><div class="wrap">
<div class="hl-h"><div><span class="hl-kick">Peace of mind</span><h2>Warranty you get in writing</h2><p>No verbal promises – everything is in your signed agreement.</p></div></div>
<div class="hx-war">
<div><b>10 years</b><span>Written warranty</span><small>Every Home Scape project comes with a 10-year warranty, written into your agreement – at no extra cost.</small></div>
<div><b>25 years</b><span>Plywood certificate</span><small>You also get a separate 25-year warranty certificate for the plywood used in your home.</small></div>
<div><b>Stamp paper</b><span>Legal agreement</span><small>Your agreement is on Karnataka government stamp paper and notarised – item list, prices and payment schedule included.</small></div>
</div>
</div></section>

<section class="hl-sec"><div class="wrap">
<div class="hl-h"><div><h2>Start your home in the way that suits you</h2></div></div>
<div class="hx-cta">
<a href="plan-3d.html"><i>📐</i><h3>Your floor plan in 3D</h3><p>Upload your plan, tap the walls and see your home in 3D instantly – add kitchen, wardrobes, TV unit and more.</p><u>Try it free →</u></a>
<a href="quote.html"><i>🧮</i><h3>Instant item-wise quotation</h3><p>Choose your package and items – see sq ft, rate and amount in 2 minutes.</p><u>Get quotation →</u></a>
<a href="studio-visit.html"><i>🏠</i><h3>Visit our studio</h3><p>See laminates, acrylic, PU finishes and hardware at Kogilu Main Road, Yelahanka.</p><u>Book a slot →</u></a>
</div>
</div></section>
{_vrev}

<section class="hl-sec hl-alt"><div class="wrap">
<div class="hl-h"><div><h2>What our customers say</h2><p>Rated {D['google_rating']} on Google by Bangalore homeowners.</p></div><div class="hl-nav"><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button><a href="reviews.html">All reviews</a></div></div>
<div class="hl-rail hl-revs">{_revs_h}</div>
</div></section>

<section class="hl-calc"><div class="wrap"><div><h2>How much will your home interiors cost?</h2><p>Get your exact item-wise quotation in 2 minutes – kitchen, wardrobes, TV unit and more, at real Home Scape rates.</p></div><a class="btn w" href="quote.html">Get item-wise quotation →</a></div></section>

<section class="hl-book" id="book"><div class="wrap">
<div><span class="hl-badge dark"><i></i>Offer valid till Sankranti</span><h2>Book your free 3D design session</h2><p>Studio on Kogilu Main Road, Yelahanka. Our designers visit homes all over Bangalore.</p>
<p class="kn">30 ಸೆಕೆಂಡ್ ಫಾರ್ಮ್ ತುಂಬಿ – ನಮ್ಮ ಡಿಸೈನರ್ ನಿಮಗೆ ಕಾಲ್ ಮಾಡ್ತಾರೆ.</p>
<ul class="hl-ticks"><li>Free site visit &amp; measurement</li><li>Free 3D design of every room</li><li>Up to 10% OFF this festive season</li></ul></div>
{form('Book your FREE site visit')}
</div></section>

<section class="hl-sec hl-alt hl-local"><div class="wrap">
<div class="hl-h"><div><span class="hl-kick">All over Bangalore</span><h2>Interior designers in Bangalore</h2></div></div>
<div class="hl-localtxt"><p>Home Scape Interiors does home interiors <strong>all over Bangalore</strong> – North, South, East and West. Our designers come for free site visits, measurements and regular supervision in areas like Yelahanka, Hebbal, Vidyaranyapura, Kalyan Nagar, Whitefield, Vijayanagar, Attiguppe, Jayanagar and Electronic City. Our studio is on 4th Cross Main, <strong>Kogilu Main Road</strong>, Yelahanka, near Sangita Mobiles.</p>
<p>We do complete home interiors for apartments, independent houses and villas – modular kitchens, wardrobes, TV units, pooja units, false ceilings and bathroom works – with an item-wise quotation and a free 3D design before work starts. Get an item-wise quotation for your home in 2 minutes on our website. You are welcome to visit our studio to see laminates, hardware and finishes.</p>
<p class="kn">ಬೆಂಗಳೂರಿನಲ್ಲಿ ಇಂಟೀರಿಯರ್ ಡಿಸೈನರ್ ಹುಡುಕ್ತಿದ್ದೀರಾ? ಬೆಂಗಳೂರಿನ ಯಾವ ಮೂಲೆಯಲ್ಲಿದ್ರೂ ನಾವು ಬರ್ತೀವಿ – ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್, ಫ್ರೀ 3D ಡಿಸೈನ್.</p></div>
<div class="hl-chips">{''.join(f'<a href="interior-designers-{k}.html">Interior designers in {n}</a>' for k,n,*_ in LOCAL)}<a href="interior-designers-north-bangalore.html">North Bangalore</a><a href="https://www.google.com/maps?cid=1378356161994664532" rel="noopener">Get directions to our Yelahanka studio →</a></div>
</div></section>
<section class="hl-sec"><div class="wrap hl-faq"><h2>Frequently asked questions</h2>{faq(home_faq)}</div></section>
<script>
document.querySelectorAll('.hl-sec').forEach(s=>{{const r=s.querySelector('.hl-rail');if(!r)return;const st=()=>r.clientWidth*0.85;s.querySelector('.next')?.addEventListener('click',()=>r.scrollBy({{left:st(),behavior:'smooth'}}));s.querySelector('.prev')?.addEventListener('click',()=>r.scrollBy({{left:-st(),behavior:'smooth'}}))}});
(()=>{{const d=[...document.querySelectorAll('.hl-dots b')],sl=[...document.querySelectorAll('.hl-hero .slides img')];if(!d.length)return;const sync=()=>{{const k=sl.findIndex(i=>i.classList.contains('on'));d.forEach((b,i)=>b.classList.toggle('on',i===k))}};sync();setInterval(sync,400)}})();
</script>
"""+footer()
_home3=_home3.replace('<section class="hl-usp">',HABBA.replace('</div></div>\n<script>','</div></div>'+MEANING+'\n<script>',1)+'<section class="hl-usp">',1)
_home3=_home3.replace('<div class="hl-hcopy">','<div class="hl-hcopy">'+LOCK,1)
_home3=_home3.replace('<div class="hl-hero-in">','<span class="fx-kolam" aria-hidden="true"></span><span class="fx-diyas" aria-hidden="true"><i></i><i></i><i></i></span><span class="fx-vines" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="fx-pot l" aria-hidden="true"></span><span class="fx-pot r" aria-hidden="true"></span><span class="fx-cane l" aria-hidden="true"></span><span class="fx-cane r" aria-hidden="true"></span><div class="hl-hero-in">',1)
open(os.path.join(out_dir,'index.html'),'w').write(_home3)
