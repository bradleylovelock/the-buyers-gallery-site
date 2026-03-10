from pathlib import Path
import json, shutil, textwrap
root = Path('/mnt/data/tbgsite')
assets = root/'assets'
# replace logo with uploaded file
logo_src = Path('/mnt/data/Linkedin Company Logo.png')
shutil.copy(logo_src, assets/'buyers-gallery-logo.png')

site_name = 'The Buyers Gallery'
strap = 'Your Favourite Car Buyer'
phone = '01527 368175'
email = 'sellmycar@thebuyersgallery.co.uk'
whatsapp_display = '07429 528656'
whatsapp_link = '447429528656'
domain = 'thebuyersgallery.co.uk'
address_html = '256 Birmingham Road<br>Bromsgrove<br>Worcestershire<br>B61 0EZ'

nav_items = [
    ('index.html','Sell My Car'),
    ('about.html','About Us'),
    ('how-it-works.html','How It Works'),
    ('branch-finder.html','Branch Finder'),
    ('faqs.html','FAQs'),
    ('team.html','Meet The Team'),
    ('blog.html','Blog'),
    ('contact.html','Contact Us'),
]


def header(active=''):
    nav = ''.join(f'<a href="{href}" class="{"active" if href==active else ""}">{label}</a>' for href,label in nav_items)
    return f'''<div class="site-top"><div class="wrap"><div>Nationwide car buying • Collection can be arranged subject to availability • Fast payment</div><div class="top-links"><a class="top-pill" href="tel:{phone.replace(' ','')}">{phone}</a><a class="top-pill" href="mailto:{email}">{email}</a></div></div></div>
<header class="header">
  <div class="wrap header-wrap">
    <a class="brand" href="index.html">
      <img src="assets/buyers-gallery-logo.png" alt="{site_name} logo" />
      <div class="brand-text"><strong>{site_name}</strong><span>{strap}</span></div>
    </a>
    <button class="nav-toggle" type="button" aria-label="Open menu">Menu</button>
    <nav class="nav">{nav}<a href="index.html#valuation" class="btn btn-primary nav-cta">Get instant valuation</a></nav>
  </div>
</header>
<a class="whatsapp-float" href="https://wa.me/{whatsapp_link}?text=Hi%20The%20Buyers%20Gallery%2C%20I%27d%20like%20a%20valuation%20for%20my%20car." target="_blank" rel="noopener" aria-label="WhatsApp us"><span>WhatsApp us</span></a>'''


def footer():
    return f'''<footer class="footer">
  <div class="wrap footer-grid">
    <div>
      <div class="brand footer-brand"><img src="assets/buyers-gallery-logo.png" alt="{site_name} logo" /><div class="brand-text"><strong>{site_name}</strong><span>{strap}</span></div></div>
      <p class="footer-copy">Part of The Drivers Gallery Ltd. Car buying backed by retail vehicle sales expertise and Trade Logistica vehicle movement support from Bromsgrove.</p>
      <small>{address_html.replace('<br>',' • ')}</small>
    </div>
    <div>
      <h3>Quick Links</h3>
      <p><a href="index.html">Sell My Car</a></p>
      <p><a href="about.html">About Us</a></p>
      <p><a href="how-it-works.html">How It Works</a></p>
      <p><a href="team.html">Meet The Team</a></p>
      <p><a href="blog.html">Blog</a></p>
    </div>
    <div>
      <h3>Contact</h3>
      <p><a href="tel:{phone.replace(' ','')}">{phone}</a></p>
      <p><a href="mailto:{email}">{email}</a></p>
      <p><a href="https://wa.me/{whatsapp_link}" target="_blank" rel="noopener">WhatsApp {whatsapp_display}</a></p>
      <p><a href="branch-finder.html">Visit our Bromsgrove branch</a></p>
      <p><a href="https://www.driversgallery.co.uk" target="_blank" rel="noopener">The Drivers Gallery retail sales</a></p>
    </div>
  </div>
</footer>'''


def page(title, desc, body, active=''):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{site_name}" />
  <meta name="theme-color" content="#0d2340" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Cormorant+Garamond:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/styles.css" />
