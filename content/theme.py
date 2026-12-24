# Applies the new design after build.py has written every page.
import re as _re, json as _j, glob as _g
_T=_j.load(open(os.path.join(_dir,'content','theme.json')))
_FEST='Christmas, New Year &amp; Sankranti'
_SWAP=[
 ('New Year & Sankranti','Christmas, New Year & Sankranti'),('New Year &amp; Sankranti',_FEST),
 ('ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ','ಕ್ರಿಸ್‌ಮಸ್, ಹೊಸ ವರ್ಷ &amp; ಸಂಕ್ರಾಂತಿ'),
 ('Free 3D design included. We reply on WhatsApp.','We measure your home and give an item-wise quotation. We reply on WhatsApp.'),
 ('Free site visit anywhere in Bangalore. See your home in 3D before work starts – then decide.','Free site visit anywhere in Bangalore. You get an item-wise quotation first. Once you approve it, the 3D design is free.'),
 ('See every room in 3D and change anything before work starts.','Once you approve the quotation, we design every room in 3D free of cost.'),
 ('See every room and change anything.','Free once you approve the quotation.'),
 ('take measurements and prepare a 3D design free of cost, so you can see the look before work starts','take measurements and give an item-wise quotation. Once you approve it, the complete 3D design is free'),
 ('We visit, measure, share the 3D design and give a clear item-wise quotation','We visit, measure and give a clear item-wise quotation'),
 ('3D designs from','3D designs from'),
 ('every home we do starts as a 3D design, free for you. See it on screen before anything is built.','your 3D design is free once you approve the quotation. See it on screen before anything is built.'),
 ('Every home we do starts as a 3D design – free for you','Your 3D design is free once you approve the quotation'),
 ('The site visit, measurements and 3D design are free. You decide after seeing the design and quotation','The site visit and measurements are free. You decide after seeing the quotation, and the 3D design is free once you approve it'),
 ('an item-wise quotation after the free site visit and 3D design','an item-wise quotation after the free site visit'),
 ('After a free site visit we prepare a 3D design and an item-wise quotation that matches your budget','After a free site visit we prepare an item-wise quotation that matches your budget. The 3D design is free once you approve it'),
 ('Your exact item-wise quote comes after a FREE site visit and FREE 3D design','Your exact item-wise quote comes after a free site visit'),
 ('after the free site visit and free 3D design','after the free site visit'),
 ('Free 3D design before work starts','Free 3D design once you approve the quotation'),
 ('Free 3D design of your rooms.','Free 3D design once you approve the quotation.'),
 ('full home interiors with free 3D design','full home interiors'),
 ('Book free 3D design','Book a free site visit'),('Get my free 3D design','Book a free site visit'),
 ('free site visit and free 3D design','free site visit'),('Free site visit and free 3D design','Free site visit'),('Free site visit and 3D design','Free site visit'),
 ('Free site visit, free 3D design','Free site visit'),('free site visit, free 3D design','free site visit'),
 ('Do you give a free site visit and 3D design?','Is the site visit and 3D design free?'),
 ('%20free%20site%20visit%20and%203D%20design','%20free%20site%20visit'),
 ('ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್, ಫ್ರೀ 3D ಡಿಸೈನ್','ಫ್ರೀ ಸೈಟ್ ವಿಸಿಟ್'),
 ('See it before we build','After you approve the quotation'),
 ('<b>FREE</b><span>3D design of every room</span>','<b>FREE</b><span>3D design, once you approve the quotation</span>'),
]
_STEP=_re.compile(r'(<div><h3>Free 3D design</h3>.*?</div>)\s*(<div><h3>Clear quotation</h3>.*?</div>)',_re.S)
_AREA=_re.compile(r'(<div><h3>2\. Free 3D design</h3>.*?</div>)(\s*)(<div><h3>3\. Item-wise quote</h3>.*?</div>)',_re.S)
_css='<link rel="stylesheet" href="theme.css?v=20261224b">\n'
_menu="<script>(()=>{const h=document.getElementById('hd'),b=document.getElementById('hmb');b.onclick=()=>b.setAttribute('aria-expanded',h.classList.toggle('open'))})()</script>\n"
for _f in _g.glob(os.path.join(out_dir,'*.html')):
    _n=os.path.basename(_f)
    if _n.startswith('google') or _n=='index.html': continue
    _x=open(_f).read()
    if '<div class="top">' not in _x: continue
    for _a,_b in _SWAP: _x=_x.replace(_a,_b)
    _x=_re.sub(r'(>\s*)1 videos',r'\g<1>1 video',_x);_x=_x.replace('· 1 videos','· 1 video')
    _x=_AREA.sub(lambda m:m.group(3).replace('3. ','2. ',1)+m.group(2)+m.group(1).replace('2. ','3. ',1).replace('See your kitchen, wardrobes, TV unit and ceiling in 3D before any work starts.','Once you approve the quotation, see your kitchen, wardrobes, TV unit and ceiling in 3D.'),_x)
    _x=_STEP.sub(r'\2\n\1',_x)
    _x=_re.sub(r'"aggregateRating": \{.*?\}, ','',_x)
    _book='#book' if 'id="book"' in _x else '#contact' if 'id="contact"' in _x else 'index.html#visit'
    _h=_T['header'].replace('@@BOOK@@',_book)
    _x=_re.sub(r'<div class="top">.*?</header>',lambda m:_h,_x,count=1,flags=_re.S)
    _x=_re.sub(r'<footer>.*?</footer>',lambda m:_T['footer']+_menu,_x,count=1,flags=_re.S)
    _x=_re.sub(r'<nav class="mbar".*?</nav>','',_x,count=1,flags=_re.S)
    _x=_re.sub(r'<link href="https://fonts\.googleapis[^>]*>\n','',_x);_x=_re.sub(r'<link rel="preconnect"[^\n]*\n','',_x)
    _x=_re.sub(r'<link rel="stylesheet" href="site\.css[^>]*>\n?',lambda m:m.group(0).rstrip()+'\n'+_css,_x)
    _x=_x.replace('site.js?v=20261221a','site.js?v=20261224').replace('Partner studio: EPIC','Partner studio: EPIC')
    open(_f,'w').write(_x)
open(os.path.join(out_dir,'index.html'),'w').write(open(os.path.join(_dir,'content','home.tpl')).read())
open(os.path.join(out_dir,'llms.txt'),'w').write(open(os.path.join(_dir,'content','llms.tpl')).read())
print('theme applied')
