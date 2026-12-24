# Search pages added after build.py's own pages and before theme.py styles them.
import re as _re
_BIZ={"@id":SITE+"#business"};_EP={"@id":SITE+"#epic-studio"}
def _svc(name,desc,slug,prov=_BIZ,offers=None):
    d={"@context":"https://schema.org","@type":"Service","name":name,"description":desc,"url":SITE+slug,"provider":prov,"areaServed":{"@type":"City","name":"Bengaluru"}}
    if offers: d["offers"]=offers
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>\n'
def _off(n,a,b=None):
    s={"@type":"PriceSpecification","priceCurrency":"INR","minPrice":a*100000}
    if b: s["maxPrice"]=b*100000
    return {"@type":"Offer","name":n,"priceSpecification":s}
def _table(rows,cap,heads):
    return f'<div class="ptw"><table class="pt"><caption>{E(cap)}</caption><thead><tr>'+''.join(f'<th scope="col">{E(h)}</th>' for h in heads)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+E(r[0])+'</th>'+''.join(f'<td>{E(c)}</td>' for c in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
_NOTE='<p class="ptn">Usual range for full home interiors by Home Scape Interiors. Your home size, rooms, materials and finishes decide the final price, and it is confirmed in an item-wise quotation after the site visit.</p>'
PRICE=_table([('2 BHK','₹7–9 lakh','₹9–12 lakh','₹12 lakh or more'),('3 BHK','₹8–10 lakh','₹12–15 lakh','₹15–20 lakh'),('4 BHK and villa','Quoted after site visit','Quoted after site visit','Quoted after site visit')],'Full home interior cost in Bangalore',['Home','Basic','Premium','Luxury'])+_NOTE
_HOMES=[('2bhk-interior-design-bangalore.html','2 BHK interiors','bedroom-false-ceiling','From ₹7 lakh'),('3bhk-interior-design-bangalore.html','3 BHK interiors','living-foyer','From ₹8 lakh'),('4bhk-villa-interior-design-bangalore.html','4 BHK and villa interiors','h-d-duplex','Quoted after site visit'),('office-interior-designers-bangalore.html','Office interiors','h-pj-whitefield','Planned around your team'),('false-ceiling-design-bangalore.html','False ceiling','kids-bedroom','Gypsum, cove and profile lights'),('epic-architect-design-studio-bangalore.html','EPIC Architect Design Studio','h-epic-hero','Design consultancy')]
def _tiles(skip=''): return '<div class="rooms">'+''.join(f'<a href="{s}"><img loading="lazy" src="img/{i}.jpg" alt="{E(n)} in Bangalore"><span>{E(n)}<small>{E(t)}</small></span></a>' for s,n,i,t in _HOMES if s!=skip)+'</div>'
def _why(items): return '<div class="why">'+''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in items)+'</div>'
def _sec(h,body,soft=False,lead=''): return f'<section class="band{" soft" if soft else ""}"><div class="wrap"><h2>{E(h)}</h2>'+(f'<p class="lead" style="max-width:70ch">{E(lead)}</p>' if lead else '')+body+'</div></section>\n'
def _proj(slugs): return '<div class="pgrid">'+''.join(pcard(PBY[s]) for s in slugs if s in PBY)+'</div>'
CHOOSE=[('See real finished homes','Ask for photos of completed homes, not only 3D images. If possible, visit the studio and touch the laminates and hardware.'),
 ('Ask for an item-wise quotation','Each item should show its size, material, finish and rate. That is the only fair way to compare two designers.'),
 ('Check the plywood in writing','Kitchens and wet areas need better plywood than a bedroom wardrobe. Make sure the grade is written in the quotation.'),
 ('Know who supervises the site','Ask who will visit while the work is going on, and who you should call if something is wrong.'),
 ('Read the reviews','Look at the Google reviews and check what customers say about quality and behaviour, not only the star rating.'),
 ('Get the warranty in writing','A warranty only helps when it is on paper. Ask for it before you approve the quotation.')]
