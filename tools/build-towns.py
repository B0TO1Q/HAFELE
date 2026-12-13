"""Builds /service-areas/ (hub + one page per featured town).
Run: python3 tools/build-towns.py  (from the repo root)"""
import html, json, os, re, markdown

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://hafelelandscaping.com'
VER = re.search(r'styles\.css\?v=([0-9a-z]+)', open(os.path.join(REPO, 'index.html')).read()).group(1)
ALL_TOWNS = ["Avon", "Bristol", "Burlington", "Canton", "Collinsville", "Farmington", "Harwinton", "Litchfield",
             "New Hartford", "Northfield", "Plymouth", "Terryville", "Thomaston", "Torrington", "Unionville"]
e = html.escape

# Where to anchor each photo when a slot crops it (default is the center).
POS = {'country-lot.jpg': '50% 12%', 'work-04.jpg': '50% 38%', 'work-02.jpg': '50% 25%', 'backyard-mower.jpg': '50% 30%'}
def pos(img):
    return f' style="object-position: {POS[img]}"' if img in POS else ''

TOWNS = [
dict(
 name='Burlington', slug='burlington-ct', county='Hartford County', img='hero.jpg',
 alt='Freshly striped front lawn at a home in the Burlington area',
 near=['Canton', 'Farmington', 'Harwinton', 'Bristol'],
 areas='Whigville, the Lake Garda area, the roads around Nassahegon State Forest and Session Woods, and neighborhoods along Routes 4 and 69',
 intro='Burlington is home. Hafele Landscaping & Snow Removal is based here, so Burlington properties are the heart of our route, not an add-on at the edge of it.',
 local='''## Burlington properties take real care

Burlington is hilly and wooded, with a lot of homes set back on long driveways and big lots carved out of the forest. That shapes the work:

- **Shade and leaf drop.** Tall oaks and maples mean thinner grass under the canopy and heavy leaf loads every fall. Cleanups here are bigger jobs than in a cleared suburb.
- **Slopes.** Many yards roll downhill toward the road or the woods. Mowing them evenly, and seeding them without washout, takes the right equipment. Hydroseeding holds on these grades far better than dry seed.
- **Long, steep driveways.** Winter is the real test in Burlington. A driveway that climbs from the road needs to be cleared early and cleared fully, or nobody gets out.''',
 seasons='Snow comes early and stays late at Burlington\u2019s elevation, so whole-season plowing is the plan most of our Burlington customers choose. In fall, leaf cleanup and gutter cleaning go hand in hand: the same trees that shade the lawn fill the gutters.',
 faq=[
  ('Is Hafele really based in Burlington?', 'Yes. Hafele Landscaping & Snow Removal is a Burlington company, and Burlington driveways and lawns are at the center of our route.'),
  ('Can you plow a long or steep driveway in Burlington?', 'Yes. Long, climbing driveways are common in Burlington and they’re a normal part of our winter route. Send a photo with your estimate request so we can see the length and grade.'),
  ('Do you seed shady or sloped lawns?', 'Yes. We seed and hydroseed lawns on slopes and in shade. Hydroseeding is usually the better choice on a grade because the mulch holds the seed in place.'),
 ]),
dict(
 name='Avon', slug='avon-ct', county='Hartford County', img='work-01.jpg',
 alt='Well-kept lawn and landscaping at a home in the Avon area',
 near=['Farmington', 'Canton', 'Burlington', 'Unionville'],
 areas='West Avon, the neighborhoods off Route 44 and Route 10, the homes climbing toward Avon Mountain and Talcott Mountain, and the area around Avon Old Farms',
 intro='Avon homeowners expect a property that looks finished every single week. That’s exactly the standard Hafele is built around: precise mowing, crisp edges and a crew that shows up without being chased.',
 local='''## What Avon lawns and landscapes need

Avon runs from the Farmington River valley up the slopes of Avon and Talcott mountains, so properties vary a lot from one street to the next:

- **Showpiece front lawns.** Many Avon homes have large, open front yards where every stripe and edge is on display. Weekly mowing with clean striping keeps them looking sharp all season.
- **Landscaped beds.** Mature plantings and long bed lines need regular edging and upkeep to keep their shape.
- **Hillside properties.** Homes up the mountain slopes deal with grades, runoff and more snow than the valley floor.''',
 seasons='Spring cleanups in Avon focus on getting beds and edges sharp before the season starts. In winter, our route covers both the valley neighborhoods and the hillside homes, where a clear driveway matters most.',
 faq=[
  ('Do you offer weekly mowing in Avon?', 'Yes. We offer weekly and every-two-week mowing in Avon, finished with trimmed edges and clean stripes. There’s no day to pick: your property joins our standing route.'),
  ('Do you plow driveways on Avon Mountain?', 'Yes. Hillside driveways are part of our winter route. Request an estimate with a photo of your driveway and we’ll confirm.'),
  ('Do you handle landscape bed maintenance?', 'Yes. Grounds maintenance includes bed care, edging and clearing leaves, branches and storm debris, so the whole property looks kept, not just the lawn.'),
 ]),
dict(
 name='Farmington', slug='farmington-ct', county='Hartford County', img='work-06.jpg',
 alt='Striped lawn framed by fall trees',
 near=['Avon', 'Unionville', 'Burlington', 'Bristol'],
 areas='Farmington village, Unionville, the neighborhoods along Route 4 and Route 10, and the homes along the Farmington River and up toward Rattlesnake and Talcott mountains',
 intro='From historic homes in Farmington village to newer neighborhoods in Unionville, Farmington properties deserve care that matches the town’s character. Hafele brings the same precision to every one.',
 local='''## Caring for Farmington properties

Farmington mixes old and new in a way few towns do, and each kind of property asks for something different:

- **Historic village homes.** Older properties in Farmington village often have mature trees, stone walls and established beds. Careful trimming and edging around them matters as much as the mowing.
- **River-valley lawns.** Low ground near the Farmington River tends to stay wet longer in spring. We wait until the ground can take equipment, so the lawn doesn’t get rutted.
- **Newer subdivisions.** Lawns built on compacted construction soil often come in thin. Aeration and overseeding in late summer is usually the fix.''',
 seasons='Fall is big in Farmington: leaf cleanups, gutter cleaning, and aeration and overseeding between mid-August and mid-September. In winter, we plow driveways from the village out to the hills.',
 faq=[
  ('Do you serve Unionville as well as Farmington village?', 'Yes. We serve all of Farmington, including Unionville and Farmington village.'),
  ('My lawn in a newer Farmington neighborhood is thin. What helps?', 'Lawns built on compacted construction soil usually do best with aeration and overseeding in late summer, when UConn recommends seeding in Connecticut. Send photos with your estimate request.'),
  ('Do you clean gutters in Farmington?', 'Yes. Gutter clearing is one of our services, and it’s worth doing after the leaves are down each fall.'),
 ]),
dict(
 name='Canton', slug='canton-ct', county='Hartford County', img='work-04.jpg',
 alt='Striped backyard lawn running out to a wooded edge',
 near=['Collinsville', 'Burlington', 'Avon', 'New Hartford'],
 areas='Collinsville, Canton Center, North Canton, and the neighborhoods along Routes 44, 179 and 202',
 intro='Canton sits right next door to our Burlington base, from the village of Collinsville to the quieter roads of Canton Center and North Canton. Hafele keeps Canton lawns sharp all season and Canton driveways clear all winter.',
 local='''## Canton yards, from the river to the ridges

Canton runs from the Farmington River in Collinsville up into wooded hills, so properties vary a lot:

- **Village lots in Collinsville.** Smaller, closer yards where tidy edges and clean beds make the biggest difference.
- **Large country lots.** Out toward Canton Center and North Canton, bigger lawns and wooded edges mean longer mowing days and heavy fall leaf cleanup.
- **Rolling ground.** Sloped yards benefit from hydroseeding over dry seed when it’s time to renovate.''',
 seasons='Because Canton borders Burlington, Canton driveways sit right on our winter route. Whole-season plowing means we arrive when it snows, with no call needed.',
 faq=[
  ('Do you serve Collinsville?', 'Yes. Collinsville is part of Canton and part of our regular route for mowing, cleanups and snow removal.'),
  ('Do you offer whole-season snow plowing in Canton?', 'Yes. We offer both whole-season and per-storm snow removal in Canton. Seasonal customers don’t need to call when it snows.'),
  ('Can you handle a large property out in North Canton?', 'Yes. Larger lots are a regular part of our work. Send a few photos with your estimate request so we can see the size and layout.'),
 ]),
dict(
 name='Torrington', slug='torrington-ct', county='Litchfield County', img='snow-plowing.jpg',
 alt='Hafele plow truck clearing a snowy driveway',
 near=['Harwinton', 'Litchfield', 'New Hartford', 'Thomaston'],
 areas='Torringford, Burrville and Drakeville, the neighborhoods around downtown, and the homes on the hills on both sides of the Naugatuck River valley',
 intro='Torrington is the largest community in our Litchfield County service area, and its hills and winters ask a lot of a lawn and a driveway. Hafele serves homeowners across Torrington from spring cleanup through the last storm of winter.',
 local='''## What Torrington properties need

Torrington’s downtown sits in the Naugatuck River valley, with neighborhoods climbing the hills on both sides. That terrain shapes everything:

- **Hillside driveways.** Getting up and down a Torrington hill in a storm depends on a driveway that’s cleared early and fully.
- **Sloped lawns.** Many yards are on a grade. Even mowing and seeding that holds take experience on hills.
- **Litchfield Hills winters.** Higher ground in northwest Connecticut tends to see more snow and ice than towns closer to Hartford, so a reliable plow plan matters here more than most places.''',
 seasons='Winter is where we earn our keep in Torrington. Whole-season plowing keeps you on the route automatically. In spring, cleanups clear out plow damage, sand and matted leaves before the first mow.',
 faq=[
  ('Do you plow driveways in Torrington?', 'Yes. We offer whole-season and per-storm snow removal in Torrington, including hillside driveways. Seasonal customers are plowed automatically when it snows.'),
  ('Do you serve Torringford and Burrville?', 'Yes. We serve neighborhoods across Torrington, including Torringford, Burrville and Drakeville.'),
  ('Can you repair plow damage to my lawn in spring?', 'Yes. Spring cleanups include clearing sand and gravel from the lawn edge, leveling ruts and seeding spots damaged over the winter.'),
 ]),
dict(
 name='Bristol', slug='bristol-ct', county='Hartford County', img='fenced-lot.jpg',
 alt='Freshly striped lawn along a white fence and a row of arborvitae',
 near=['Burlington', 'Plymouth', 'Farmington', 'Terryville'],
 areas='Forestville, Edgewood, Federal Hill, Chippens Hill, the neighborhoods around Lake Compounce, and the streets along Routes 6, 69 and 72',
 intro='Bristol borders Burlington, so Bristol homes sit right on our route. From Chippens Hill to Forestville, Hafele keeps Bristol lawns sharp in summer and Bristol driveways open all winter.',
 local='''## Bristol yards, block by block

Bristol is a bigger, busier town than most on our route, and its properties range from tight city lots to wooded hillside homes:

- **Neighborhood lots.** In Forestville, Edgewood and Federal Hill, yards are smaller and closer together. Clean edges along sidewalks and driveways make the biggest difference there.
- **Chippens Hill and the west side.** Higher, more wooded ground with bigger lots, more leaf drop and steeper driveways.
- **Busy streets.** On main roads, the town plow passes often and leaves heavy snow along the curb, so driveways here need clearing early in a storm.''',
 seasons='Because Bristol sits next to our Burlington base, Bristol driveways are a natural fit for whole-season plowing. In spring, cleanups clear away road sand and matted leaves from lawn edges and beds.',
 faq=[
  ('Do you serve all of Bristol?', 'Yes. We serve neighborhoods across Bristol, including Forestville, Edgewood, Federal Hill and Chippens Hill.'),
  ('Do you offer whole-season snow plowing in Bristol?', 'Yes. We offer whole-season and per-storm snow removal. Seasonal customers are plowed automatically when it snows, with no call needed.'),
  ('Do you mow smaller lots in Bristol?', 'Yes. Small and mid-size lots are part of our regular route, mowed, trimmed and edged on a weekly or every-two-week schedule.'),
 ]),
dict(
 name='Harwinton', slug='harwinton-ct', county='Litchfield County', img='country-lot.jpg',
 alt='Large crosshatch-striped lawn rising toward a house in the trees',
 near=['Burlington', 'Torrington', 'Litchfield', 'New Hartford'],
 areas='Harwinton center, the Lake Harwinton area, the farms and back roads off Routes 4, 72 and 118, and the wooded neighborhoods on the Burlington and Torrington lines',
 intro='Harwinton is our neighbor to the west: quiet country roads, open fields and homes tucked into the woods. Hafele serves Harwinton homeowners with mowing, cleanups and snow removal straight from our Burlington base.',
 local='''## What Harwinton properties need

Harwinton is rural in the best way, and that brings its own kind of yard work:

- **Big, open lots.** Many Harwinton homes sit on wide lawns cut from old farmland. Regular mowing keeps them looking kept instead of overgrown.
- **Wooded edges.** Where the lawn meets the trees, leaves, branches and storm debris pile up. Fall and spring cleanups clear the edges and keep the woods from creeping in.
- **Long country driveways.** Driveways here are often long and set well back from the road, so a reliable plow matters when a storm hits.''',
 seasons='Harwinton sits up in the Litchfield Hills, where winters run colder and snowier than the valley towns, so whole-season plowing is the safest bet. In late summer, aeration and overseeding help big lawns thicken up before winter.',
 faq=[
  ('Do you offer whole-season snow plowing in Harwinton?', 'Yes. We offer whole-season and per-storm snow removal. Seasonal customers are plowed automatically when it snows, with no call needed.'),
  ('Can you mow a large property in Harwinton?', 'Yes. Large lots are a regular part of our route. A few photos with your estimate request help us see the size and layout.'),
  ('Do you clear storm debris and branches?', 'Yes. Grounds maintenance includes clearing branches, leaves and storm debris from the lawn and beds.'),
 ]),
dict(
 name='Litchfield', slug='litchfield-ct', county='Litchfield County', img='estate-circle-drive.jpg',
 alt='Large shingle-style home with striped lawns on both sides of a circular drive',
 near=['Torrington', 'Harwinton', 'Northfield', 'Thomaston'],
 areas='the Litchfield Green and the historic district, Bantam, Northfield, Milton, East Litchfield, and the homes around Bantam Lake and along Routes 202, 63, 118 and 254',
 intro='Litchfield properties carry a lot of character, from the historic homes around the Green to lake houses near Bantam and farmland out toward Northfield. Hafele brings careful, consistent work to every one of them.',
 local='''## Caring for Litchfield properties

Litchfield is one of the most historic towns in Connecticut, and many properties here call for a lighter, more careful touch:

- **Historic homes.** Older homes near the Green often have stone walls, mature trees and long-established beds. Trimming and edging around them matters as much as the mowing.
- **Lake and country properties.** Around Bantam Lake and out toward Milton and Northfield, lots are bigger and more open, with longer mowing days and heavier fall cleanups.
- **High-ground winters.** Litchfield sits high in the hills, and it often gets more snow and ice than towns to the south and east. A plow plan you can count on matters here.''',
 seasons='Snow comes early in Litchfield and hangs on, so whole-season plowing is the plan to have. Fall leaf cleanups are big here too: the same old trees that make the town beautiful drop a lot of leaves.',
 faq=[
  ('Do you serve Bantam and Northfield?', 'Yes. We serve all of Litchfield, including Bantam, Northfield, Milton and East Litchfield.'),
  ('Do you mow large properties in Litchfield?', 'Yes. Large lots are a regular part of our route. A few photos with your estimate request help us see the size and layout.'),
  ('Do you offer whole-season snow plowing in Litchfield?', 'Yes. We offer whole-season and per-storm snow removal. Seasonal customers are plowed automatically when it snows, with no call needed.'),
 ]),
dict(
 name='New Hartford', slug='new-hartford-ct', county='Litchfield County', img='side-yard-hydrangea.jpg',
 alt='Striped side yard running back to the woods, past white hydrangeas',
 near=['Canton', 'Burlington', 'Harwinton', 'Torrington'],
 areas='New Hartford center, Pine Meadow, Bakerville, Nepaug, the West Hill Lake area, and the homes along the Farmington River and Routes 44, 202 and 219',
 intro='New Hartford is river-and-ridge country, from the village along the Farmington River to the hills around West Hill Lake. Hafele keeps New Hartford lawns looking sharp and New Hartford driveways clear all winter.',
 local='''## New Hartford yards, from the river to the hills

New Hartford’s terrain changes fast, and so does what each property needs:

- **River-valley lawns.** Low ground along the Farmington River stays wet longer in spring. We wait until the ground can handle equipment so lawns don’t get rutted.
- **Hillside homes.** Up toward Bakerville and West Hill, yards slope and driveways climb. Hydroseeding holds on a grade far better than dry seed when a lawn needs renovating.
- **Wooded lots.** Heavy tree cover means big fall leaf loads and gutters that fill fast.''',
 seasons='New Hartford borders Canton and sits a short drive from our Burlington base. Winter on the hills is serious, so whole-season plowing is the plan most homeowners here want. In fall, leaf cleanup and gutter cleaning go together.',
 faq=[
  ('Do you serve Pine Meadow and Bakerville?', 'Yes. We serve all of New Hartford, including Pine Meadow, Bakerville and Nepaug.'),
  ('Can you plow a steep driveway in New Hartford?', 'Yes. Hillside driveways are part of our winter route. Send a photo of the driveway with your estimate request so we can see the grade.'),
  ('Do you clean gutters in New Hartford?', 'Yes. Gutter clearing is one of our services, and it’s worth doing once the leaves are down each fall.'),
 ]),
dict(
 name='Plymouth', slug='plymouth-ct', county='Litchfield County', img='work-02.jpg',
 alt='Colonial home above a long striped lawn, with wooded hills behind',
 near=['Terryville', 'Bristol', 'Thomaston', 'Harwinton'],
 areas='Terryville, Plymouth Center, Pequabuck, and the neighborhoods along Routes 6, 72 and 262',
 intro='Plymouth, including Terryville, sits between Bristol and Thomaston, and it’s a regular stop on our route. Hafele handles Plymouth lawns, cleanups and driveways season after season.',
 local='''## What Plymouth properties need

Plymouth mixes the village streets of Terryville with hilly, wooded land around Plymouth Center:

- **Terryville neighborhoods.** Mid-size yards where regular mowing and clean edges keep a property looking cared for all season.
- **Hills and woods.** Outside the village, yards are often sloped and shaded, with heavy leaf drop in the fall and more debris after storms.
- **Winter on the ridge.** Plymouth is higher than Bristol next door, and that usually means more snow. Driveways here need to be cleared early and fully.''',
 seasons='Whole-season plowing keeps Plymouth driveways on our route automatically, so there’s no call needed when it snows. In spring, cleanups clear out sand, plow damage and matted leaves before the first mow.',
 faq=[
  ('Do you serve Terryville?', 'Yes. Terryville is part of Plymouth and part of our regular route for mowing, cleanups and snow removal.'),
  ('Do you do fall leaf cleanups in Plymouth?', 'Yes. Fall cleanups clear leaves from the lawn and beds so the grass doesn’t get smothered over the winter.'),
  ('Can you fix plow damage to my lawn in spring?', 'Yes. Spring cleanups include clearing sand and gravel off the lawn edge, leveling ruts and seeding damaged spots.'),
 ]),
dict(
 name='Thomaston', slug='thomaston-ct', county='Litchfield County', img='work-07.jpg',
 alt='Wide striped lawn edged by trees under a clear blue sky',
 near=['Plymouth', 'Litchfield', 'Torrington', 'Harwinton'],
 areas='downtown Thomaston, the neighborhoods on both sides of the Naugatuck River valley, the area near Thomaston Dam, and the homes along Routes 6, 109 and 254',
 intro='Thomaston sits in the Naugatuck River valley with neighborhoods climbing the hills on both sides. Hafele serves Thomaston homeowners from the first spring cleanup to the last storm of winter.',
 local='''## What Thomaston properties need

Thomaston is a valley town, and the hills around it shape most of the work:

- **Hillside lots.** Many homes sit on a slope above the river. Even mowing on a grade, and seeding that stays put, take the right equipment and experience.
- **Older neighborhoods.** Near downtown, established yards with mature trees and tight spaces need careful trimming and tidy edges.
- **Valley winters.** Snow and ice on Thomaston’s hills can make a driveway impossible to climb if it isn’t cleared early.''',
 seasons='Winter matters most on Thomaston’s hills, so whole-season plowing is the plan to have. In late summer, aeration and overseeding help thin or shaded lawns come back thicker.',
 faq=[
  ('Do you plow hillside driveways in Thomaston?', 'Yes. Hillside driveways are part of our winter route. Request an estimate with a photo of your driveway and we’ll confirm.'),
  ('Do you offer weekly mowing in Thomaston?', 'Yes. We offer weekly and every-two-week mowing, finished with trimmed edges and clean stripes.'),
  ('Can you help a thin, shady lawn?', 'Yes. Aeration and overseeding in late summer is usually the fix. Send a few photos with your estimate request.'),
 ]),
]