</head>
<body>
{header(active)}
{body}
{footer()}
<script src="assets/main.js"></script>
</body>
</html>'''

index_body = f'''
<section class="hero premium-hero">
  <div class="hero-backdrop"></div>
  <div class="wrap hero-grid">
    <div class="reveal hero-copy">
      <div class="eyebrow">Nationwide car buyer • Part of The Drivers Gallery Ltd</div>
      <div class="hero-logo-panel card">
        <img src="assets/buyers-gallery-logo.png" alt="The Buyers Gallery" class="hero-logo-large" />
      </div>
      <h1>Sell your car with a trusted retail buyer.</h1>
      <p>The Buyers Gallery is the dedicated car buying brand of The Drivers Gallery Ltd. Because we are an established retail vehicle sales business and also run Trade Logistica for vehicle movements, we understand the real market, buy with confidence and can often pay stronger prices than car buying services that only trade or auction stock.</p>
      <div class="hero-actions"><a class="btn btn-primary" href="#valuation">Get instant valuation</a><a class="btn btn-secondary" href="about.html">Why we can pay more</a></div>
      <div class="trust-row trust-row-large">
        <div class="trust-pill tilt"><strong data-count="5" data-suffix="+">0</strong><span>Years in business</span></div>
        <div class="trust-pill tilt"><strong data-count="3500" data-suffix="+">0</strong><span>Vehicles purchased</span></div>
        <div class="trust-pill tilt"><a href="https://share.google/N77Djj5iNjOZBdCxg" target="_blank" rel="noopener"><strong>★ 4.9</strong><span>Customer reviews</span></a></div>
      </div>
      <div class="kicker-list"><div class="kicker">Buy anywhere in the UK</div><div class="kicker">Collection can be arranged subject to availability</div><div class="kicker">Fast payment once agreed</div></div>
    </div>
    <div class="card valuation-highlight reveal glow-card" id="valuation">
      <div class="eyebrow">Instant valuation tool</div>
      <h2>Quick, premium and easy to complete.</h2>
      <p>We have split it into three short steps so it feels straightforward. Once your contact details are entered, the website attempts to save a partial lead so we do not lose your enquiry if you stop halfway through.</p>
      <div class="form-highlights">
        <div>✓ We buy nationwide</div>
        <div>✓ Collection can be arranged subject to availability</div>
        <div>✓ Photos can help us value desirable spec and condition</div>
      </div>
      <form id="valuationForm" name="buyers-gallery-valuation" method="POST" data-netlify="true" netlify-honeypot="bot-field" enctype="multipart/form-data" action="/thank-you.html">
        <input type="hidden" name="form-name" value="buyers-gallery-valuation" />
        <input type="hidden" name="bot-field" />
        <div class="form-steps">
          <div class="step-badge active" data-badge="1">Step 1 • Vehicle</div>
          <div class="step-badge" data-badge="2">Step 2 • Contact</div>
          <div class="step-badge" data-badge="3">Step 3 • Extra details</div>
        </div>
        <p class="note">Step <span class="step-current">1</span> of 3</p>
        <div data-step="1">
          <div class="field-grid">
            <div class="field"><label for="registration">Registration *</label><input id="registration" name="registration" required /></div>
            <div class="field"><label for="mileage">Mileage *</label><input id="mileage" name="mileage" required /></div>
            <div class="field"><label for="make">Make *</label><input id="make" name="make" required /></div>
            <div class="field"><label for="model">Model *</label><input id="model" name="model" required /></div>
          </div>
          <div class="form-actions"><span class="note">Just a few core vehicle details to get started.</span><button class="btn btn-primary" type="button" data-next>Next step</button></div>
        </div>
        <div data-step="2" class="hide">
          <div class="field-grid">
            <div class="field"><label for="name">Name *</label><input id="name" name="name" required /></div>
            <div class="field"><label for="mobile">Mobile number *</label><input id="mobile" name="mobile" type="tel" required /></div>
            <div class="field"><label for="email">Email address *</label><input id="email" name="email" type="email" required /></div>
            <div class="field"><label for="postcode">Post code *</label><input id="postcode" name="postcode" required /></div>
          </div>
          <div class="form-actions"><button class="btn btn-secondary dark" type="button" data-back>Back</button><button class="btn btn-primary" type="button" data-next>Next step</button></div>
        </div>
        <div data-step="3" class="hide">
          <div class="field-grid">
            <div class="field"><label for="keys">Number of keys</label><select id="keys" name="keys"><option value="">Select</option><option>1</option><option>2</option><option>3+</option></select></div>
            <div class="field"><label for="service_history">Service history</label><select id="service_history" name="service_history"><option value="">Select</option><option>Full</option><option>Part</option><option>None</option></select></div>
            <div class="field"><label for="finance">Outstanding finance?</label><select id="finance" name="finance"><option value="">Select</option><option>No</option><option>Yes</option></select></div>
            <div class="field"><label for="collection_required">Do you want collection arranged?</label><select id="collection_required" name="collection_required"><option value="">Select</option><option>Yes - subject to availability</option><option>No - I can bring it in</option><option>Not sure yet</option></select><div class="note">Nationwide collection can be arranged subject to availability.</div></div>
            <div class="field"><label for="overall_condition">Overall condition</label><select id="overall_condition" name="overall_condition"><option value="">Select</option><option>Excellent</option><option>Good</option><option>Average</option><option>Poor</option></select></div>
            <div class="field full"><label for="photos">Photos of the car</label><input id="photos" name="photos" type="file" multiple /><div class="note">Photos can help us see colour, specification and presentation, which can help us work to the strongest price possible.</div></div>
            <div class="field full"><label for="damage_photos">Photos of damage or issues</label><input id="damage_photos" name="damage_photos" type="file" multiple /><div class="note">Optional only — you can still get a quote without adding these.</div></div>
            <div class="field full"><label for="notes">Damage, warning lights or anything else we should know?</label><textarea id="notes" name="notes" placeholder="Tell us anything useful, or leave blank if preferred."></textarea></div>
          </div>
          <div class="form-actions form-final-actions"><button class="btn btn-secondary dark" type="button" data-back>Back</button><div class="final-buttons"><a class="btn btn-whatsapp" href="https://wa.me/{whatsapp_link}?text=Hi%20The%20Buyers%20Gallery%2C%20I%27d%20like%20a%20valuation%20for%20my%20car." target="_blank" rel="noopener">WhatsApp us</a><button class="btn btn-primary" type="submit">Get my valuation</button></div></div>
        </div>
      </form>
      <form name="buyers-gallery-partial-lead" data-netlify="true" hidden>
        <input type="hidden" name="form-name" value="buyers-gallery-partial-lead" />
        <input name="enquiry_type" />
        <input name="registration" />
        <input name="mileage" />
        <input name="make" />
        <input name="model" />
        <input name="name" />
        <input name="mobile" />
        <input name="email" />
        <input name="postcode" />
      </form>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid-3">
      <div class="card feature-card reveal tilt">
        <div class="icon">£</div>
        <h3>Why we can often pay more</h3>
        <p>Unlike many car buying services that only sell to the trade or send cars to auction, we can retail suitable vehicles ourselves. That means we look at the genuine retail market and work backwards to offer the best price we can.</p>
      </div>
      <div class="card feature-card reveal tilt">
        <div class="icon">◉</div>
        <h3>Real market knowledge</h3>
        <p>We are involved in retail sales, buying and vehicle movements, so we understand values from every angle. That gives sellers a more informed appraisal and a more confident buyer at the other end.</p>
      </div>
      <div class="card feature-card reveal tilt dull-card-group">
        <div class="icon">↗</div>
        <h3>Retail expertise, logistics capability, nationwide reach</h3>
        <p>Our wider business includes <a href="https://www.driversgallery.co.uk" target="_blank" rel="noopener">retail vehicle sales</a> and Trade Logistica, our transport division supporting nationwide vehicle movements. That background helps us move quickly, buy with confidence and make collection straightforward wherever you are in the UK.</p>
      </div>
    </div>
  </div>
</section>