_new={}
def _page(slug,title,desc,img,crumb,h1,lead,f,body,svc,kn=''):
    _new[slug]=head(title,desc,slug,img)+schema()+svc+faqschema(f)+header('')+page_hero(img,crumb,h1,lead,kn)+body+f'<section class="band soft"><div class="wrap faq"><h2>Common questions</h2>{faq(f)}</div></section>'+_sec('More from our studio',_tiles(slug))+contact()+footer()

_page('2bhk-interior-design-bangalore.html','2 BHK Interior Design Cost in Bangalore, From ₹7 Lakh | Home Scape','2 BHK interior design in Bangalore from ₹7 lakh. See Basic, Premium and Luxury prices, what to plan in each room and real homes finished by Home Scape Interiors.','bedroom-false-ceiling','2 BHK interiors','2 BHK interior design in Bangalore','Full 2 BHK interiors usually cost ₹7–9 lakh in Basic, ₹9–12 lakh in Premium and ₹12 lakh or more in Luxury.',
 [('How much does 2 BHK interior design cost in Bangalore?','With Home Scape Interiors, full 2 BHK interiors usually cost ₹7–9 lakh for Basic, ₹9–12 lakh for Premium and ₹12 lakh or more for Luxury. Home size, rooms and finishes decide the final price.'),
  ('Which rooms should I finish first in a 2 BHK?','Start with the kitchen and wardrobes, because you need them from the first day. The TV unit, pooja unit and false ceiling can follow.'),
  ('How can I make a small 2 BHK look bigger?','Take wardrobes up to the ceiling, use sliding shutters where there is little walking space, keep large surfaces in light colours and use wall-mounted TV and pooja units.'),
  ('Can I do only the kitchen and wardrobes in my 2 BHK?','Yes. You can do a single item or the full home.')],
 _sec('2 BHK interior cost',_table([('Basic','₹7–9 lakh','Durable, good-value materials'),('Premium','₹9–12 lakh','Better finishes and more detailing'),('Luxury','₹12 lakh or more','Theme-based, statement design')],'Full 2 BHK interiors',['Finish','Usual cost','What it means'])+_NOTE+'<p style="margin-top:20px"><a class="btn p" href="interior-cost-calculator.html">Check my home’s cost</a></p>')+
 _sec('What to plan in a 2 BHK',_why([('Kitchen','Base and wall units, a tall unit if there is space, and room for the chimney, hob and fridge.'),('Two bedrooms','Wardrobes with lofts, a storage bed and a dressing unit or study table.'),('Living and dining','TV unit, shoe rack at the entrance, and a crockery unit near the dining table.'),('Pooja','A wall-mounted unit takes little space and fits in the living or dining area.'),('Ceiling and lights','Plan the ceiling with the electrical points, before painting.'),('Utility and bath','Washing machine unit, vanity and mirror in materials suited to wet areas.')]),True)+
 _sec('Homes we have finished',_proj(['brigade-apartment','prestige-apartment','mattikere-home'])),
 _svc('2 BHK interior design in Bangalore','Full 2 BHK home interiors: kitchen, wardrobes, TV unit, pooja unit, false ceiling and lighting.','2bhk-interior-design-bangalore.html',offers=[_off('2 BHK, Basic',7,9),_off('2 BHK, Premium',9,12),_off('2 BHK, Luxury',12)]),'2BHK ಮನೆ ಇಂಟೀರಿಯರ್')

