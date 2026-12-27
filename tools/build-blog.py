"""Builds /blog/ (index + one page per post) for hafelelandscaping.com.
Run from anywhere: python3 build.py  -> writes into the HAFELE repo."""
import html, json, os, re, markdown

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://hafelelandscaping.com'
V = open(os.path.join(REPO, 'index.html')).read()
VER = re.search(r'styles\.css\?v=([0-9a-z]+)', V).group(1)
DATE = '2026-11-26'

POSTS = [
dict(
 slug='gutter-guards-avon-ct', tag='Gutter & Exterior Care', svc='gutter', date='2026-12-27',
 img='gutter-guards-avon-2.jpg', alt='New gutter guard running along the roof edge of a ranch home in Avon, CT',
 title='Gutter Guards for a Pine-Shaded Home in Avon, CT',
 seo='Gutter Guard Installation in Avon, CT | Hafele',
 desc='A ranch home in Avon kept clogging under a canopy of pines. Here’s how we cleaned the gutters and installed low-profile gutter guards in one visit.',
 body='''
On December 15 we were in [Avon](/service-areas/avon-ct/) on a rainy day, cleaning gutters and installing gutter guards on a ranch-style home.

## The problem: a canopy of pines

Tall pines hang right over this roof. Every season the gutters filled with pine needles, sap, acorns and leaves, and the homeowner was cleaning them out again and again. Clogged gutters overflow, and in a Connecticut winter that water freezes along the roof edge and on the walkway below.

## The fix: clean first, then guard

We cleaned out every run of gutter first, so nothing would be trapped under the new guards. Then we installed gutter guards along the full roof line.

<div class="post-pair"><img src="/assets/img/gutter-guards-avon-valley-2.jpg" alt="Gutter guard installed where two roof lines meet above a walkway"><img src="/assets/img/gutter-guards-avon-install-2.jpg" alt="Gutter guard being installed from a ladder at the roof edge"></div>

The guards are low-profile, so they sit neatly on the existing gutters and are hard to spot from the yard. Water still flows straight through, while needles and leaves stay on top and blow or wash off.

## The result

Less buildup, fewer clogs, and one less thing for the homeowner to climb a ladder for. In their words, a very happy homeowner.

## Is your home a good fit for gutter guards?

Guards are worth a look if:

- **Trees hang over your roof,** especially pines that drop needles all year.
- **You clean your gutters more than once or twice a year** and they still clog.
- **Water spills over the edge** in heavy rain, or ice builds up along the roof line in winter.

Guards don't make gutters maintenance-free, but they cut down on how often they need attention.

## Get your gutters ready for winter

If your gutters need cleaning, keep clogging, or you're thinking about gutter guards, Hafele can help. We clean gutters and install gutter guards across 15 towns in Hartford and Litchfield counties. See our [gutter and exterior care](/services.html#gutters), or send us a few photos of your roof line for an estimate.
'''),
dict(
 slug='prepare-driveway-for-snow-plowing', tag='Snow Removal', svc='snow', date='2026-12-04',
 img='snow-plowing.jpg', alt='Plow truck clearing a snowy residential driveway',
 title='How to Get Your Driveway Ready Before the First Big Storm',
 seo='How to Prep Your Driveway for Snow Plowing in CT',
 desc='Stake the edges, clear the clutter, mark what’s hidden. A 30-minute checklist that saves your lawn, your landscaping and your plow driver a lot of trouble.',
 body='''
Once a foot of snow is on the ground, your driveway looks like one flat white field. Your plow driver can’t see the edge of the pavement, the sprinkler head by the walk or the garden hose you left out in October.

Thirty minutes of prep before the first storm protects your lawn and landscaping, and gets you plowed out faster all winter. Here’s the checklist.

## 1. Stake the edges

Driveway markers are the single most useful thing you can do. These are the tall, thin stakes with a reflector on top, sold at any hardware store.

- **Put one every 10 to 15 feet** along both sides of the driveway, and closer together on curves.
- **Set them right at the edge of the pavement**, not out in the lawn. The plow follows the stakes.
- **Mark the corners** where the driveway meets the road and the garage apron.
- **Do it before the ground freezes.** Once it’s frozen solid, stakes are hard to push in.

Without stakes, the plow is guessing where the pavement ends, and the lawn along the edge is what pays for it.

## 2. Mark everything that hides under snow

Walk the driveway and look for anything a plow blade could catch. Put a stake next to each one:

- Landscape lights and sprinkler heads
- Low walls, curbing and the edges of raised beds
- Drainage grates and catch basins
- Walkway pavers or a stone border that sits higher than the driveway
- Boulders, or a fire hydrant near the end of the drive

## 3. Clear the clutter

Anything left on the driveway in December is going to be frozen in place until March. Put away:

- Garden hoses, planters, bikes and kids’ toys
- Leftover fall decorations and doormats at the garage
- Portable basketball hoops near the edge of the driveway

## 4. Fix what will get worse

- **Loose pavers or broken asphalt edges.** A plow blade can catch them and tear them up. Point them out to your plow company now.
- **Low branches over the driveway.** Heavy, wet snow bends them down into the truck’s path. Trim anything hanging lower than about 10 feet.
- **Clogged gutters.** Clogged gutters overflow and freeze, and the water often lands right on the walkway or driveway as ice. Clean them once the leaves are down.

## 5. Plan where the cars go

A plow can’t clear around a car. If you can, park in the garage or at one end of the driveway during a storm, and park in the same spot every time so your plow driver knows what to expect.

## 6. Tell your plow company the details

A quick note now saves confusion at 4 a.m. later. Let them know:

- **Where to put the snow**, and where not to put it (on top of the shrubs, or against the fence).
- **Your driveway surface.** Gravel and dirt driveways are plowed differently from asphalt.
- **What time you leave in the morning**, if you have an early commute.
- **Anything new** since last winter: a new walkway, new plantings, a fence.

## 7. Stock up before the rush

Buy ice melt and a good shovel before the first storm, when the shelves are still full. For steps and walkways, see our guide to [ice melt that won’t wreck your concrete or hurt your dog](/blog/ice-melt-concrete-pets/).

## Not on a plow route yet?

If you haven’t lined up snow removal, now is the time. Read [whole-season vs. per-storm contracts](/blog/snow-removal-contract-connecticut/) to see which fits you. Hafele Landscaping & Snow Removal plows residential driveways across 15 towns in Hartford and Litchfield counties, with both whole-season and per-storm [snow removal](/snow-removal/). On our route, we arrive when it snows.
'''),
dict(
 slug='ice-melt-concrete-pets', tag='Snow Removal', svc='snow', date='2026-12-04',
 img='work-05.jpg', alt='Asphalt driveway beside a front lawn at a Cape-style home',
 title='Ice Melt That Won’t Wreck Your Concrete or Hurt Your Dog',
 seo='Best Ice Melt for Concrete and Pets in Connecticut',
 desc='Rock salt, calcium chloride, magnesium chloride, “pet safe” blends: what each one does to your concrete, your lawn and your dog’s paws, and what to use instead.',
 body='''
Every ice melt on the shelf promises to work faster and colder than the next one. Very few bags tell you what the product does to your steps, your lawn or your dog.

Here’s a plain-English guide for Connecticut homeowners.

## The main types, compared

**Rock salt (sodium chloride)**
- The cheapest and most common option.
- Works well down to about 15°F. Below that it slows way down.
- Hard on concrete over time, kills the grass along the driveway edge, and irritates paws.

**Calcium chloride**
- Works in much colder weather, down to around −25°F, and works fast.
- Can damage concrete when overused.
- The most dangerous for pets: it can burn paws, and if a dog eats it, it can cause sores in the mouth and stomach.

**Magnesium chloride**
- Works in cold weather and is generally gentler on plants than rock salt.
- Often sold in “pet friendly” blends, but it can still upset a dog’s stomach.
- Research shows it can still chemically damage concrete, so don’t treat it as concrete-safe.

**Calcium magnesium acetate (CMA)**
- The gentlest option for concrete and plants.
- Expensive, and doesn’t work well below about 20°F.

**Urea-based “pet safe” products**
- Gentler on paws, but only effective down to about 25°F.
- Too much of it runs off into the lawn and beds as fertilizer.

**Sand or grit**
- Melts nothing, but gives you traction right away at any temperature.
- Safe for concrete, pets and plants. Sweep it up in spring.

## Never use these on concrete

Avoid any product with **ammonium nitrate or ammonium sulfate**. They’re fertilizers sometimes sold as ice melt, and they chemically attack concrete and can quickly ruin the surface.

## New concrete? Skip ice melt the first winter

Concrete keeps curing and gaining strength for months after it’s poured. Concrete industry groups recommend keeping all ice melt off it during its first winter. Use sand for traction instead.

## About “pet safe” labels

There’s no rule for what can be called pet safe, so the label alone doesn’t mean much. Even the gentler products can cause vomiting or diarrhea if a dog licks enough of them off its paws. To keep your dog safe:

- **Wipe or rinse paws** after every walk. Keep a towel by the door.
- **Use less product**, only where people actually walk.
- **Try booties** if your dog will wear them.
- **Keep dogs off freshly treated areas** until the ice melts.

If your dog is drooling, vomiting or acting off after getting into ice melt, call your vet or the ASPCA Animal Poison Control Center at (888) 426-4435.

## How to use less and get better results

- **Shovel or plow first.** Ice melt is for the thin layer that’s left, not for a foot of snow.
- **Spread it thin.** A light scatter works. Piles of pellets don’t work faster; they just soak into the concrete and the lawn.
- **Put some down before the storm** on steps and walkways, so ice can’t bond to the surface.
- **Keep it off the lawn and beds.** Grass and shrubs along the driveway turn brown in spring from salt.
- **Sweep up leftovers** once the ice is gone, so they don’t track inside.

## Our pick for most homes

- **Steps and walkways:** a CMA or magnesium chloride blend, used lightly.
- **Pet paths:** sand, or a urea-based product, and wipe paws afterward.
- **Concrete less than a year old:** sand only.
- **Deep cold below about 15°F:** a calcium chloride blend, used sparingly and kept away from dogs.

## Let the plow do the heavy lifting

The less snow left behind, the less ice melt you need. A clean, early plow keeps snow from getting packed into ice in the first place. See how to [get your driveway ready before the first big storm](/blog/prepare-driveway-for-snow-plowing/), or learn about Hafele’s whole-season and per-storm [snow removal](/snow-removal/) across Hartford and Litchfield counties. If salt has browned the edge of your lawn by spring, a [spring cleanup](/blog/spring-yard-cleanup-connecticut/) with spot seeding brings it back.
'''),
dict(
 slug='snow-removal-contract-connecticut', tag='Snow Removal', svc='snow',
 img='snow-plowing.jpg', alt='Plow truck clearing a snowy residential driveway',
 title='Snow Removal Contracts in Connecticut: Whole-Season vs. Per-Storm',
 seo='Snow Removal Contracts in CT: Seasonal vs. Per-Storm',
 desc='Seasonal or per-storm snow plowing? How each works, who each fits, and what to ask before you sign, from a Burlington, CT plow company.',
 body='''
When the first storm is in the forecast, every plow company's phone starts ringing at once. The homeowners who planned ahead are already on a route. Everyone else is hoping someone has room.

If you live in Burlington, Avon, Farmington, Canton or anywhere in the Farmington Valley and Litchfield Hills, here's how snow removal contracts work, and how to choose the right one before winter hits.

## The two main options

**Whole-season contract.** You pay one set price for the winter. Your driveway is plowed after every qualifying storm, with no calls and no surprise bills.

- Best for: people who commute early, can't be snowed in, or want one less thing to think about.
- The trade-off: you pay the same whether it's a light winter or a heavy one.

**Per-storm service.** You pay for each plowing.

- Best for: people who work from home, have flexible mornings or have a short, simple driveway.
- The trade-off: a heavy winter costs more, and per-storm customers are often scheduled after seasonal ones.

## What to ask before you sign

1. **What's the trigger depth?** Most contracts start plowing at a set amount of snow, often around 2 inches. Ask what yours is.
2. **Is the route guaranteed?** On a seasonal plan, you shouldn't have to call. Ask whether they come automatically.
3. **When will they arrive?** Ask what time they typically reach your street during an overnight storm.
4. **Are walkways and steps included?** Many contracts cover the driveway only.
5. **What about the end of the driveway?** Town plows often push a bank back across it after you've been cleared. Ask if a return visit is included.
6. **Are they licensed and insured?** A plow truck working near your garage, car and lawn should be. Ask to see proof.

## Book before the first storm

Seasonal routes fill up. Once a company's route is full, it can't safely add driveways without making everyone wait longer. Signing up in October or November gets you on the route before the rush. Once you're signed up, take half an hour to [get your driveway ready](/blog/prepare-driveway-for-snow-plowing/) before the first storm.

## Snow removal from Hafele

Hafele Landscaping & Snow Removal plows residential driveways across 15 towns in Hartford and Litchfield counties. We offer both whole-season and per-storm [snow removal](/snow-removal/). Once you're on our route, we arrive when it snows, no call needed. We're licensed and insured.
'''),
dict(
 slug='when-to-overseed-lawn-connecticut', tag='Lawn Renovation', svc='seed',
 img='backyard-hillside.jpg', alt='Long striped backyard lawn climbing toward a house',
 title='When to Aerate and Overseed a Connecticut Lawn',
 seo='When to Aerate and Overseed a Lawn in Connecticut',
 desc='The best window to aerate and overseed in CT is mid-August to mid-September. Here’s why, how to prep, and how late is too late.',
 body='''
If your lawn came out of summer thin, patchy or full of weeds, fall is your best chance to fix it. Timing is everything, and in Connecticut the window is shorter than most people think.

## The short answer: mid-August to mid-September

According to the [UConn Home & Garden Education Center](https://homegarden.cahnr.uconn.edu/?p=1682), **August 15 through mid-September is the best time to establish or renovate a lawn in Connecticut**, and the traditional cutoff for seeding is **before October 4**.

Why late summer beats spring:

- **Warm soil, cooler air.** Seed sprouts fast in warm ground, while cooler days are easier on young grass.
- **Fewer weeds.** Crabgrass and other summer weeds are winding down, so new grass isn't fighting for space.
- **Fall rain.** Late-summer and early-fall rains help keep seed moist.
- **Two growing seasons.** UConn notes that seeding in late August gives new grass both fall and spring to establish before summer heat.

Spring seeding can work for small bare spots, but for a full overseeding, late summer is the clear winner.

## Why aerate first?

Core aeration pulls small plugs of soil out of the lawn. It loosens compacted ground, lets water and air reach the roots, and gives new seed perfect little pockets to settle into. Aerating right before overseeding means far more of the seed actually takes.

It matters most for lawns that get heavy foot traffic, have kids and pets running on them, sit on clay-heavy soil, or were built on compacted ground after construction.

## How to prepare

1. **Test your soil.** UConn recommends a soil test before renovating, so lime and fertilizer match what your lawn actually needs.
2. **Mow a little shorter** than usual right before the work, so seed can reach the soil.
3. **Aerate**, then **overseed** with a mix suited to your conditions. UConn suggests Kentucky bluegrass, fescues and ryegrass for sunny lawns.
4. **Keep it moist.** Light, frequent watering until the new grass is up, then deeper, less frequent watering.
5. **Hold off on mowing** the new grass until it's tall enough to cut without pulling seedlings.

## Aeration and overseeding in the Farmington Valley and Litchfield Hills

Hafele Landscaping & Snow Removal offers aeration and overseeding, plus [seeding and hydroseeding](/services.html#seeding), across Burlington, Avon, Farmington, Canton, Torrington and 10 more towns in Hartford and Litchfield counties. Fall spots fill up fast, so booking by early August is best.
'''),
dict(
 slug='fall-lawn-care-connecticut', tag='Fall Cleanup', svc='maint',
 img='fall-cleanup.jpg', alt='Yard during a fall leaf cleanup',
 title='How to Get Your Lawn Ready for a Connecticut Winter',
 seo='Fall Lawn Care in Connecticut: Get Ready for Winter',
 desc='Seven fall lawn care steps for Hartford and Litchfield county homes, from leaf cleanup to the last mow, so your lawn comes back strong in spring.',
 body='''
The lawn you'll have next May is decided this fall. What you do between September and the first hard freeze sets up how your grass handles a Connecticut winter, and how fast it greens up in spring.

Here's a simple checklist for homeowners in Burlington, Avon, Farmington, Canton, Torrington and the surrounding towns.

## 1. Don't let leaves sit

A thick layer of wet leaves smothers grass, blocks light and invites disease and snow mold. Clear them regularly through the fall, not just once at the end.

## 2. Keep mowing until it stops growing

Cool-season grass keeps growing well into fall. Keep mowing on schedule until growth stops, following the one-third rule: never cut more than a third of the blade at once.

## 3. Make the last mow a little shorter

For the final cut of the year, bring the height down slightly. Shorter grass going into winter is less likely to mat down under snow, which helps prevent snow mold. Don't scalp it, though.

## 4. Fertilize in the fall

UConn's Home & Garden Education Center calls fall a great time to fertilize and lime Connecticut lawns. A soil test tells you exactly how much your lawn needs. Lawn fertilizers sold in Connecticut are phosphorus-free under a 2013 state law.

## 5. Fix thin spots early

If you're overseeding, do it by mid-September. UConn notes the traditional cutoff for seeding in Connecticut is before October 4. See our post on [when to aerate and overseed](/blog/when-to-overseed-lawn-connecticut/).

## 6. Clean the gutters

Once the leaves are down, clear the [gutters](/services.html#gutters). Clogged gutters overflow, soak the foundation and turn into ice dams once the freezing starts.

## 7. Mark the edges before the snow

Put stakes or reflective markers along the driveway, walks and any beds near the pavement. It helps your plow driver keep the snow on the driveway and off your lawn and plantings.

## Let Hafele handle it

Hafele Landscaping & Snow Removal does fall cleanups, gutter cleaning and snow removal across 15 towns in Hartford and Litchfield counties. Prefer one plan for the whole year? Ask about [Four-Season Care](/services.html#care).
'''),
dict(
 slug='how-often-to-mow-lawn-connecticut', tag='Lawn & Turf Care', svc='mow',
 img='backyard-mower.jpg', alt='Zero-turn mower on a freshly striped backyard lawn, seen from the deck',
 title='How Often Should You Mow in a Connecticut Summer?',
 seo='How Often to Mow Your Lawn in Connecticut (and How High)',
 desc='Weekly or every two weeks? How often to mow a CT lawn, the right height for summer, and why cutting too short invites weeds and brown spots.',
 body='''
It's the question we hear most every spring: "Do I need weekly mowing, or is every two weeks enough?" The honest answer is that your grass decides, not the calendar. Here's how to tell.

## The one rule that matters: the one-third rule

Turf experts at UMass and Cornell agree on one guideline: **never cut off more than one-third of the grass blade at a time.** Cut more than that and the grass goes into shock. It browns, thins out and leaves room for weeds.

So if you want your lawn at 3 inches, mow before it reaches about 4.5 inches.

## Weekly vs. every two weeks

Connecticut lawns are cool-season grasses: bluegrass, fescue and ryegrass. They grow fastest in spring and fall and slow down in summer heat.

| Time of year | Typical growth | Mowing that usually fits |
| --- | --- | --- |
| Late April to June | Fast | Weekly |
| July to mid-August | Slower in heat and dry spells | Every 1 to 2 weeks |
| September to October | Fast again | Weekly |

A watered or fertilized lawn grows faster and usually needs weekly mowing all season. Every-two-week mowing works best for lawns that grow slower or owners who don't mind a little extra height between cuts.

## Mow higher in summer

Taller grass shades the soil, holds moisture and grows deeper roots. That's exactly what a lawn needs to get through a hot, dry Connecticut July. Most cool-season lawns do best at around 3 to 3.5 inches. Cornell's guidance points to mowers set as high as about 3.5 inches.

## Three more habits for a better-looking lawn

1. **Leave the clippings.** Short clippings break down and return nutrients to the soil, as long as you're following the one-third rule.
2. **Keep blades sharp.** Dull blades tear grass, leaving brown, ragged tips.
3. **Change direction.** Alternating your mowing pattern keeps grass standing upright, and it's how you get those clean stripes.

## Mowing in the Farmington Valley and Litchfield Hills

Hafele Landscaping & Snow Removal offers weekly and every-two-week [lawn and turf care](/services.html#mowing) across Burlington, Avon, Farmington, Canton, Torrington and 10 more towns. There's no day to pick: your property joins our standing route, and we finish every cut with crisp edges and stripes.
'''),
dict(
 slug='hydroseeding-vs-seed-vs-sod-connecticut', tag='Lawn Renovation', svc='seed',
 img='hydroseeding.jpg', alt='Fresh green hydroseed mulch spread over a lawn',
 title='Hydroseeding vs. Seed vs. Sod: Which Is Right for Your Connecticut Lawn?',
 seo='Hydroseeding vs. Seed vs. Sod in Connecticut',
 desc='Starting a new lawn or fixing a bad one? How hydroseeding, regular seeding and sod compare for CT homes, and when each makes sense.',
 body='''
Whether you just built a house, finished a septic or drainage project, or you're tired of a lawn that's more weeds than grass, you have three ways to start over. Each has its place.

## At a glance

| | Hydroseeding | Broadcast seeding | Sod |
| --- | --- | --- | --- |
| How it works | Seed, mulch and fertilizer sprayed on as a slurry | Dry seed spread over prepared soil | Rolls of grown grass laid down |
| Upfront cost | Middle | Lowest | Highest |
| Time to green | A few weeks | A few weeks, often patchier | Same day |
| Best for | Large areas and slopes | Small areas and thin spots | Instant results, high-traffic spots |
| Watering needs | Keep moist until established | Keep moist until established | Heavy at first, until rooted |

## Hydroseeding

Hydroseeding sprays a mix of seed, mulch and fertilizer onto prepared soil. The mulch holds moisture against the seed and protects it from washing away or being eaten by birds.

**Why people choose it:** even coverage on large areas, and it holds on **slopes and hills** far better than dry seed. In the hilly towns of the Farmington Valley and Litchfield Hills, that matters. It's also a strong choice after construction or excavation, when a big area of bare soil needs to be covered quickly.

## Broadcast seeding

Spreading dry seed is the simplest and least expensive option. It works well for **overseeding a thin lawn** or patching small bare spots. On large or sloped areas, seed can wash out or come in unevenly.

## Sod

Sod gives you a finished lawn the day it's installed, which is great for small, high-visibility areas or when you need results right away. It costs the most, and it has to be watered faithfully until it roots into the soil underneath.

## Timing matters most

Whatever you choose, the season matters. [UConn's Home & Garden Education Center](https://homegarden.cahnr.uconn.edu/?p=1682) names mid-August through mid-September as the best time to establish a lawn in Connecticut, when warm soil and cooler air help new grass take hold.

## Seeding and hydroseeding from Hafele

Hafele Landscaping & Snow Removal handles [seeding and hydroseeding](/services.html#seeding) for new lawns, thin lawns and full renovations across 15 towns in Hartford and Litchfield counties. Send photos of the area and we'll recommend the right approach for your property.
'''),
dict(
 slug='spring-yard-cleanup-connecticut', tag='Spring Cleanup', svc='maint',
 img='hillside-colonial.jpg', alt='Freshly striped hillside lawn in early spring, trees still bare',
 title='Spring Yard Cleanup Checklist for Connecticut Homeowners',
 seo='Spring Yard Cleanup Checklist for Connecticut Homes',
 desc='Winter leaves a mess. A step-by-step spring cleanup checklist for CT yards: debris, beds, plow damage, gutters and the first mow.',
 body='''
When the snow finally melts in Connecticut, it leaves behind a winter's worth of mess: matted leaves, broken branches, sand along the driveway and plow ruts in the lawn. A good spring cleanup gets your property ready for the growing season and keeps small problems from turning into summer ones.

Here's the checklist we follow for homes in Burlington, Avon, Farmington, Canton, Torrington and nearby towns.

## Wait for the right moment

Don't rush onto a soggy lawn. Walking or driving on saturated ground compacts the soil and leaves ruts. Start once the ground is firm enough that your footprints don't sink in.

## The checklist

[ ] **Clear leaves and debris.** Rake out matted leaves, sticks and anything the snow left behind. Matted patches can hide snow mold.
[ ] **Pick up storm damage.** Collect fallen branches, and note any hanging limbs that need a tree pro.
[ ] **Repair plow and salt damage.** Rake gravel and sand from the lawn's edge back onto the driveway, level ruts and note spots along walks where salt killed the grass.
[ ] **Clean out the beds.** Cut back last year's dead perennials, clear out leaves and edge the beds for a sharp line.
[ ] **Check the gutters.** Winter debris and ice can leave them clogged or pulled loose before the spring rains.
[ ] **Patch bare spots.** UConn notes spring is a good time to seed small bare spots; save full renovations for [late summer](/blog/when-to-overseed-lawn-connecticut/).
[ ] **Get the first mow right.** Start mowing once the grass is actively growing, and keep the mower high. Never cut more than a third of the blade at once. More in our post on [how often to mow](/blog/how-often-to-mow-lawn-connecticut/).
[ ] **Take photos.** Pictures of problem areas make it easy to get an accurate estimate for repairs or seeding.

## Let us handle it

A full spring cleanup can take a homeowner several weekends. Hafele Landscaping & Snow Removal does spring cleanups, bed care, seeding and gutter cleaning across 15 towns in Hartford and Litchfield counties. It's also included in [Four-Season Care](/services.html#care), our annual plan. Spring spots fill quickly, so booking in March is best.
'''),
]