<section class="section about-strip">
  <div class="wrap grid-2">
    <div class="reveal">
      <div class="eyebrow" style="color:var(--gold-soft)">Trusted foundations</div>
      <h2 class="section-title">Built on an established motor trade business</h2>
      <p class="lead">The Buyers Gallery sits under The Drivers Gallery Ltd, an active retail dealership based in Bromsgrove with a wider operation that also includes Trade Logistica vehicle movement support.</p>
    </div>
    <div class="stats-stack">
      <div class="card stat-card reveal tilt"><div class="stat-number" data-count="3500" data-suffix="+">0</div><div class="stat-label">Vehicles purchased</div></div>
      <div class="card stat-card reveal tilt"><div class="stat-number">UK</div><div class="stat-label">Buying nationwide</div></div>
      <div class="card stat-card reveal tilt"><div class="stat-number">24/7</div><div class="stat-label">WhatsApp access</div></div>
    </div>
  </div>
</section>

<section class="section cta-band">
  <div class="wrap grid-4">
    <div class="card feature-card reveal"><div class="icon">1</div><h3>Enter your details</h3><p>Use our 3-step valuation form and keep it quick.</p></div>
    <div class="card feature-card reveal"><div class="icon">2</div><h3>We assess the car</h3><p>We review the genuine market, not just a trade-only exit.</p></div>
    <div class="card feature-card reveal"><div class="icon">3</div><h3>Agree the deal</h3><p>Clear communication, honest appraisals and fast decisions.</p></div>
    <div class="card feature-card reveal"><div class="icon">4</div><h3>Collection or drop-off</h3><p>Nationwide collection can be arranged subject to availability.</p></div>
  </div>