_page('3bhk-interior-design-bangalore.html','3 BHK Interior Design Cost in Bangalore, From ₹8 Lakh | Home Scape','3 BHK interior design in Bangalore from ₹8 lakh. See Basic, Premium and Luxury prices, room-by-room planning and real homes finished by Home Scape Interiors.','living-foyer','3 BHK interiors','3 BHK interior design in Bangalore','Full 3 BHK interiors usually cost ₹8–10 lakh in Basic, ₹12–15 lakh in Premium and ₹15–20 lakh in Luxury.',
 [('How much does 3 BHK interior design cost in Bangalore?','With Home Scape Interiors, full 3 BHK interiors usually cost ₹8–10 lakh for Basic, ₹12–15 lakh for Premium and ₹15–20 lakh for Luxury. Home size, rooms and finishes decide the final price.'),
  ('What can I do with the third bedroom?','Most families use it as a kids room, a parents’ room, or a guest room with a study table. Decide this first, because it changes the wardrobe and the electrical points.'),
  ('Can I mix Basic and Premium finishes?','Yes. Many homes keep simple laminate inside the bedrooms and spend more on the kitchen and the TV wall, which are seen and used most.'),
  ('Can I do a 3 BHK in stages?','Yes. Start with the kitchen and wardrobes and add the TV unit, pooja unit and ceiling later. Tell us at the start, so the electrical points are planned for everything.')],
 _sec('3 BHK interior cost',_table([('Basic','₹8–10 lakh','Durable, good-value materials'),('Premium','₹12–15 lakh','Better finishes and more detailing'),('Luxury','₹15–20 lakh','Theme-based, statement design')],'Full 3 BHK interiors',['Finish','Usual cost','What it means'])+_NOTE+'<p style="margin-top:20px"><a class="btn p" href="interior-cost-calculator.html">Check my home’s cost</a></p>')+
 _sec('What to plan in a 3 BHK',_why([('Kitchen and utility','Work out the stove, sink and fridge first, then drawers, tall unit and utility storage.'),('Master bedroom','Full-height wardrobe, headboard panel, dressing unit and soft lighting.'),('Kids or parents’ room','Study table and open shelves for children, or easy-reach storage for parents.'),('Guest room','A storage bed and a simple wardrobe keep the cost low.'),('Living and dining','TV wall, foyer storage, crockery unit and a partition if the hall is long.'),('Pooja','A wall unit or a small pooja room with glass doors and warm light.')]),True)+
 _sec('Homes we have finished',_proj(['luxury-3bhk-apartment','brigade-apartment','8th-mile-home'])),
 _svc('3 BHK interior design in Bangalore','Full 3 BHK home interiors: kitchen, wardrobes, TV unit, pooja unit, false ceiling and lighting.','3bhk-interior-design-bangalore.html',offers=[_off('3 BHK, Basic',8,10),_off('3 BHK, Premium',12,15),_off('3 BHK, Luxury',15,20)]),'3BHK ಮನೆ ಇಂಟೀರಿಯರ್')

_page('4bhk-villa-interior-design-bangalore.html','4 BHK, Duplex and Villa Interior Designers in Bangalore | Home Scape','Interior design for 4 BHK homes, duplex houses and villas in Bangalore. Planned floor by floor and quoted item by item after a free site visit.','h-d-duplex','4 BHK and villa interiors','4 BHK, duplex and villa interiors in Bangalore','Large homes differ too much for one fixed rate, so we visit first and then give an item-wise quotation.',
 [('How much do villa interiors cost in Bangalore?','We quote 4 BHK homes, duplex houses and villas after a free site visit, because the number of floors, rooms and finishes changes the price a lot. The quotation lists each item separately.'),
  ('When should I call the interior designer for a new house?','Before the electrical and plumbing work. Then the switches, lights, AC points and kitchen pipes come exactly where the furniture needs them.'),
  ('Do you do independent houses and duplex homes?','Yes. We do independent houses, duplex homes, villas and apartments.'),
  ('Can I buy the materials myself for my house?','Yes, through EPIC Architect Design Studio. You buy the materials and hardware, and EPIC does the design and execution for a consultancy charge.')],
 _sec('What to plan in a large home',_why([('Entrance and foyer','First view of the house: shoe storage, a feature wall and good light.'),('Double-height living','Panelling and lighting that suit the height, with the TV wall kept in proportion.'),('Staircase','Railing, wall finish and storage below the steps.'),('Pooja room','A separate room with doors, stone or back-lit panel and storage for daily items.'),('Kitchen and utility','Room for more than one person to cook, with a separate wash and store area.'),('Bedrooms on each floor','A ground floor room for parents, and full wardrobes for each bedroom.')]))+
 _sec('Independent houses and homes we have finished',_proj(['davangere-independent-house','mattikere-home','vidyaranyapura-home']),True)+
 _sec('Cost by home size',PRICE),
 _svc('4 BHK, duplex and villa interior design in Bangalore','Interiors for 4 BHK homes, duplex houses and villas, quoted item by item after a site visit.','4bhk-villa-interior-design-bangalore.html'),'ವಿಲ್ಲಾ ಮತ್ತು ಡುಪ್ಲೆಕ್ಸ್ ಮನೆ ಇಂಟೀರಿಯರ್')