SVCS = [('Lawn & Turf Care', 'mow', 'mowing', 'Weekly or every-two-week mowing, trimming and edging, finished with crisp stripes.'),
        ('Grounds Maintenance', 'maint', 'maintenance', 'Bed care, edging, and leaves, branches and storm debris cleared.'),
        ('Spring & Fall Cleanups', 'maint', 'maintenance', 'Seasonal cleanups that get the property ready for what’s next.'),
        ('Lawn Renovation', 'seed', 'seeding', 'Aeration, overseeding, seeding and hydroseeding.'),
        ('Gutter & Exterior Care', 'gutter', 'gutters', 'Gutters cleared and siding washed to protect your home.'),
        ('Snow Removal', 'snow', 'snow', 'Whole-season or per-storm. On our route, we arrive when it snows.'),
        ('Four-Season Care', 'care', 'care', 'One annual agreement covering the property all year.')]

def head(title, desc, url, ld, current='areas'):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hafele Landscaping &amp; Snow Removal">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg?v=1">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-tight-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={VER}">
<link rel="icon" type="image/png" href="/assets/logo/favicon.png">
<meta name="theme-color" content="#1D3326">
<script src="/analytics.js?v=3" defer></script>
{''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' + chr(10) for x in ld)}</head>
<body>

<header class="topbar">
  <div class="wrap topbar-in">
    <a href="/" class="brand" aria-label="Hafele Landscaping &amp; Snow Removal LLC — home">
      <img class="brand-emblem" src="/assets/logo/emblem-green-200.png" alt="" width="200" height="143">
      <img class="brand-word" src="/assets/logo/wordmark-green-360.png" alt="" width="360" height="91">
    </a>
    <nav aria-label="Main" class="nav">
      <a class="dnav dnav-sec" href="/">Home</a>
      <a class="dnav dnav-sec" href="/services.html">Services</a>
      <a class="dnav dnav-sec" href="/about.html">About</a>
      <a class="dnav dnav-sec" href="/blog/">Blog</a>
      <a class="dnav dnav-phone" href="tel:+12035606079">(203) 560-6079</a>
      <details class="mnav">
        <summary aria-label="Menu">Menu</summary>
        <div class="mnav-panel">
          <a href="/">Home</a>
          <a href="/services.html">Services</a>
          <a href="/about.html">About &amp; Contact</a>
          <a href="/blog/">Blog</a>
          <a href="/#book">Request an Estimate</a>
        </div>
      </details>
      <a class="btn btn-solid nav-quote" href="/#book">Request an Estimate</a>
    </nav>
  </div>
</header>

<main>
'''

def foot(title='Your Property, in Good Hands.'):
    return f'''
<section class="cta">
  <div class="wrap cta-in">
    <h2 class="cta-title">{e(title)}</h2>
    <div class="cta-actions">
      <a class="btn btn-gold" href="/#book">Request an Estimate</a>
      <a class="btn btn-line-light" href="sms:+12035606079">Text (203) 560-6079</a>
    </div>
  </div>
</section>

</main>

<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <img class="footer-logo" loading="lazy" decoding="async" src="/assets/logo/lockup-gold-540.png" alt="Hafele Landscaping &amp; Snow Removal LLC" width="540" height="451">
      <div class="fcol">
        <span class="fh">Contact</span>
        <a href="tel:+12035606079">(203) 560-6079</a>
        <a href="mailto:hafelelandscapingllc@gmail.com">hafelelandscapingllc@gmail.com</a>
        <span>Calls &amp; texts, 24 hours</span>
      </div>
      <div class="fcol">
        <span class="fh">Payment</span>
        <span>Check, Apple Pay, PayPal, Venmo, Cash App, Jobber or cash</span>
      </div>
    </div>
    <div class="footer-base">
      <span>© 2026 Hafele Landscaping &amp; Snow Removal LLC</span>
      <span><a href="/service-areas/">Service Areas</a> · <a href="/blog/">Blog</a> · <a href="/privacy.html">Privacy</a> · Licensed &amp; Insured · BBB Accredited</span>
    </div>
  </div>
</footer>

<div class="mbar">
  <a href="tel:+12035606079">Call</a>
  <a href="sms:+12035606079">Text</a>
  <a class="mbar-book" href="/#book">Get an Estimate</a>
</div>

<script src="/script.js?v={VER}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "6eabc4d03504421d9767bbcb174fd07f"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''

BUSINESS = {"@type": "LandscapingBusiness", "@id": SITE + "/#business", "name": "Hafele Landscaping & Snow Removal LLC",
            "url": SITE + "/", "telephone": "+1-203-560-6079", "image": SITE + "/assets/img/hero.jpg"}
bySlug = {t['name']: t for t in TOWNS}
VILLAGES = {'Collinsville': 'Canton', 'Unionville': 'Farmington', 'Terryville': 'Plymouth', 'Northfield': 'Litchfield'}
for v, p in VILLAGES.items(): bySlug[v] = bySlug[p]
base = os.path.join(REPO, 'service-areas'); os.makedirs(base, exist_ok=True)

for t in TOWNS:
    url = f'{SITE}/service-areas/{t["slug"]}/'
    n = t['name']
    title = f'Lawn Care & Snow Removal in {n}, CT | Hafele'
    desc = f'Licensed, insured lawn care, cleanups, seeding and snow removal in {n}, CT. Weekly mowing and whole-season plowing. A personal reply within 24 hours.'
    ld = [
      {"@context": "https://schema.org", "@type": "Service", "name": f"Lawn care and snow removal in {n}, CT",
       "serviceType": ["Lawn care", "Landscape maintenance", "Snow removal", "Hydroseeding", "Gutter cleaning"],
       "provider": BUSINESS, "areaServed": {"@type": "City", "name": f"{n}, CT", "containedInPlace": {"@type": "AdministrativeArea", "name": f"{t['county']}, Connecticut"}}, "url": url},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Service Areas", "item": SITE + "/service-areas/"},
        {"@type": "ListItem", "position": 3, "name": f"{n}, CT", "item": url}]}]
    svc = ''.join(f'<li><a href="/?service={k}#book"><span class="ts-name">{e(s)}</span><span class="ts-desc">{e(d)}</span></a></li>' for s, k, a, d in SVCS)
    near = ', '.join(f'<a href="/service-areas/{bySlug[x]["slug"]}/">{e(x)}</a>' if x in bySlug else f'<span>{e(x)}</span>' for x in t['near'])
    faq = ''.join(f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    page = head(title, desc, url, ld) + f'''
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/service-areas/">Service Areas</a><span aria-hidden="true">/</span><span>{e(t["county"])}</span></nav>
      <h1 class="page-title"><span class="phr">Lawn Care &amp;</span> <span class="phr">Snow Removal</span> <span class="phr">in {e(n)}, CT.</span></h1>
      <p class="hero-trust town-trust"><span>Licensed &amp; Insured</span><span>BBB Accredited</span><span>5.0 on Google</span></p>
    </div>
    <a class="btn btn-gold" href="/#book">Request an Estimate</a>
  </div>
</section>

<section class="section town">
  <div class="wrap town-grid">
    <div class="prose town-prose">
      <p class="town-intro">{e(t["intro"])}</p>
      <figure class="town-figure"><img src="/assets/img/{t["img"]}" alt="{e(t["alt"])}"{pos(t["img"])}></figure>
{markdown.markdown(t["local"])}
      <h2>Through the seasons in {e(n)}</h2>
      <p>{e(t["seasons"])}</p>
      <p>See how our <a href="/snow-removal/">snow removal plans</a> work.</p>
      <h2>Where we work in {e(n)}</h2>
      <p>We serve homes across {e(n)}, including {e(t["areas"])}.</p>
    </div>
    <aside class="town-side">
      <p class="eyebrow">Services in {e(n)}</p>
      <ul class="town-svcs">{svc}</ul>
      <p class="town-side-note">Tap a service to start an estimate. Send a few photos and we’ll reply within 24 hours.</p>
    </aside>
  </div>
</section>

<section class="section section-rule">
  <div class="wrap grid12">
    <div class="faq-intro">
      <p class="eyebrow">{e(n)} FAQ</p>
      <h2 class="sec-title">Common Questions.</h2>
    </div>
    <div class="faq-list">{faq}</div>
  </div>
</section>

<section class="section section-rule">
  <div class="wrap">
    <p class="eyebrow">Nearby</p>
    <p class="town-near">We also serve {e(n)}’s neighbors: {near}. <a href="/service-areas/">See all 15 towns</a>.</p>
  </div>
</section>
''' + foot(f'Ready When You Are, {n}.')
    d = os.path.join(base, t['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page)

# hub
url = SITE + '/service-areas/'
ld = [{"@context": "https://schema.org", **BUSINESS, "areaServed": [{"@type": "City", "name": f"{x}, CT"} for x in ALL_TOWNS]}]
cards = ''.join(f'''
      <a class="post-card" href="/service-areas/{t["slug"]}/">
        <span class="post-card-media"><img src="/assets/img/{t["img"]}" alt="" loading="lazy"{pos(t["img"])}></span>
        <span class="post-tag">{e(t["county"])}</span>
        <span class="post-card-title">{e(t["name"])}, CT</span>
        <span class="post-card-more">Lawn care &amp; snow removal in {e(t["name"])}</span>
      </a>''' for t in TOWNS)
towns = ''.join((f'<li><a href="/service-areas/{bySlug[x]["slug"]}/">{e(x)}</a></li>' if x in bySlug else f'<li>{e(x)}</li>') for x in ALL_TOWNS)
hub = head('Service Areas: Lawn Care & Snow Removal in 15 CT Towns | Hafele',
           'Hafele serves 15 towns in Hartford and Litchfield counties, including Burlington, Avon, Bristol, Canton, Litchfield and Torrington. Lawn care, cleanups and snow removal.',
           url, ld) + f'''
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <p class="eyebrow eyebrow-light">Service Areas</p>
      <h1 class="page-title"><span class="phr">15 Towns,</span> <span class="phr">One Dedicated Crew.</span></h1>
    </div>
    <a class="btn btn-gold" href="/#book">Request an Estimate</a>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="post-grid">{cards}
    </div>
  </div>
</section>

<section class="section section-rule">
  <div class="wrap">
    <p class="eyebrow">Every Town We Serve</p>
    <ul class="hub-towns">{towns}</ul>
    <p class="town-side-note">Across Hartford and Litchfield counties. Not sure if you’re on the route? Request an estimate and ask.</p>
  </div>
</section>
''' + foot()
open(os.path.join(base, 'index.html'), 'w').write(hub)

# ---- Snow Removal service page (/snow-removal/) ----
# Only claims the site already makes elsewhere: residential driveways and commercial lots,
# whole-season or per-storm, seasonal customers plowed automatically, 15 towns, licensed & insured.
url = SITE + '/snow-removal/'
SNOW_FAQ = [
  ('Do you offer seasonal contracts or per-storm plowing?', 'Both. A whole-season contract puts you on our route for the winter, and we plow automatically when it snows, with no call needed. Per-storm service is billed for each plowing.'),
  ('Do you plow commercial lots?', 'Yes. We plow residential driveways and commercial lots, for the whole season or per storm.'),
  ('Which towns do you plow?', 'We plow across 15 towns in Hartford and Litchfield counties, from our home base in Burlington: Avon, Bristol, Burlington, Canton, Collinsville, Farmington, Harwinton, Litchfield, New Hartford, Northfield, Plymouth, Terryville, Thomaston, Torrington and Unionville.'),
  ('When should I sign up for snow removal?', 'As early as you can. Seasonal routes fill up, and once a route is full it can’t safely take on more driveways. If winter has already started, request an estimate and we’ll tell you if there’s room.'),
  ('How do I get a price?', 'Request an estimate with a few photos of your driveway or lot. Nate follows up personally, usually within 24 hours.'),
]
ld = [
  {"@context": "https://schema.org", "@type": "Service", "name": "Snow removal and plowing", "serviceType": "Snow removal",
   "description": "Residential driveway and commercial lot plowing, whole-season or per-storm, across 15 towns in Central Connecticut.",
   "provider": BUSINESS, "areaServed": [{"@type": "City", "name": f"{x}, CT"} for x in ALL_TOWNS], "url": url},
  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SNOW_FAQ]},
  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
    {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services.html"},
    {"@type": "ListItem", "position": 3, "name": "Snow Removal", "item": url}]}]