</section>
'''

about_body = '''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">The Buyers Gallery</div><h1 class="section-title">About Us</h1><p class="lead" style="color:rgba(255,255,255,.82)">A premium car buying brand built on real retail experience.</p></div><div class="page-hero-card"><p class="mb-0">We are not just a buying website. We are part of The Drivers Gallery Ltd, a genuine retail vehicle sales business with nationwide logistics support.</p></div></div></section>
<section class="section"><div class="wrap grid-2"><div class="reveal"><div class="eyebrow">Why sellers trust us</div><h2 class="section-title">A buying service backed by a real motor trade operation</h2><p class="lead">The Buyers Gallery has been created as the dedicated car buying arm of The Drivers Gallery Ltd. That gives you a focused, premium selling journey while still benefiting from the knowledge, infrastructure and reputation of the wider business.</p><p>Because we are active in retail sales, we can often price more strongly than businesses that simply trade cars on or send them to auction. We know what suitable cars can achieve in the real retail market and work backwards to create our offer.</p></div><div class="card panel reveal"><h3 class="mt-0">What makes us different</h3><ul class="check-list"><li><span>✓</span><div><strong>Retail sales knowledge</strong><br />We know what desirable stock can achieve in the live market.</div></li><li><span>✓</span><div><strong>Nationwide buying</strong><br />We buy vehicles anywhere in the UK from our Bromsgrove base.</div></li><li><span>✓</span><div><strong>Trade Logistica support</strong><br />Vehicle movements are supported by our wider transport operation.</div></li><li><span>✓</span><div><strong>Premium communication</strong><br />A polished and straightforward service from first enquiry to handover.</div></li></ul></div></div></section>
<section class="section cta-band"><div class="wrap grid-3"><div class="card feature-card reveal tilt"><div class="icon">↗</div><h3>Retail vehicle sales</h3><p><a href="https://www.driversgallery.co.uk" target="_blank" rel="noopener">Visit The Drivers Gallery website</a> to see the wider retail business that sits behind The Buyers Gallery.</p></div><div class="card feature-card reveal tilt"><div class="icon">⇄</div><h3>Trade Logistica</h3><p>Our wider business also includes vehicle movement support, helping make collection and logistics straightforward nationwide.</p></div><div class="card feature-card reveal tilt"><div class="icon">★</div><h3>Trusted reputation</h3><p>We proudly benefit from the reviews and customer confidence built by The Drivers Gallery brand.</p></div></div></section>
'''

how_body = '''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Straightforward process</div><h1 class="section-title">How It Works</h1><p class="lead" style="color:rgba(255,255,255,.82)">A simple way to sell your car with confident valuations and professional communication.</p></div><div class="page-hero-card"><p class="mb-0">We have taken the process used on our existing sell-your-car page and refined it into a cleaner, more premium journey.</p></div></div></section>
<section class="section"><div class="wrap"><div class="grid-4"><div class="card feature-card reveal tilt"><div class="icon">1</div><h3>Start your valuation</h3><p>Enter your registration, mileage, make and model to begin.</p></div><div class="card feature-card reveal tilt"><div class="icon">2</div><h3>Add your contact details</h3><p>Once these are entered, the site attempts to save a partial enquiry so we do not lose your lead.</p></div><div class="card feature-card reveal tilt"><div class="icon">3</div><h3>Tell us more</h3><p>Service history, keys, condition and photos all help us work to the strongest price possible.</p></div><div class="card feature-card reveal tilt"><div class="icon">4</div><h3>Agree collection or drop-off</h3><p>Nationwide collection can be arranged subject to availability, or you can bring the car to our Bromsgrove branch.</p></div></div></div></section>
<section class="section about-strip"><div class="wrap grid-2"><div class="reveal"><div class="eyebrow" style="color:var(--gold-soft)">What helps us price accurately</div><h2 class="section-title">Useful information to include</h2><p class="lead">Photos can help us see desirable specification, colour and overall presentation. Damage photos are optional only, so you can still get a quote without uploading them.</p></div><div class="card panel reveal" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.1)"><ul class="check-list" style="color:rgba(255,255,255,.86)"><li><span>✓</span><div>Service history and number of keys</div></li><li><span>✓</span><div>Warning lights, faults or bodywork issues</div></li><li><span>✓</span><div>Whether you would like collection arranged, subject to availability</div></li><li><span>✓</span><div>Good photos of the exterior, interior and any standout features</div></li></ul></div></div></section>
'''

branch_body = f'''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Visit us</div><h1 class="section-title">Branch Finder</h1><p class="lead" style="color:rgba(255,255,255,.82)">Our buying operation is based in Bromsgrove, and we buy anywhere in the UK.</p></div><div class="page-hero-card"><p class="mb-0">Collection can be arranged nationwide subject to availability, or you can visit our branch by appointment.</p></div></div></section>
<section class="section"><div class="wrap grid-2"><div class="card branch-card reveal"><div class="eyebrow">Bromsgrove base</div><h2 class="section-title" style="font-size:48px">{site_name}</h2><p><strong>Address</strong><br>{address_html}</p><p><strong>Phone</strong><br><a href="tel:{phone.replace(' ','')}">{phone}</a></p><p><strong>Email</strong><br><a href="mailto:{email}">{email}</a></p><div class="kicker-list"><div class="kicker">Nationwide buying</div><div class="kicker">Collection subject to availability</div><div class="kicker">WhatsApp support</div></div></div><div class="branch-map reveal"><iframe loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=256%20Birmingham%20Road%2C%20Bromsgrove%2C%20Worcestershire%2C%20B61%200EZ&output=embed"></iframe></div></div></section>
<section class="section cta-band"><div class="wrap grid-3"><div class="card feature-card reveal tilt"><div class="icon">⌖</div><h3>Bring the car to us</h3><p>If preferred, you can arrange to come to our Bromsgrove base.</p></div><div class="card feature-card reveal tilt"><div class="icon">⇄</div><h3>Nationwide collection</h3><p>Collection can be arranged anywhere in the UK subject to availability.</p></div><div class="card feature-card reveal tilt"><div class="icon">☏</div><h3>Speak first</h3><p>Call, email or WhatsApp before travelling so we can guide you through the best next step.</p></div></div></section>
'''

faq_body = '''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Helpful answers</div><h1 class="section-title">FAQs</h1><p class="lead" style="color:rgba(255,255,255,.82)">Common questions about selling your car to The Buyers Gallery.</p></div><div class="page-hero-card"><p class="mb-0">We want the process to feel clear from the very beginning, so these are the questions sellers usually ask first.</p></div></div></section>
<section class="section"><div class="wrap"><div class="faq-item card reveal"><h3>Do you buy cars anywhere in the UK?</h3><p>Yes. We buy nationwide from our Bromsgrove base, and collection can be arranged subject to availability.</p></div><div class="faq-item card reveal"><h3>Why might you pay more than other car buying sites?</h3><p>Because we are also involved in retail vehicle sales, we can often look at the true retail market rather than only a trade or auction exit. That can allow us to work to a stronger figure on suitable vehicles.</p></div><div class="faq-item card reveal"><h3>Do I have to upload photos?</h3><p>No. Photos are helpful because they can show specification, colour and condition, but you can still request a quote without uploading them.</p></div><div class="faq-item card reveal"><h3>Can you settle outstanding finance?</h3><p>Yes, outstanding finance can be discussed and settled as part of the buying process where appropriate.</p></div><div class="faq-item card reveal"><h3>What if I stop halfway through the form?</h3><p>The website saves your progress in your browser, and once your contact details are entered it attempts to capture a partial lead so your enquiry is less likely to be lost.</p></div><div class="faq-item card reveal"><h3>Where are you based?</h3><p>256 Birmingham Road, Bromsgrove, Worcestershire, B61 0EZ.</p></div></div></section>
'''

team_cards = [
    ('assets/team-adam-manku.jpg','Adam J Manku','Director','Adam leads the business with a hands-on approach to purchasing, stock strategy and customer confidence, bringing years of motor trade experience to every decision.'),
    ('assets/team-bradley-lovelock.jpg','Bradley S Lovelock','Director','Bradley oversees the wider operation and helps shape a premium, practical buying experience backed by genuine industry knowledge.'),
    ('assets/team-steve-harrison.jpg','Steve Harrison','Logistics Coordinator','Steve helps keep buying enquiries, collections and vehicle movement plans running smoothly so sellers enjoy a clear and organised handover process.'),
    ('assets/team-callum-hibbert.jpg','Callum “Cal” Hibbert','Car Buyer','Callum focuses on fair conversations, vehicle appraisals and strong customer relationships, helping sellers feel relaxed and informed throughout.'),
    ('assets/team-ashley-potter.jpg','Ashley Potter','Car Buyer','Ashley brings extensive motor trade experience and a calm, customer-first approach to securing straightforward, professional purchases.'),
    ('assets/team-tim-adams.jpg','Tim Adams','Car Buyer','With decades in the trade, Tim brings reassurance, experience and practical valuation insight to every car buying enquiry.'),
    ('assets/team-dave-marsan.jpg','Dave Marsan','Logistics Driver','Dave supports nationwide vehicle collections and deliveries, helping purchased vehicles move efficiently once deals are completed.'),
    ('assets/team-richard-felkin.jpg','Richard “Rich” Felkin','Logistics Driver','Richard is a key part of the movement side of the business, supporting professional transport and collection nationwide.'),
    ('','Michael Parker','Logistics Driver','Michael supports the logistics team with dependable vehicle movements, helping maintain a smooth buying and handover experience.'),
]
team_html = ''.join(
    f'''<div class="card team-card reveal tilt">{'<img class="team-photo" src="'+img+'" alt="'+name+'" />' if img else '<div class="team-avatar">MP</div>'}<h3>{name}</h3><p class="team-role">{role}</p><p>{bio}</p></div>''' for img,name,role,bio in team_cards
)
team_body = f'''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Meet the team</div><h1 class="section-title">People behind the buying service</h1><p class="lead" style="color:rgba(255,255,255,.82)">The Buyers Gallery team combines buying, retail and logistics experience across the wider business.</p></div><div class="page-hero-card"><p class="mb-0">Team roles have been tailored here to reflect the car buying service, while still tying back to the wider Drivers Gallery operation.</p></div></div></section>
<section class="section"><div class="wrap"><div class="grid-3">{team_html}</div></div></section>
'''

blog_posts = {
  "posts": [
    {
      "title": "How to get the best price when selling your car",
      "date": "2026-03-01",
      "image": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=1200&q=80",
      "excerpt": "A simple guide to preparing your car, showing its best points and giving a buyer the information needed for a strong valuation.",
      "content": "Photos, service history, key count and a clear description of condition all help a buyer work to the strongest figure possible. Because The Buyers Gallery is backed by retail sales knowledge, desirable specification and presentation can matter."
    },
    {
      "title": "Why retail buyers can sometimes beat trade-only valuations",
      "date": "2026-02-20",
      "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1200&q=80",
      "excerpt": "Not every car buying service works the same way. Here is why a business with retail outlets may be able to look at values differently.",
      "content": "A trade-only buyer may only be looking at an auction or wholesale exit. A retail business can often assess what a suitable vehicle could achieve at retail and work backwards, which can support a stronger offer on the right stock."
    }
  ]
}
(root/'assets'/'blog-posts.json').write_text(json.dumps(blog_posts, indent=2), encoding='utf-8')

blog_body = '''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Insights and guides</div><h1 class="section-title">The Buyers Gallery Blog</h1><p class="lead" style="color:rgba(255,255,255,.82)">Helpful articles for anyone thinking about selling a car, understanding valuations and preparing a vehicle for sale.</p></div><div class="page-hero-card"><p class="mb-0">You can manage blog posts with photos through Netlify once the site is connected to a Git repository and Netlify CMS is enabled at <strong>/admin</strong>.</p></div></div></section>
<section class="section"><div class="wrap"><div class="blog-grid" id="blogGrid"></div></div></section>
<section class="section cta-band"><div class="wrap grid-2"><div class="card feature-card reveal"><div class="icon">✎</div><h3>Where to post blogs</h3><p>After connecting the site to GitHub in Netlify and enabling Identity and Git Gateway, go to <strong>thebuyersgallery.co.uk/admin</strong> to add blog posts and upload images.</p></div><div class="card feature-card reveal"><div class="icon">☁</div><h3>How they update</h3><p>Each published post is saved into the site files and appears automatically on this blog page after Netlify republishes the site.</p></div></div></section>
'''

contact_body = f'''
<section class="page-hero"><div class="wrap grid-2"><div><div class="eyebrow" style="color:var(--gold-soft)">Get in touch</div><h1 class="section-title">Contact Us</h1><p class="lead" style="color:rgba(255,255,255,.82)">Call, email, WhatsApp or send a quick enquiry to {site_name}.</p></div><div class="page-hero-card"><p class="mb-0">Valuation enquiries from the website can be sent to {email} through Netlify form notifications.</p></div></div></section>
<section class="section"><div class="wrap grid-2"><div class="card contact-card reveal"><div class="eyebrow">Contact information</div><h2 class="section-title" style="font-size:48px">Speak to us</h2><p><strong>Phone:</strong> <a href="tel:{phone.replace(' ','')}">{phone}</a></p><p><strong>Email:</strong> <a href="mailto:{email}">{email}</a></p><p><strong>WhatsApp:</strong> <a href="https://wa.me/{whatsapp_link}" target="_blank" rel="noopener">{whatsapp_display}</a></p><p><strong>Address:</strong><br>{address_html}</p><p class="mb-0">We buy nationwide and collection can be arranged subject to availability.</p></div><div class="card panel reveal"><h3 class="mt-0">Quick enquiry</h3><form name="buyers-gallery-contact" method="POST" data-netlify="true" action="/thank-you.html"><input type="hidden" name="form-name" value="buyers-gallery-contact" /><div class="field-grid"><div class="field"><label>Name</label><input name="name" required /></div><div class="field"><label>Mobile</label><input name="mobile" required /></div><div class="field full"><label>Email</label><input name="email" type="email" required /></div><div class="field full"><label>Message</label><textarea name="message" required></textarea></div></div><div class="form-actions"><span class="note">Once deployed, set form notifications in Netlify so submissions email through to {email}.</span><button class="btn btn-primary" type="submit">Send enquiry</button></div></form></div></div></section>
'''

thank_body = '''
<section class="page-hero"><div class="wrap center"><div class="eyebrow" style="color:var(--gold-soft)">Thank you</div><h1 class="section-title">Your enquiry has been sent</h1><p class="lead" style="color:rgba(255,255,255,.82)">A member of The Buyers Gallery team will be in touch as soon as possible.</p><p><a class="btn btn-primary" href="index.html">Back to homepage</a></p></div></section>
'''

files = {
    'index.html': page(f'{site_name} | {strap}', 'The Buyers Gallery is the premium car buying arm of The Drivers Gallery Ltd. Get a fast valuation and nationwide buying from Bromsgrove.', index_body, 'index.html'),
    'about.html': page('About Us | The Buyers Gallery', 'Learn more about The Buyers Gallery and how it sits within The Drivers Gallery Ltd.', about_body, 'about.html'),
    'how-it-works.html': page('How It Works | The Buyers Gallery', 'A simple, premium process for selling your car with confidence.', how_body, 'how-it-works.html'),
    'branch-finder.html': page('Branch Finder | The Buyers Gallery', 'Find our Bromsgrove buying base and see how to reach us.', branch_body, 'branch-finder.html'),
    'faqs.html': page('FAQs | The Buyers Gallery', 'Common questions about selling your car to The Buyers Gallery.', faq_body, 'faqs.html'),
    'team.html': page('Meet The Team | The Buyers Gallery', 'Meet the people behind The Buyers Gallery car buying service.', team_body, 'team.html'),
    'blog.html': page('Blog | The Buyers Gallery', 'Helpful guides and articles from The Buyers Gallery.', blog_body, 'blog.html'),
    'contact.html': page('Contact Us | The Buyers Gallery', 'Call, email or WhatsApp The Buyers Gallery.', contact_body, 'contact.html'),
    'thank-you.html': page('Thank You | The Buyers Gallery', 'Thank you for contacting The Buyers Gallery.', thank_body, ''),
}
for name, content in files.items():
    (root/name).write_text(content, encoding='utf-8')

# admin for decap cms
admin = root/'admin'
admin.mkdir(exist_ok=True)
(admin/'index.html').write_text('''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Content Manager</title><script src="https://identity.netlify.com/v1/netlify-identity-widget.js"></script></head><body><script src="https://unpkg.com/decap-cms@^3.0.0/dist/decap-cms.js"></script></body></html>''', encoding='utf-8')
(admin/'config.yml').write_text(textwrap.dedent('''
backend:
  name: git-gateway
  branch: main