_page('office-interior-designers-bangalore.html','Office Interior Designers in Bangalore, CA Offices | Home Scape','Office interior design in Bangalore: reception, cabins, workstations, storage and lighting. See the chartered accountant office built by Home Scape Interiors.','h-pj-whitefield','Office interiors','Office interior designers in Bangalore','Reception, cabins, workstations, file storage and lighting, planned around how your team works.',
 [('Do you design small offices?','Yes. We have planned and built an office for a chartered accountancy firm in Bangalore, from an empty space to a ready workplace.'),
  ('How much do office interiors cost?','It depends on the area, number of seats, cabins, ceiling and lighting. We visit, measure and give an item-wise quotation.'),
  ('What should a CA or professional office include?','A reception, a cabin or meeting room where clients can talk privately, workstations, and closed storage for files.'),
  ('Which areas do you cover for office interiors?','All of Bangalore. Our studio is on Kogilu Main Road, Yelahanka.')],
 _sec('What we plan in an office',_why([('Reception','A clear entrance with your name, seating and a counter.'),('Cabins and meeting room','Privacy for client conversations, with glass or solid partitions.'),('Workstations','Desk sizes, wiring and storage planned for each seat.'),('File storage','Closed units and overhead storage, so desks stay clear.'),('Lighting and ceiling','Even light on desks, softer light in the cabin and reception.'),('Pantry and utility','A small counter and storage, if the space allows.')]))+
 _sec('Office and commercial projects',_proj(['ca-office-interior','living-and-study-room-project']),True),
 _svc('Office interior design in Bangalore','Office interiors: reception, cabins, workstations, storage, ceiling and lighting.','office-interior-designers-bangalore.html'),'ಆಫೀಸ್ ಇಂಟೀರಿಯರ್')

_page('false-ceiling-design-bangalore.html','False Ceiling Design in Bangalore: Living, Bedroom | Home Scape','False ceiling design in Bangalore for living rooms, bedrooms and offices. Gypsum ceilings with cove and profile lights, planned with your furniture and wiring.','kids-bedroom','False ceiling','False ceiling design in Bangalore','Gypsum ceilings with cove lights, LED profiles and fan-centre designs, planned with the room below them.',
 [('How much does a false ceiling cost?','It depends on the area, the number of levels and the lights. We measure the room and show the ceiling as a separate item in your quotation.'),
  ('When should the false ceiling be done?','After the electrical points are decided and before the final coat of paint. Doing it later means breaking and repainting.'),
  ('Will a false ceiling make my room look low?','It can, if the room is already low. In that case a border ceiling or a single light profile keeps the height in the centre.'),
  ('Can you do only the false ceiling?','Tell us the rooms and we will confirm at the site visit. Many customers do the ceiling along with the TV unit and wardrobes, so the lights line up.')],
 _sec('Ceiling ideas for each room',_why([('Living room','A cove around the hall with a warm glow, and spots over the TV wall.'),('Master bedroom','Soft indirect light and a clean centre for the fan.'),('Kids room','A simple shape with a bright, even light for study.'),('Dining','A small drop above the table to hold a hanging light.'),('Pooja area','A single warm light focused on the unit.'),('Office','Even light over the desks and a neater line for wiring.')]))+
 _sec('Homes with ceilings by our team',_proj(['luxury-3bhk-apartment','prestige-apartment','mattikere-home']),True),
 _svc('False ceiling design in Bangalore','Gypsum false ceilings with cove lights and LED profiles for homes and offices.','false-ceiling-design-bangalore.html'),'ಫಾಲ್ಸ್ ಸೀಲಿಂಗ್ ಡಿಸೈನ್')