towns = ''.join((f'<li><a href="/service-areas/{bySlug[x]["slug"]}/">{e(x)}</a></li>' if x in bySlug else f'<li>{e(x)}</li>') for x in ALL_TOWNS)
faq = ''.join(f'<details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in SNOW_FAQ)
page = head('Snow Removal & Plowing in Central CT | Hafele',
            'Driveway and commercial lot plowing across 15 Central CT towns. Whole-season or per-storm. Request a snow removal estimate before the next storm.',
            url, ld) + f"""
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/services.html">Services</a><span aria-hidden="true">/</span><span>Snow Removal</span></nav>
      <h1 class="page-title"><span class="phr">Snow Removal</span> <span class="phr">&amp; Plowing</span> <span class="phr">in Central CT.</span></h1>
      <p class="hero-trust town-trust"><span>Licensed &amp; Insured</span><span>BBB Accredited</span><span>5.0 on Google</span></p>
    </div>
    <a class="btn btn-gold" href="/?service=snow#book">Request a Snow Estimate</a>
  </div>
</section>

<section class="section town">
  <div class="wrap town-grid">
    <div class="prose town-prose">
      <p class="town-intro">When a storm rolls through the Farmington Valley and the Litchfield Hills, Hafele keeps driveways and lots clear, storm after storm. We plow homes and businesses across 15 Central Connecticut towns from our base in Burlington.</p>
      <figure class="town-figure"><img src="/assets/img/snow-plowing.jpg" alt="Hafele plow truck clearing a snowy driveway"></figure>
      <h2>What we plow</h2>
      <h3>Residential driveways</h3>
      <p>Short and flat, long and winding, or climbing a hillside: driveways of every kind are part of our winter route.</p>
      <h3>Commercial lots</h3>
      <p>Parking lots for local businesses, cleared so customers and employees can get in and out safely.</p>
      <h2>Whole-season or per-storm</h2>
      <ul>
        <li><strong>Whole-season contract.</strong> You’re on our route for the winter. When it snows, we come automatically, with no call needed.</li>
        <li><strong>Per-storm service.</strong> You pay for each plowing. A good fit for short driveways and flexible mornings.</li>
      </ul>
      <p>Not sure which fits? Our guide to <a href="/blog/snow-removal-contract-connecticut/">whole-season vs. per-storm contracts</a> walks through it.</p>
      <h2>Before the first storm</h2>
      <p>A little prep protects your lawn and gets you plowed out faster all winter. See how to <a href="/blog/prepare-driveway-for-snow-plowing/">get your driveway ready</a>, and which <a href="/blog/ice-melt-concrete-pets/">ice melt is safe for concrete and pets</a>.</p>
      <h2>Towns we plow</h2>
      <p>We plow across Hartford and Litchfield counties. Tap your town for local details.</p>
      <ul class="hub-towns">{towns}</ul>
    </div>
    <aside class="town-side">
      <p class="eyebrow">Choose a plan</p>
      <ul class="town-svcs">
        <li><a href="/?service=snow#book"><span class="ts-name">Whole Season</span><span class="ts-desc">On our route all winter. Plowed automatically when it snows.</span></a></li>
        <li><a href="/?service=snow#book"><span class="ts-name">Per Storm</span><span class="ts-desc">Pay for each plowing, when you need it.</span></a></li>
      </ul>
      <p class="town-side-note">Send a few photos of your driveway or lot and we’ll reply within 24 hours.</p>
    </aside>
  </div>
</section>

<section class="section section-rule">
  <div class="wrap grid12">
    <div class="faq-intro">
      <p class="eyebrow">Snow Removal FAQ</p>
      <h2 class="sec-title">Common Questions.</h2>
    </div>
    <div class="faq-list">{faq}</div>
  </div>
</section>
""" + foot('Get on the Route Before the Next Storm.')
d = os.path.join(REPO, 'snow-removal'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w').write(page)
print('built', len(TOWNS), 'towns + snow removal page')