media_folder: "assets/uploads"
public_folder: "/assets/uploads"
collections:
  - name: "blogdata"
    label: "Blog Posts"
    files:
      - file: "assets/blog-posts.json"
        label: "Blog Posts"
        name: "blogposts"
        fields:
          - label: "Posts"
            name: "posts"
            widget: list
            summary: "{{fields.title}}"
            fields:
              - {label: "Title", name: "title", widget: string}
              - {label: "Date", name: "date", widget: datetime, format: "YYYY-MM-DD", time_format: false}
              - {label: "Image", name: "image", widget: image}
              - {label: "Excerpt", name: "excerpt", widget: text}
              - {label: "Content", name: "content", widget: markdown}
''').strip()+"\n", encoding='utf-8')

# netlify config
(root/'netlify.toml').write_text(textwrap.dedent('''
[[redirects]]
  from = "/admin"
  to = "/admin/"
  status = 301

[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "SAMEORIGIN"
    Referrer-Policy = "strict-origin-when-cross-origin"
''').strip()+"\n", encoding='utf-8')

# CSS
(root/'assets'/'styles.css').write_text(textwrap.dedent('''
:root{
  --navy-950:#07182d;
  --navy-900:#0d2340;
  --navy-850:#122d50;
  --navy-800:#16355f;
  --text:#0f1f36;
  --muted:#64748b;
  --gold:#c5a56a;
  --gold-soft:#f1e0bf;
  --gold-deep:#9f7a35;
  --cream:#faf7f1;
  --card:#ffffff;
  --shadow:0 18px 40px rgba(6,16,33,.12);
  --shadow-strong:0 28px 60px rgba(6,16,33,.22);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,Arial,sans-serif;color:var(--text);background:linear-gradient(180deg,#f6f8fb 0%,#fbfaf7 100%)}
a{color:var(--gold-deep);text-decoration:none;transition:.2s ease}
a:hover{opacity:.9}
img{max-width:100%;display:block}
.wrap{width:min(1180px,calc(100% - 32px));margin:0 auto}
.site-top{background:var(--navy-950);color:#dbe5f2;font-size:14px;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.08)}
.site-top .wrap,.header-wrap,.top-links,.grid-2,.grid-3,.grid-4,.hero-grid,.footer-grid,.trust-row,.kicker-list{display:flex}
.site-top .wrap,.header-wrap{align-items:center;justify-content:space-between;gap:16px}
.top-links{gap:10px;flex-wrap:wrap}
.top-pill{padding:10px 14px;border:1px solid rgba(255,255,255,.12);border-radius:999px;color:#fff;background:rgba(255,255,255,.04)}
.header{position:sticky;top:0;z-index:50;background:rgba(7,24,45,.9);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.header .wrap{padding:14px 0}
.brand{display:flex;gap:16px;align-items:center;color:#fff;min-width:0}
.brand img{width:180px;max-width:38vw;filter:drop-shadow(0 6px 16px rgba(0,0,0,.28))}
.brand-text strong{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:38px;line-height:1.02;font-weight:700;letter-spacing:.4px}
.brand-text span{display:block;color:#e7c98b;font-size:13px;letter-spacing:4px;text-transform:uppercase;margin-top:6px}
.nav{display:flex;gap:4px;align-items:center;flex-wrap:wrap}
.nav a{color:#ebeff6;padding:12px 14px;border-radius:14px;font-weight:600}
.nav a.active,.nav a:hover{background:rgba(255,255,255,.08)}
.nav-cta{margin-left:6px}
.nav-toggle{display:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:15px 22px;border-radius:18px;border:0;font-weight:800;font-size:15px;cursor:pointer;box-shadow:var(--shadow);transition:transform .2s ease,box-shadow .2s ease}
.btn:hover{transform:translateY(-2px);box-shadow:var(--shadow-strong)}
.btn-primary{background:linear-gradient(135deg,var(--gold-soft),var(--gold));color:var(--navy-950)}
.btn-secondary{background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.14)}
.btn-secondary.dark{background:#e9eef5;border:1px solid #d8e0eb;color:var(--navy-900);box-shadow:none}
.btn-whatsapp{background:#25D366;color:#fff}
.hero{position:relative;padding:72px 0 54px;background:linear-gradient(135deg,var(--navy-950),var(--navy-800));color:#fff;overflow:hidden}
.hero-backdrop{position:absolute;inset:0;background:radial-gradient(circle at 20% 20%,rgba(197,165,106,.2),transparent 30%),radial-gradient(circle at 85% 35%,rgba(255,255,255,.08),transparent 25%)}
.hero-grid{position:relative;display:grid;grid-template-columns:1.1fr .9fr;gap:32px;align-items:start}
.hero-copy h1,.section-title{font-family:"Cormorant Garamond",Georgia,serif;font-size:68px;line-height:.96;margin:16px 0;color:inherit}
.hero-copy p,.lead{font-size:18px;line-height:1.7;color:rgba(255,255,255,.85)}
.eyebrow{text-transform:uppercase;letter-spacing:3px;font-size:13px;font-weight:800;color:var(--gold-soft)}
.card{background:var(--card);border:1px solid rgba(197,165,106,.18);border-radius:28px;box-shadow:var(--shadow)}
.hero-logo-panel{display:inline-flex;padding:18px 22px;background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.1);margin:14px 0 6px}
.hero-logo-large{width:min(540px,100%);filter:brightness(1.12) contrast(1.05) drop-shadow(0 10px 18px rgba(0,0,0,.25))}
.hero-actions{display:flex;gap:14px;flex-wrap:wrap;margin:28px 0 22px}
.trust-row{gap:14px;flex-wrap:wrap}
.trust-pill{padding:16px 18px;border-radius:22px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.1);min-width:170px}
.trust-pill strong{display:block;font-size:32px;font-family:"Cormorant Garamond",Georgia,serif}
.trust-pill span{display:block;color:rgba(255,255,255,.8);font-weight:700}
.trust-pill a{display:block;color:#fff}
.kicker-list{gap:10px;flex-wrap:wrap;margin-top:22px}
.kicker{padding:10px 14px;border-radius:999px;background:rgba(197,165,106,.14);color:#fff;font-weight:700;font-size:14px;border:1px solid rgba(197,165,106,.2)}
.section{padding:72px 0}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.grid-3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.grid-4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.valuation-highlight{padding:28px;background:linear-gradient(180deg,#ffffff 0%,#faf6ef 100%);position:relative}
.glow-card:before{content:"";position:absolute;inset:0;border-radius:28px;padding:1px;background:linear-gradient(135deg,rgba(197,165,106,.65),rgba(13,35,64,.2));-webkit-mask:linear-gradient(#fff 0 0) content-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.valuation-highlight h2{font-family:"Cormorant Garamond",Georgia,serif;font-size:52px;line-height:1;margin:10px 0 12px;color:var(--navy-900)}
.valuation-highlight p{margin:0 0 16px;color:var(--muted)}
.form-highlights{display:grid;grid-template-columns:1fr;gap:8px;margin:0 0 18px;color:var(--navy-900);font-weight:700}
.form-steps{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.step-badge{flex:1;min-width:100px;padding:10px 14px;border-radius:999px;background:#edf1f7;color:var(--muted);font-weight:700;text-align:center;font-size:14px}
.step-badge.active{background:linear-gradient(135deg,var(--gold-soft),var(--gold));color:var(--navy-950)}
.field-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.field{display:flex;flex-direction:column;gap:7px}.field.full{grid-column:1/-1}
label{font-weight:700;font-size:14px;color:var(--navy-900)}
input,select,textarea{width:100%;padding:14px 16px;border-radius:16px;border:1px solid #d9e1eb;background:#fff;font:inherit;color:var(--text);outline:none;transition:.2s ease}
input:focus,select:focus,textarea:focus{border-color:var(--gold);box-shadow:0 0 0 4px rgba(197,165,106,.14)}
input[type=file]{padding:11px 14px;background:#faf7f0}textarea{min-height:120px;resize:vertical}
.form-actions{display:flex;justify-content:space-between;gap:12px;margin-top:18px;flex-wrap:wrap;align-items:center}.form-final-actions{align-items:center}.final-buttons{display:flex;gap:12px;flex-wrap:wrap}
.note{font-size:13px;color:var(--muted)}
.check-list{display:grid;gap:14px;margin:22px 0 0;padding:0;list-style:none}.check-list li{display:flex;gap:12px;align-items:flex-start}
.check-list span:first-child{width:28px;height:28px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;background:rgba(197,165,106,.16);color:var(--gold-deep);font-weight:800;flex:0 0 auto}
.feature-card,.team-card,.faq-item,.branch-card,.contact-card,.page-hero-card{padding:28px}
.feature-card h3,.team-card h3,.branch-card h3,.contact-card h3,.faq-item h3{margin:0 0 10px;font-size:24px;color:var(--navy-900)}
.feature-card p,.team-card p,.branch-card p,.contact-card p,.faq-item p{margin:0;color:var(--muted);line-height:1.7}
.icon{width:52px;height:52px;border-radius:18px;background:linear-gradient(135deg,#f8efdf,#ecd5a7);display:flex;align-items:center;justify-content:center;font-size:22px;margin-bottom:16px;color:var(--navy-900)}
.about-strip{background:linear-gradient(135deg,var(--navy-900),var(--navy-800));color:#fff}.about-strip .section-title{color:#fff}.about-strip .lead{color:rgba(255,255,255,.82)}
.stat-card{padding:28px;border-radius:26px;background:linear-gradient(180deg,#ffffff 0%,#faf6ef 100%);border:1px solid rgba(197,165,106,.18);text-align:center}.stats-stack{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.stat-number{font-family:"Cormorant Garamond",Georgia,serif;font-size:56px;line-height:1;color:var(--navy-900)}.stat-label{font-weight:700;color:var(--muted);margin-top:6px}
.cta-band{background:linear-gradient(135deg,#f8efe0 0%,#fff 100%);border-top:1px solid rgba(197,165,106,.18);border-bottom:1px solid rgba(197,165,106,.18)}
.page-hero{background:linear-gradient(135deg,var(--navy-950),var(--navy-900));color:#fff;padding:60px 0}.page-hero .section-title{color:#fff}.page-hero-card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.1);border-radius:28px}
.team-photo{width:100%;height:280px;object-fit:cover;border-radius:20px;margin-bottom:18px}.team-avatar{width:78px;height:78px;border-radius:22px;background:linear-gradient(135deg,#f8efdf,#ecd5a7);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:28px;color:var(--navy-900);margin-bottom:18px}.team-role{font-weight:700;color:var(--gold-deep)!important;margin-bottom:10px!important}
.branch-map iframe{width:100%;height:460px;border:0;border-radius:24px;box-shadow:var(--shadow)}
.blog-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:24px}.blog-card{overflow:hidden}.blog-card img{width:100%;height:260px;object-fit:cover}.blog-card .content{padding:24px}.blog-meta{font-size:13px;text-transform:uppercase;letter-spacing:2px;color:var(--gold-deep);font-weight:800;margin-bottom:12px}
.footer{background:var(--navy-950);color:#fff;padding:28px 0 34px;margin-top:40px}.footer-grid{display:grid;grid-template-columns:1.2fr .8fr .8fr;gap:24px}.footer a{color:rgba(255,255,255,.82)}.footer small,.footer-copy{color:rgba(255,255,255,.68)}.footer-brand img{width:150px}
.whatsapp-float{position:fixed;right:18px;bottom:18px;z-index:60;padding:0 18px;height:58px;border-radius:999px;display:flex;align-items:center;justify-content:center;background:#25D366;color:#fff;font-size:16px;font-weight:800;box-shadow:0 18px 30px rgba(37,211,102,.35)}
.whatsapp-float:before{content:"✆";font-size:24px;margin-right:10px}
.reveal{opacity:0;transform:translateY(30px);transition:opacity .7s ease,transform .7s ease}.reveal.visible{opacity:1;transform:none}
.tilt{transition:transform .25s ease,box-shadow .25s ease}.tilt:hover{transform:translateY(-6px);box-shadow:var(--shadow-strong)}
.hide{display:none!important}.center{text-align:center}.mt-0{margin-top:0}.mb-0{margin-bottom:0}
@media (max-width: 1120px){.hero-grid,.grid-4,.stats-stack{grid-template-columns:1fr 1fr}.grid-3,.grid-2,.footer-grid{grid-template-columns:1fr}.hero-copy h1,.section-title{font-size:58px}}
@media (max-width: 860px){.nav-toggle{display:inline-flex;background:rgba(255,255,255,.08);color:#fff;border:1px solid rgba(255,255,255,.12);padding:12px 16px;border-radius:999px}.nav{display:none;position:absolute;left:16px;right:16px;top:94px;background:rgba(8,19,37,.98);border:1px solid rgba(255,255,255,.08);border-radius:22px;padding:14px;box-shadow:var(--shadow-strong)}.nav.open{display:grid}.nav a{padding:12px 14px}.header .wrap{position:relative}.hero-grid,.field-grid,.blog-grid,.grid-4,.stats-stack{grid-template-columns:1fr}.site-top .wrap,.top-links{flex-direction:column;align-items:flex-start}.brand img{width:150px}.brand-text strong{font-size:30px}.hero-copy h1,.section-title{font-size:46px}.whatsapp-float span{display:none}.whatsapp-float{width:62px;height:62px;padding:0;border-radius:50%}.whatsapp-float:before{margin:0}}
''').strip()+"\n", encoding='utf-8')

# JS
(root/'assets'/'main.js').write_text(textwrap.dedent('''
document.addEventListener('DOMContentLoaded', () => {
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav');
  if (navToggle && nav) navToggle.addEventListener('click', () => nav.classList.toggle('open'));

  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => { if (entry.isIntersecting) entry.target.classList.add('visible'); });
    }, { threshold: 0.14 });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('visible'));
  }

  const counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    const counterObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = Number(el.dataset.count || 0);
        const suffix = el.dataset.suffix || '';
        const duration = 1300;
        const start = performance.now();
        const run = (now) => {
          const progress = Math.min((now - start) / duration, 1);
          const value = Math.floor(progress * target);
          el.textContent = value.toLocaleString('en-GB') + suffix;
          if (progress < 1) requestAnimationFrame(run);
        };
        requestAnimationFrame(run);
        counterObserver.unobserve(el);
      });
    }, { threshold: 0.45 });
    counters.forEach(el => counterObserver.observe(el));
  }

  const valuationForm = document.getElementById('valuationForm');
  if (valuationForm) {
    const STORAGE_KEY = 'buyersGalleryValuationDraft';
    const stepEls = valuationForm.querySelectorAll('[data-step]');
    const badges = valuationForm.querySelectorAll('.step-badge');
    let currentStep = 1;
    let partialSubmitted = false;

    const updateStep = (step) => {
      currentStep = step;
      stepEls.forEach(el => el.classList.toggle('hide', Number(el.dataset.step) !== step));
      badges.forEach(el => el.classList.toggle('active', Number(el.dataset.badge) === step));
      const indicator = valuationForm.querySelector('.step-current');
      if (indicator) indicator.textContent = String(step);
      valuationForm.scrollIntoView({ behavior:'smooth', block:'start' });
    };

    const saveDraft = () => {
      const formData = new FormData(valuationForm);
      const data = {};
      for (const [k, v] of formData.entries()) {
        if (v instanceof File) continue;
        data[k] = v;
      }
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    };

    const restoreDraft = () => {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return;
        const data = JSON.parse(raw);
        Object.entries(data).forEach(([k, v]) => {
          const field = valuationForm.elements.namedItem(k);
          if (field && !field.value) field.value = v;
        });
      } catch (e) {}
    };

    const submitHiddenForm = (formName, fields) => {
      const payload = new URLSearchParams();
      payload.append('form-name', formName);
      Object.entries(fields).forEach(([k, v]) => payload.append(k, v || ''));
      return fetch('/', {
        method: 'POST',
        headers: {'Content-Type': 'application/x-www-form-urlencoded'},
        body: payload.toString()
      });
    };

    valuationForm.querySelectorAll('input, select, textarea').forEach(field => {
      field.addEventListener('input', saveDraft);
      field.addEventListener('change', saveDraft);
    });

    valuationForm.querySelectorAll('[data-next]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const required = valuationForm.querySelectorAll(`[data-step="${currentStep}"] [required]`);
        let ok = true;
        required.forEach(field => { if (!field.reportValidity()) ok = false; });
        if (!ok) return;
        saveDraft();
        if (currentStep === 2 && !partialSubmitted) {
          try {
            await submitHiddenForm('buyers-gallery-partial-lead', {
              enquiry_type: 'Partial lead',
              registration: valuationForm.registration.value,
              mileage: valuationForm.mileage.value,
              make: valuationForm.make.value,
              model: valuationForm.model.value,
              name: valuationForm.name.value,
              mobile: valuationForm.mobile.value,
              email: valuationForm.email.value,
              postcode: valuationForm.postcode.value,
            });
            partialSubmitted = true;
          } catch (e) {
            console.warn('Partial lead capture skipped', e);
          }
        }
        if (currentStep < 3) updateStep(currentStep + 1);
      });
    });

    valuationForm.querySelectorAll('[data-back]').forEach(btn => btn.addEventListener('click', () => {
      if (currentStep > 1) updateStep(currentStep - 1);
    }));

    restoreDraft();
    updateStep(1);
    valuationForm.addEventListener('submit', () => localStorage.removeItem(STORAGE_KEY));
  }

  const blogGrid = document.getElementById('blogGrid');
  if (blogGrid) {
    fetch('assets/blog-posts.json')
      .then(r => r.json())
      .then(data => {
        const posts = (data.posts || []).slice().sort((a,b) => new Date(b.date) - new Date(a.date));
        blogGrid.innerHTML = posts.map(post => `
          <article class="card blog-card reveal">
            <img src="${post.image}" alt="${post.title}">
            <div class="content">
              <div class="blog-meta">${new Date(post.date).toLocaleDateString('en-GB', { day:'numeric', month:'long', year:'numeric' })}</div>
              <h3>${post.title}</h3>
              <p>${post.excerpt}</p>
              <div class="note" style="margin-top:14px">${post.content}</div>
            </div>
          </article>`).join('');
        document.querySelectorAll('.blog-card').forEach(el => el.classList.add('visible'));
      })
      .catch(() => {
        blogGrid.innerHTML = '<div class="card feature-card"><h3>Blog coming soon</h3><p>Connect Netlify CMS at /admin to start publishing articles with photos.</p></div>';
      });
  }
});
''').strip()+"\n", encoding='utf-8')

print('site built')