_CH=_table([('2D drawings and 3D design','Charged','Plans, elevations and 3D views of your rooms'),('Consultancy','Charged','Material, hardware, paint and electrical selection, and guidance through the project'),('Site supervision','Charged','Site visits to check measurements, quality and finishing'),('Cut list','Quoted with the project','Panel sizes, so you know what material to buy'),('Carpentry and execution','Carpentry charges','Our team does the work with your materials'),('Materials and hardware','You buy directly','No material supply by EPIC')],'How EPIC charges',['Service','Charge','What you get'])
_page('epic-architect-design-studio-bangalore.html','EPIC Architect Design Studio, Yelahanka | House Design, North Bangalore','EPIC Architect Design Studio in Yelahanka, North Bangalore. Home design consultancy: 2D drawings, 3D design, cut lists, site supervision and carpentry with your own materials.','h-epic-hero','EPIC Architect Design Studio','Architect and home design studio in North Bangalore','EPIC Architect Design Studio designs, supervises and executes your home. You buy the materials and hardware yourself.',
 [('What is EPIC Architect Design Studio?','EPIC Architect Design Studio is a design and execution consultancy on Kogilu Main Road, Yelahanka, North Bangalore. It provides 2D drawings, 3D design, cut lists, site supervision, carpentry and complete execution. The customer buys the materials and hardware.'),
  ('Does EPIC charge for 3D design?','Yes. EPIC is a consultancy, so 3D design, consultancy and site supervision are charged. The free 3D design offer is for Home Scape Interiors projects, after the quotation is approved.'),
  ('How much does EPIC charge?','The charge depends on the size of the project and the services you choose. Send us your area and requirement on WhatsApp and we will tell you the charges for your project.'),
  ('Can I hire EPIC only for 3D design or only for site supervision?','Yes. You can take the full project or a single service.'),
  ('Can I use my own carpenter?','Yes. EPIC can give you the drawings, 3D design and cut list and supervise the site while your carpenter does the work.'),
  ('Does EPIC do digital marketing?','Yes. EPIC also offers digital marketing for businesses, as a separate paid service.')],
 _sec('What EPIC does',_why([(t,d) for t,d in EPIC_ITEMS if t!='Digital marketing']))+
 _sec('Charges',_CH+'<p class="ptn">The amount depends on project size and the services you choose. We confirm it for your project before you start.</p><p style="margin-top:20px"><a class="btn p" href="index.html#epic">Ask EPIC for charges</a></p>',True)+
 _sec('How a project runs',_why([('1. Measure and draw','We measure the site and prepare 2D drawings and 3D design.'),('2. Cut list','You get panel sizes, so you know how much material to buy.'),('3. You buy','You choose and pay for plywood, laminate and hardware directly at the shop.'),('4. Carpentry','Our team or your own carpenter makes and fits everything.'),('5. Supervision','We check measurements, quality and finishing at the site.'),('6. Handover','A final check with you before the work is closed.')]))+
 _sec('EPIC or Home Scape Interiors?',_table([('Materials and hardware','You buy','We supply'),('3D design','Charged','Free once you approve the quotation'),('Site supervision','Charged','Part of the project'),('Best for','People who want to choose and buy materials','People who want one team to handle everything')],'Two partner studios at the same address',['','EPIC Architect Design Studio','Home Scape Interiors']),True)+
 _sec('Digital marketing','<p style="margin-top:18px"><a class="btn g" href="https://wa.me/'+WA+'?text=Hi%20EPIC%2C%20I%20want%20to%20know%20about%20digital%20marketing.">Ask about digital marketing</a></p>',lead='EPIC also offers digital marketing for businesses. It is a separate service, so you can take it without a design project.'),
 _svc('Home design consultancy, 3D design and site supervision','2D drawings, 3D design, cut lists, site supervision, carpentry and execution using materials bought by the customer. Consultancy, 3D design and site supervision are charged.','epic-architect-design-studio-bangalore.html',_EP),'ಎಪಿಕ್ ಆರ್ಕಿಟೆಕ್ಟ್ ಡಿಸೈನ್ ಸ್ಟುಡಿಯೋ')