def md(text):
    lines, out, ck = text.strip().split('\n'), [], []
    def flush():
        if ck:
            out.append('<ul class="checklist">' + ''.join('<li>' + markdown.markdown(c, extensions=[]).removeprefix('<p>').removesuffix('</p>') + '</li>' for c in ck) + '</ul>')
            ck.clear()
    buf = []
    for ln in lines:
        if ln.startswith('[ ] '):
            if buf: out.append(markdown.markdown('\n'.join(buf), extensions=['tables'])); buf = []
            ck.append(ln[4:])
        else:
            flush(); buf.append(ln)
    flush()
    if buf: out.append(markdown.markdown('\n'.join(buf), extensions=['tables']))
    h = '\n'.join(out)
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', h)
    return h

def head(title, desc, url, img, extra=''):
    e = html.escape
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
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
{extra}</head>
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
      <a class="dnav dnav-sec" href="/blog/" aria-current="page">Blog</a>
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

def foot(svc):
    q = f"/?service={svc}#book" if svc else "/#book"
    return f'''
<section class="cta">
  <div class="wrap cta-in">
    <h2 class="cta-title">Your Property, in Good Hands.</h2>
    <div class="cta-actions">
      <a class="btn btn-gold" href="{q}">Request an Estimate</a>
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
  <a class="mbar-book" href="{q}">Get an Estimate</a>
</div>

<script src="/script.js?v={VER}"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "6eabc4d03504421d9767bbcb174fd07f"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''

e = html.escape

# Where to anchor each photo when a slot crops it (default is the center).
POS = {'country-lot.jpg': '50% 12%', 'work-04.jpg': '50% 38%', 'work-02.jpg': '50% 25%', 'backyard-mower.jpg': '50% 30%'}
def pos(img):
    return f' style="object-position: {POS[img]}"' if img in POS else ''
os.makedirs(os.path.join(REPO, 'blog'), exist_ok=True)

for i, p in enumerate(POSTS):
    url = f'{SITE}/blog/{p["slug"]}/'
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['desc'],
          "image": f'{SITE}/assets/img/{p["img"]}', "datePublished": p.get("date", DATE), "dateModified": p.get("date", DATE), "mainEntityOfPage": url,
          "author": {"@type": "Organization", "name": "Hafele Landscaping & Snow Removal LLC", "url": SITE + '/'},
          "publisher": {"@type": "Organization", "name": "Hafele Landscaping & Snow Removal LLC", "logo": {"@type": "ImageObject", "url": f'{SITE}/assets/logo/lockup-green.png'}}}
    others = [q for q in POSTS if q is not p][:3]
    rel = ''.join(f'<a class="post-card post-card-sm" href="/blog/{q["slug"]}/"><span class="post-tag">{e(q["tag"])}</span><span class="post-card-title">{e(q["title"])}</span></a>' for q in others)
    page = head(p['seo'] + ' | Hafele', p['desc'], url, p['img'], '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n') + f'''
