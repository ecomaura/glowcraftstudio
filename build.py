from PIL import Image
import os
NAME="Glowcraft Studio"
PHONE="9179679502"
def ext(f): return f if '.' in f else (f+'.png' if f=='logo' else f+'.jpg')
def dim(f):
    return Image.open('assets/img/'+ext(f)).size
def img(f,alt,cls="",lazy=True):
    w,h=dim(f);f=ext(f);return f'<img src="assets/img/{f}" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}{f" class={cls}" if cls else ""}>'
NAV=[("index.html","Home"),("services.html","Flooring"),("materials.html","Materials"),("resin-art.html","Resin art"),("gallery.html","Gallery"),("contact.html","Contact")]
def page(fn,title,desc,body,head=None):
    nav="".join(f'<li><a href="{h}"{" class=on aria-current=page" if h==fn else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {NAME}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title} | {NAME}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/floor-3d-beach-kitchen.jpg">
<link rel="icon" href="assets/favicon.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Hanken+Grotesk:wght@400;500;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css"></head><body>
<header><div class="w nav"><a class="logo" href="index.html" aria-label="{NAME} home"><img src="assets/img/logo.png" alt="{NAME} - epoxy flooring and resin art" width="714" height="670"></a>
<button class="burger" aria-label="Menu" aria-expanded="false">Menu</button><ul>{nav}<li><a class="btn wa sm" data-wa><i class="wai"></i>WhatsApp</a></li></ul></div></header>
{body}
<footer><div class="w"><div class="cols"><div><img src="assets/img/logo.png" alt="{NAME}" width="714" height="670"><p>Epoxy flooring, resin art and epoxy materials. Art in every floor.</p></div>
<div><h4>Explore</h4>{"".join(f'<a href="{h}">{t}</a>' for h,t in NAV)}</div>
<div><h4>What we do</h4><a href="services.html">3D and digital floors</a><a href="services.html">Marble and metallic floors</a><a href="services.html">Industrial and parking floors</a><a href="services.html">Tile repair and renovation</a><a href="materials.html">Epoxy material supply</a></div>
<div><h4>Talk to us</h4><a href="tel:+91{PHONE}">{PHONE}</a><a data-wa>Message on WhatsApp</a><span>Pan India supply</span></div></div>
<div class="cp">&copy; 2026 {NAME}. All rights reserved.</div></div></footer>
<a class="fab" data-wa aria-label="Chat on WhatsApp"><i class="wai"></i></a>
<div class="mbar"><a href="tel:+91{PHONE}"><i class="phi"></i>Call</a><a data-wa><i class="wai"></i>WhatsApp</a></div>
<script src="script.js"></script></body></html>'''
def wa(msg,label,cls="btn wa"): return f'<a class="{cls}" data-wa="{msg}"><i class="wai"></i>{label}</a>'
def band(h,p):
    return f'<section class="band"><div class="w"><h2>{h}</h2><p>{p}</p><div class="cta">{wa("Hi Glowcraft Studio, please share a quote for my project.","Get a quote on WhatsApp")}<a class="btn ghost" href="tel:+91{PHONE}"><i class="phi"></i>{PHONE}</a></div></div></section>'

# ---------------- services data
SV=[("3D epoxy flooring","Seamless scenes under a glass-clear surface: oceans, koi ponds, beaches and abstract art. Waterproof and easy to wipe clean.","Homes, bathrooms, kitchens, offices","crop-3d-ocean"),
("Metallic epoxy flooring","Flowing metallic pigments that look like molten metal or marble. Choose your own colour mix.","Living rooms, lobbies, showrooms","crop-metallic"),
("Italian epoxy flooring","The look of veined Italian marble, poured as one seamless floor, at a lower cost than stone.","Homes and offices","crop-italian"),
("Marble effect flooring","Classic white and grey marble patterns with a mirror shine and no grout lines.","Living areas, staircases, hotels","crop-marble"),
("Digital epoxy flooring","Any design printed into the floor: florals, stone, wood, nature or your own artwork.","Bedrooms, bathrooms, reception areas","crop-digital"),
("Inlay work","Elegant medallions and borders set into the floor for custom art work.","Entrances, lobbies, halls","crop-inlay"),
("Industrial epoxy flooring","Heavy-duty, chemical-resistant and dust-free. Suits forklifts and machinery, in grey, green, blue, red or yellow.","Factories, warehouses, workshops","crop-industrial"),
("Parking epoxy flooring","Anti-skid, abrasion-resistant floors with lane and bay markings for indoor and outdoor parking.","Basements, open parking, car showrooms","crop-parking"),
("Flake and granule flooring","Decorative flake or granule finishes with extra grip. Available in grey, black, white, beige, blue, red, green, brown, yellow and custom mixes.","Garages, homes, offices, showrooms","crop-flake"),
("Waterproofing epoxy","Leak protection and a long-lasting seamless coat.","Terraces, roofs, balconies","crop-waterproof")]

# ---------------- INDEX
tiles=[("3D ocean floors","Bring the beach indoors.","crop-3d-ocean","big"),("Marble and metallic","Veined, molten, mirror-bright.","crop-metallic","big"),
("Industrial","Built for forklifts and 24-hour shifts.","crop-industrial",""),("Digital designs","Florals, stone, wood or your artwork.","crop-digital",""),("Flake and parking","Anti-skid and long lasting.","crop-flake","")]
tl="".join(f'<a class="tile {c}" href="services.html"><img src="assets/img/{i}.jpg" alt="{t}" loading=lazy><div><h3>{t}</h3><p>{p}</p></div></a>' for t,p,i,c in tiles)
idx=f'''<section class="hero"><img src="assets/img/hero-3d-beach.jpg" alt="3D epoxy beach floor in a modern kitchen" width="700" height="618"><div class="w"><h1>Turn spaces into experiences</h1>
<p>3D, marble, metallic and industrial epoxy flooring, resin art, and the epoxy materials to make your own. Supplied and installed by {NAME}.</p>
<div class="cta">{wa("Hi Glowcraft Studio, I would like a free consultation and quote.","Chat on WhatsApp")}<a class="btn ghost" href="gallery.html">See our work</a></div></div></section>
<section><div class="w"><h2>Floors you notice</h2><p class="sub">Each floor is poured on site as one seamless, waterproof surface. Pick a finish below or ask for something that does not exist yet.</p><div class="tiles">{tl}</div><p style="margin-top:28px"><a class="btn" href="services.html">See all 10 flooring types</a></p></div></section>
<section class="dark"><div class="w split"><div><h2>Cracked tiles? Repair, do not replace.</h2><p class="sub">We renovate old, broken or stained bathroom, kitchen and balcony tiles with an epoxy finish. It is waterproof, easy to clean and costs less than tearing everything out.</p>
<ul class="tick"><li>Tile repair and crack fixing</li><li>New look with a premium finish</li><li>Dust-free, on-time work</li></ul>{wa("Hi Glowcraft Studio, I want to renovate my old tiles with epoxy. Please contact me.","Ask about tile renovation")}</div>
<div>{img("flyer-tile-repair-wide","Before and after of a cracked bathroom floor renovated with 3D epoxy")}</div></div></section>
<section><div class="w split flip"><div>{img("flyer-supplier","Glowcraft Studio epoxy resin and hardener supply",lazy=True)}</div><div><h2>Epoxy materials for artists and contractors</h2><p class="sub">Crystal-clear resin and hardener, pigments, metallic powders, flooring materials and tools. We deliver across India.</p>
<ul class="tick"><li>Epoxy resin and hardener</li><li>Pigments, colours and metallic powders</li><li>Flooring and resin art materials</li><li>Tools and accessories</li></ul><a class="btn" href="materials.html">Browse materials</a></div></div></section>
<section class="sand"><div class="w split"><div><h2>Resin art for your home</h2><p class="sub">River tables, ocean coffee tables and custom photo clocks, made to your size and colours.</p><div class="cta"><a class="btn" href="resin-art.html">See resin art</a>{wa("Hi Glowcraft Studio, I want a custom resin table or clock. Size: ___ Colours: ___","Order custom","btn wa")}</div></div>
<div>{img("resin-dining-table","Round burl wood dining table with a blue resin river")}</div></div></section>
<section class="dark"><div class="w"><h2>How a project runs</h2><p class="sub">Simple and clear from the first call to handover.</p><ol class="steps"><li><h3>Free consultation</h3><p>Tell us about the space, style and budget.</p></li><li><h3>Design and quote</h3><p>We suggest finishes and colours with a clear quotation.</p></li><li><h3>Surface preparation</h3><p>Grinding and repairs for a flawless base.</p></li><li><h3>Epoxy application</h3><p>Layering, pigments and a high-gloss finish.</p></li></ol></div></section>
<section><div class="w"><h2>Questions we hear often</h2><div class="faq" style="margin-top:26px"><details><summary>Can epoxy go over my existing tiles?</summary><p>Usually yes, after we inspect the surface and repair cracks. That is why many bathroom floors can be renovated without breaking tiles.</p></details><details><summary>Is epoxy flooring waterproof?</summary><p>Yes. It is a seamless coat with no grout lines, so it suits bathrooms, kitchens, terraces and balconies.</p></details><details><summary>Can I get my own design on the floor?</summary><p>Yes. Digital epoxy flooring can carry florals, stone, wood, a photo or any artwork you share.</p></details><details><summary>Do you only install, or also sell materials?</summary><p>Both. You can hire us for flooring, or buy resin, hardener, pigments and tools to do your own work.</p></details><details><summary>Do you deliver outside the city?</summary><p>Materials ship across India. Message us your project location for flooring services.</p></details></div></div></section>
{band("Ready to start?","Send a photo of your space or a design you like and we will reply with options and a quote.")}'''
open('index.html','w').write(page('index.html','Epoxy flooring, resin art and materials','Glowcraft Studio: 3D, marble, metallic and industrial epoxy flooring, resin art and epoxy materials supplied across India.',idx))

# ---------------- SERVICES
rows="".join(f'<div class="row">{img(i,t)}<div><h3>{t}</h3><p>{d}</p><p class="best">Best for: {b}</p></div>{wa(f"Hi Glowcraft Studio, I am interested in {t}. Please share details and price.","Enquire","btn wa sm")}</div>' for t,d,b,i in SV)
sv=f'''<div class="pagehead"><div class="w"><h1>Epoxy flooring</h1><p>Ten finishes for homes, offices, showrooms, factories and car parks. All seamless, waterproof and easy to clean.</p></div></div>
<section><div class="w"><div class="rows">{rows}</div></div></section>
<section class="dark"><div class="w split"><div><h2>Tile repair and renovation</h2><p class="sub">Cracked or stained tiles in bathrooms, kitchens, balconies, homes and offices can be renovated instead of replaced. Cleaner, waterproof, and often cheaper.</p>{wa("Hi Glowcraft Studio, I want to renovate my old tiles. Please contact me.","Ask about tile repair")}</div><div>{img("flyer-tile-repair","Tile repair and renovation offer from Glowcraft Studio")}</div></div></section>
<section class="sand"><div class="w"><h2>All ten at a glance</h2><p class="sub">Our flooring range on one sheet.</p>{img("flyer-ten-floor-types","Ten Glowcraft Studio epoxy flooring types")}</div></section>
{band("Not sure which floor suits you?","Tell us where it goes and how it will be used. We will recommend a finish and quote it.")}'''
open('services.html','w').write(page('services.html','Epoxy flooring types','3D, metallic, Italian, marble, digital, inlay, industrial, parking, flake and waterproofing epoxy flooring by Glowcraft Studio.',sv))

# ---------------- MATERIALS
mt=f'''<div class="pagehead"><div class="w"><h1>Epoxy materials</h1><p>Premium resin and hardener plus everything to finish a floor or a piece of resin art. For artists, flooring contractors, fabricators and DIY makers. Pan India supply.</p></div></div>
<section><div class="w split"><div><h2>What we supply</h2><ul class="tick"><li>Epoxy resin, crystal clear, for flooring, art and industrial use (5 kg packs)</li><li>Hardener for a strong, long-lasting bond</li><li>Pigments and colours</li><li>Metallic powders</li><li>Flooring materials and flooring kits</li><li>Resin art materials, additives, tools and accessories</li></ul>
{wa("Hi Glowcraft Studio, please share the price list for epoxy resin, hardener and pigments.","Ask for the price list")}</div><div>{img("flyer-supplier","Glowcraft Studio epoxy resin, hardener, pigments and metallic powders")}</div></div></section>
<section class="sand"><div class="w split flip"><div>{img("shade-card","Glowcraft Studio shade card with 26 colours")}</div><div><h2>26 colour shades</h2><p class="sub">Browse the shade card and tell us the numbers you want. We can help you match a colour for your floor or your resin art.</p>{wa("Hi Glowcraft Studio, I want to order shades from your shade card. Shade numbers: ___","Order shades")}</div></div></section>
<section class="dark"><div class="w split"><div><h2>Hire us for the floor too</h2><p class="sub">Prefer to leave the work to professionals? We also install epoxy flooring.</p><a class="btn" href="services.html">See flooring services</a></div><div>{img("brand-collage","Glowcraft Studio epoxy flooring and material range")}</div></div></section>
{band("Need materials delivered?","Share your city and quantity. We will confirm price and delivery.")}'''
open('materials.html','w').write(page('materials.html','Epoxy materials supplier','Epoxy resin, hardener, pigments, metallic powders, flooring materials and tools from Glowcraft Studio. Pan India supply.',mt))

# ---------------- RESIN ART
ra=f'''<div class="pagehead"><div class="w"><h1>Resin art</h1><p>Live-edge river tables, ocean coffee tables and photo clocks. Made to your size, colours and story.</p></div></div>
<section><div class="w split"><div><h2>River and ocean tables</h2><p class="sub">Wood meets glass-clear resin. Pick the wood, the shade of water and add pebbles, sand or shells. Dining, coffee and side tables are all possible.</p><div class="chips"><span>Live-edge wood</span><span>Custom colours</span><span>Pebble and sand details</span><span>Glass finish</span></div>{wa("Hi Glowcraft Studio, I want a custom resin table. Type: ___ Size: ___ Wood: ___ Resin colour: ___","Order a custom table")}</div><div>{img("resin-coffee-table","Round coffee table with a turquoise resin river and pebbles")}</div></div></section>
<section class="sand"><div class="w"><div class="gal" style="columns:3 260px">
<figure>{img("resin-dining-table","Round dining table with a blue resin river")}</figure><figure>{img("resin-beach-table","Beach scene resin table with rocks and moss")}</figure><figure>{img("resin-ocean-table","Dark blue ocean wave resin table with white metal legs")}</figure><figure>{img("resin-side-table","Side table with blue resin river and white pebbles")}</figure></div></div></section>
<section class="dark"><div class="w split flip"><div>{img("clock-white-black","Photo memory resin clock with a baby's monthly photos")}</div><div><h2>Photo memory clocks</h2><p class="sub">A clock built around twelve photos, a name and a date. Popular as a first-year baby keepsake or an anniversary gift.</p><div class="chips"><span>12 photos</span><span>Name and date in gold</span><span>Choose your colours</span></div>{wa("Hi Glowcraft Studio, I want a photo memory resin clock. Name: ___ Date: ___ Colours: ___","Order a clock")}</div></div></section>
{band("Have an idea?","Send a reference photo and we will tell you what it takes to make it.")}'''
open('resin-art.html','w').write(page('resin-art.html','Resin art tables and clocks','Custom resin river tables, ocean coffee tables and photo memory clocks by Glowcraft Studio.',ra))

# ---------------- GALLERY
G=[("floor-3d-beach-kitchen","floors","3D epoxy beach floor in a modern kitchen"),("brand-collage","floors","Glowcraft Studio epoxy flooring collage"),("bedroom-interior","floors","Bedroom with high-gloss brown epoxy floor"),("living-room-black-floor","floors","Living room with mirror-black epoxy floor"),
("resin-dining-table","resin","Round dining table with a blue resin river"),("resin-beach-table","resin","Beach scene resin table"),("resin-ocean-table","resin","Ocean wave resin table with white legs"),("resin-coffee-table","resin","Round coffee table with turquoise resin river and pebbles"),("resin-side-table","resin","Side table with blue resin river"),("clock-white-black","resin","Photo memory resin clock, white and black"),("clock-navy","resin","Photo memory resin clock, navy blue"),
("flyer-ten-floor-types","offers","Ten epoxy flooring types"),("flyer-industrial","offers","Industrial epoxy flooring"),("flyer-parking","offers","Parking epoxy flooring"),("flyer-flake","offers","Flake epoxy flooring"),("flyer-digital","offers","Digital epoxy flooring"),("flyer-tile-repair","offers","Tile repair and renovation"),("flyer-tile-repair-wide","offers","Cracked bathroom tiles renovated with 3D epoxy"),
("flyer-supplier","materials","Epoxy resin and hardener supply"),("shade-card","materials","Shade card with 26 colours")]
cats=[("all","All"),("floors","Floors and interiors"),("resin","Resin art"),("offers","Flooring types and offers"),("materials","Materials")]
fl="".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k=="all").lower()}">{t}</button>' for k,t in cats)
figs="".join(f'<figure data-c="{c}">{img(f,a)}<figcaption>{a}</figcaption></figure>' for f,c,a in G)
gl=f'''<div class="pagehead"><div class="w"><h1>Gallery</h1><p>Floors, resin art, materials and offers. Tap an image to view it full size.</p></div></div>
<section><div class="w"><div class="filters" role="group" aria-label="Filter gallery">{fl}</div><div class="gal">{figs}</div></div></section>
{band("Love a design?","Send us a reference photo and we will recreate it for your space.")}'''
open('gallery.html','w').write(page('gallery.html','Gallery','Photos of Glowcraft Studio epoxy floors, resin art tables and clocks, material supply and flooring offers.',gl))

# ---------------- CONTACT
ct=f'''<div class="pagehead"><div class="w"><h1>Get in touch</h1><p>Free consultation and quotation. Fill the form and it opens WhatsApp with your details ready to send.</p></div></div>
<section><div class="w split" style="align-items:start"><div><h2>Request a quote</h2><form data-wa-form="New enquiry - Glowcraft Studio" style="margin-top:20px"><label>Name<input name="Name" required autocomplete="name"></label><label>Phone number<input name="Phone" type="tel" required autocomplete="tel"></label><label>Project location or city<input name="Location"></label>
<label>I am interested in<select name="Service"><option>3D epoxy flooring</option><option>Metallic or marble flooring</option><option>Digital epoxy flooring</option><option>Industrial or parking flooring</option><option>Flake or granule flooring</option><option>Tile repair and renovation</option><option>Waterproofing</option><option>Epoxy materials</option><option>Resin table or clock</option></select></label>
<label>About your space<textarea name="Details" rows="4"></textarea></label><button class="btn wa" type="submit"><i class="wai"></i>Send on WhatsApp</button></form></div>
<div><h2>Contact details</h2><ul class="contact-list"><li><i class="phi"></i><a href="tel:+91{PHONE}">{PHONE}</a></li><li><i class="wai"></i><span>WhatsApp on the same number</span></li></ul><p class="sub">Founder: Reena Shiv. Materials supplied across India.</p>{img("logo","Glowcraft Studio logo",lazy=True)}</div></div></section>'''
open('contact.html','w').write(page('contact.html','Contact','Contact Glowcraft Studio for epoxy flooring quotes, resin art orders and epoxy materials.',ct))