for _n,_x in _new.items(): open(os.path.join(out_dir,_n),'w').write(_x)

# --- stronger existing pages
def _ed(n,fn):
    p=os.path.join(out_dir,n);x=open(p).read();y=fn(x);assert y!=x,n;open(p,'w').write(y)
_C='<section class="band cta" id="contact">'
def _before(x,add): assert x.count(_C)==1;return x.replace(_C,add+_C)
def _after_hero(x,add):
    i=x.index('</section>',x.index('<section class="ph">'))+10;return x[:i]+'\n'+add+x[i:]
_ed('interior-design-cost-bangalore.html',lambda x:_before(_after_hero(x,_sec('Interior cost by home size',PRICE)),_sec('How to compare two quotations',_why(CHOOSE[1:4]),True)+_sec('Cost pages by home',_tiles())))
_ed('interior-designers-bangalore.html',lambda x:_before(x,_sec('What home interiors cost in Bangalore',PRICE,True)+_sec('How to choose an interior designer in Bangalore',_why(CHOOSE))+_sec('Homes and offices we design',_tiles(),True)))
for k,n,*_ in LOCAL:
    _ed(f'interior-designers-{k}.html',lambda x:_before(x,_sec(f'Interior design cost in {n}',PRICE)+_sec(f'Homes and offices we design in {n}',_tiles(),True)))
for z in ZONES: _ed(z['slug']+'.html',lambda x:_before(x,_sec(f'Interior design cost in {z["name"]}',PRICE,True)))

# --- structured data on every inner page: one business id, breadcrumbs
for _n in os.listdir(out_dir):
    if not _n.endswith('.html') or _n=='index.html': continue
    _p=os.path.join(out_dir,_n);_x=open(_p).read()
    if '<div class="top">' not in _x: continue
    _x=_x.replace('"@type": "HomeAndConstructionBusiness", "name"','"@type": "HomeAndConstructionBusiness", "@id": "'+SITE+'#business", "name"')
    _m=_re.search(r'<h1>(.*?)</h1>',_x,_re.S)
    if _m:
        import html as _html
        _t=_html.unescape(_re.sub('<.*?>','',_m[1])).strip();_c=[('Home',SITE)]
        if _n.startswith('project-'): _c.append(('Projects',SITE+'projects.html'))
        if _n.startswith('interior-designers-') and _n!='interior-designers-bangalore.html': _c.append(('Areas we serve',SITE+'interior-designers-bangalore.html'))
        _c.append((_t,SITE+_n))
        _x=_x.replace('<title>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":a,"item":b} for i,(a,b) in enumerate(_c)]},ensure_ascii=False)+'</script>\n<title>',1)
    open(_p,'w').write(_x)
_sm=os.path.join(out_dir,'sitemap.xml');_s=open(_sm).read()
_s=_s.replace('</urlset>',''.join(f'<url><loc>{SITE}{n}</loc></url>' for n in _new)+'</urlset>');open(_sm,'w').write(_s)
print('search pages',len(_new))