<article class="post">
  <header class="post-head">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/blog/">Blog</a><span aria-hidden="true">/</span><span>{e(p["tag"])}</span></nav>
      <h1 class="post-title">{e(p["title"])}</h1>
      <p class="post-dek">{e(p["desc"])}</p>
    </div>
  </header>
  <div class="wrap">
    <figure class="post-figure"><img src="/assets/img/{p["img"]}" alt="{e(p["alt"])}"{pos(p["img"])}></figure>
    <div class="prose">
{md(p["body"])}
      <p class="post-ask"><a class="btn btn-solid" href="/?service={p["svc"]}#book">Request an Estimate</a><span>Send a few photos and we’ll reply within 24 hours.</span></p>
    </div>
  </div>
  <section class="post-more">
    <div class="wrap">
      <p class="eyebrow">Keep Reading</p>
      <div class="post-grid post-grid-sm">{rel}</div>
    </div>
  </section>
</article>
''' + foot(p['svc'])
    d = os.path.join(REPO, 'blog', p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page)

cards = ''.join(f'''
      <a class="post-card" href="/blog/{p["slug"]}/">
        <span class="post-card-media"><img src="/assets/img/{p["img"]}" alt="" loading="lazy"{pos(p["img"])}></span>
        <span class="post-tag">{e(p["tag"])}</span>
        <span class="post-card-title">{e(p["title"])}</span>
        <span class="post-card-dek">{e(p["desc"])}</span>
        <span class="post-card-more">Read the post</span>
      </a>''' for p in POSTS)
idx = head('Lawn & Snow Advice for Connecticut Homes | Hafele Blog',
           'Practical lawn care, seeding, cleanup and snow removal advice for homeowners in Burlington, Avon, Farmington and across Hartford and Litchfield counties.',
           SITE + '/blog/', 'og.jpg') + f'''
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <p class="eyebrow eyebrow-light">Blog</p>
      <h1 class="page-title"><span class="phr">Lawn &amp; Snow Advice</span> <span class="phr">for Connecticut Homes.</span></h1>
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
''' + foot(None)
open(os.path.join(REPO, 'blog', 'index.html'), 'w').write(idx)
print('built', len(POSTS), 'posts')
