"""Build the myafrica.io one-page site (index.html) from the Dec 2026 client pack content."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL, PHONE, PHONE_TEL = "keith@myafrica.io", "+44 7780 553334", "+447780553334"
LINKEDIN = "https://www.linkedin.com/in/keith-h-388441a/"
BASED = "Oxford, UK · Kampala, Uganda"
PREVIEW = os.environ.get("PREVIEW") == "1"
SUG = ' <span class="sug">Suggested</span>' if PREVIEW else ""
AFRICA = open(os.path.join(HERE, "africa.d")).read().strip()


def ul(items):
    return '<ul class="sq">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def svc(rows):
    return '<table class="svc">' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"


def track(items):
    return '<div class="cols c3">' + "".join(f'<div class="rule"><h4>{a}</h4><p>{b}</p></div>' for a, b in items) + "</div>"


def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="n">{a}</div><div class="l">{b}</div></div>' for a, b in items) + "</div>"


def steps(items):
    return '<div class="steps">' + "".join(
        f'<div><div class="k">0{i+1}</div><h5>{a}</h5><p>{b}</p></div>' for i, (a, b) in enumerate(items)) + "</div>"


def section(id_, eyebrow, title, lede, body, cls=""):
    return f'''<section class="s {cls}" id="{id_}"><div class="wrap">
<div class="eyebrow">{eyebrow}</div>
<h2 class="title">{title}</h2>
<p class="lede">{lede}</p>
{body}
</div></section>'''


# ------------------------------------------------------------------ hero
hero_stats = [("20+", "years in sportsbook, casino, lottery, poker and payments"),
              ("18", "African countries where we have closed deals or operated"),
              ("12", "African markets licensed for clients"),
              ("8", "new African territories taken live")]
hero = f'''<header class="hero" id="top"><div class="wrap">
<svg class="af" viewBox="60 -10 530 590" aria-hidden="true"><path d="{AFRICA}" fill="none" stroke="#C99A1E" stroke-width="2.2" stroke-linejoin="round"/><path d="{AFRICA}" fill="#E7C35A" fill-opacity=".07"/></svg>
<div class="kicker">Online gaming &amp; payments · Africa and worldwide</div>
<h1>Licensed.<br>Launched.<br><span>Leading.</span></h1>
<p class="lede">Senior gaming leadership on demand. We get operators, lotteries and suppliers licensed, launched and growing across Africa, with an experienced C-level executive in the chair for as many days as you need.</p>
<div class="verts">SPORTSBOOK · CASINO · LOTTERIES · POKER · VIRTUALS · PAYMENTS · AFFILIATES</div>
<div class="ctas"><a class="btn" href="#contact">Book a free Africa Readiness Call</a><a class="btn ghost" href="#services">See what we do</a></div>
<a class="who" href="#about"><img src="img/keith.jpg" alt="Keith Hathaway" width="64" height="64"><span><b>Work directly with Keith Hathaway</b><small>Founder &amp; CEO · 20+ years in gaming · Kampala and Oxford</small></span></a>
<div class="hstats">{"".join(f'<div><div class="n">{a}</div><div class="l">{b}</div></div>' for a, b in hero_stats)}</div>
<div class="bar">{"<i></i>"*12}</div>
</div></header>'''

# ------------------------------------------------------------------ overview
pillars = [("1", "Licensing &amp; market entry", "From market assessment to licence in hand: local structure, regulator liaison, key-person approvals and local tax arrangements.", "#licensing"),
           ("2", "Fractional C-level operations", "A CEO, COO, MD or Commercial lead in the chair. Launches, turnarounds, restructures, crisis and change management.", "#leadership"),
           ("3", "Affiliation, acquisition &amp; marketing", "Fractional CMO or Head of Affiliates. Affiliate programmes, TV and media, SMS-led CRM and player rewards.", "#marketing"),
           ("4", "Lotteries, product &amp; payments", "Lottery and numbers-game launches, live TV draws, platform and payment integrations, and tipping and content products.", "#product")]
pil = '<div class="cols c4">' + "".join(
    f'<a class="rule" href="{h}"><h4><span class="pill-ix">{i}</span>{t}</h4><p>{d}</p><span class="more">MORE →</span></a>' for i, t, d, h in pillars) + "</div>"
who = ul(["<b>Operators entering Africa</b> from Europe, LatAm and beyond",
          "<b>African operators</b> scaling, relaunching or needing senior cover",
          "<b>Lotteries</b> launching, relaunching or moving online",
          "<b>Platform, game and payment suppliers</b> seeking African clients",
          "<b>Investors and acquirers</b> assessing or exiting African gaming businesses",
          "<b>Affiliates, media and tipping brands</b> building betting audiences"])
why = ul(["<b>Done it in-country.</b> Deals closed or operations run in 18 African countries, with a base in Kampala.",
          "<b>From licence to profit.</b> Law firms file licences. We file them, then launch and run the business.",
          "<b>A founder, not just an adviser.</b> We own and run our own ventures too, most recently BetMeisters, a sports and racing tipping platform.",
          "<b>European standards.</b> A career that began in UK, Danish and Maltese regulated markets.",
          "<b>Fast and flexible.</b> Start in weeks, at a fraction of a full-time C-level package."])
seats = ["CEO", "COO", "Managing Director", "Chief Commercial Officer", "Commercial Director", "CMO",
         "Chief Strategy Officer", "Operations Manager", "Head of Acquisition", "Head of Affiliates",
         "Project Director", "Non-executive Director"]
overview = section("services", "What we do", "Senior gaming leadership, by the day, across Africa",
    "Most gaming businesses entering or growing in Africa need four things in order: a licence, a launch, a growth engine and a product that players trust. MyAfrica provides all four through one experienced executive, part-time or for a fixed term, without the cost or the six-month search of a full-time hire.",
    f'''{pil}
<div class="cols c-main" style="margin-top:56px">
<div><h3 class="sub" style="margin-top:0">Who we work with</h3>{who}</div>
<div class="box"><h4>Why MyAfrica</h4>{why}</div></div>
<h3 class="sub">Seats we fill</h3><div class="tags">{"".join(f'<span class="tag">{s}</span>' for s in seats)}</div>''')

# ------------------------------------------------------------------ pillar 1
regions = [("EAST AFRICA", [("KE", "Kenya"), ("TZ", "Tanzania"), ("UG", "Uganda"), ("ET", "Ethiopia")]),
           ("WEST AFRICA", [("GH", "Ghana"), ("NG", "Nigeria"), ("CI", "Ivory Coast")]),
           ("SOUTHERN AFRICA", [("MZ", "Mozambique"), ("MW", "Malawi"), ("ZM", "Zambia")]),
           ("CENTRAL AFRICA", [("CD", "DR Congo"), ("CM", "Cameroon")])]
reg = '<div class="cols c4">' + "".join(
    f'<div class="region"><h6>{r}</h6>' + "".join(f'<div class="ctry"><span>{c}</span>{nm}</div>' for c, nm in cs) + "</div>"
    for r, cs in regions) + "</div>"
licensing = section("licensing", '<span class="pill-ix">1</span>Pillar one', "Get licensed and live in Africa's regulated markets",
    "We manage the whole route to market: which licence, which structure, which partners, and what it will really cost. Then we stay with you through launch.",
    f'''<h3 class="sub" style="margin-top:0">Licences secured for clients in 12 markets</h3>{reg}
<h3 class="sub">How it works</h3>{steps([("Assess", "Market, licence route, tax, costs and a go or no-go"), ("Structure", "Local entity, partners, banking and payments"), ("Apply", "Documents, key-person approvals, regulator liaison"), ("Award", "Licence granted, conditions mapped, tax agreed"), ("Launch", "Platform, payments, team and marketing to go-live")])}
<div class="cols c-main" style="margin-top:48px">
<div><h3 class="sub" style="margin-top:0">Services</h3>{svc([("Market-entry assessment", "One country: licence route, costs, tax, timeline and partners"), ("Multi-market strategy", "Three to five countries ranked, sequenced and budgeted"), ("Licence application management", "End to end, through to award"), ("Re-licensing", "Gap analysis and re-application under new laws"), ("Licence health check", "Conditions, reporting and renewal risk"), ("Supplier certification", "Software, platform and equipment licences for B2B"), ("Local tax arrangements", "Negotiation and representation on tax and regulatory issues")])}</div>
<div class="box"><h4>Working with local counsel</h4><p>Regulation across Africa moves quickly, with new gambling acts, licence fee changes and tax proposals in several major markets. We track it market by market and work alongside local counsel in every jurisdiction.</p><p>Not legal advice: every engagement starts with a current view of the market you are entering.</p></div></div>''', "cream")

# ------------------------------------------------------------------ pillar 2
leadership = section("leadership", '<span class="pill-ix">2</span>Pillar two', "A senior leader in the chair next month, not next year",
    "When a business needs a CEO, COO, Managing Director or commercial lead for a launch, a turnaround or a gap in the team, we put an experienced gaming executive in the seat: a few days a month, or full-time for a fixed term.",
    f'''<div class="cols c-main"><div><h3 class="sub" style="margin-top:0">Services</h3>{svc([("Fractional CEO, MD or COO", "Leadership of the business, accountable to your board"), ("Fractional CCO or Commercial Director", "Commercial strategy, partnerships, pricing and B2B deals"), ("Interim cover", "Full-time for 3 to 12 months while you hire"), ("Operational health check", "Two-week review of team, platform, payments, marketing and P&amp;L, with a 30-60-90 day plan"), ("Strategy sprint", "Three-year strategy, budget and board pack in 4 to 6 weeks"), ("Launch leadership", "A brand or market from platform to go-live"), ("Board reporting", "KPI dashboard, board pack and reporting rhythm")])}</div>
<div class="stack"><div class="box"><h4>Crisis response within 48 hours</h4><p>Regulator action, licence suspension, a payment provider pulling out, a sudden leadership exit or a public crisis. We step in fast, stabilise the business and hand back a plan.</p></div>
<div class="box" style="background:var(--cream2)"><h4>Change and restructure</h4><p>Organisation redesign, cost reduction and team restructures, done with the people as well as the spreadsheet. Previous work includes reshaping a 45-person department into a structure of 12 direct reports.</p></div></div></div>
<h3 class="sub" style="margin-top:56px">Track record</h3>{track([("BetYetu, Uganda", "General Manager for the sportsbook launch, reporting to the Group CEO: platform and product integrations, and hiring the full Kampala team."), ("National Lottery, Ghana", "Planned the online launch as Moja Group CMO, then was retained by the contract holder to run it as MyAfrica's first client."), ("Pan-African leadership", "Managing Director in Kenya, Operations Director in Nigeria, CCO across East Africa, and consultant CEO, COO and Commercial Director roles.")])}
{stats([("48 hrs", "to step in when a crisis hits"), ("7-figure", "USD budgets owned, with weekly board reporting"), ("45 → 12", "direct reports after a department restructure")])}''')

# ------------------------------------------------------------------ pillar 3
marketing = section("marketing", '<span class="pill-ix">3</span>Pillar three', "Players at a cost that works, and a team that knows how to find them",
    "Our background began in affiliates and acquisition in the UK, Scandinavia and Malta, and grew into running marketing across ten African markets with seven-figure budgets. We bring both playbooks to your business.",
    f'''<div class="cols c-main"><div><h3 class="sub" style="margin-top:0">Services</h3>{svc([("Fractional CMO or Head of Affiliates", "Running the marketing or affiliate function"), ("Acquisition audit", "Channels, CPA, player value, affiliate deals, CRM and spend, with prioritised fixes"), ("Affiliate programme build", "Commission model, terms, tracking platform and the first 20 to 50 partners"), ("Go-to-market plan", "Brand, localisation, media plan and ad-rule compliance per market"), ("CRM and rewards", "Player rewards, loyalty, and SMS and USSD-led player journeys"), ("TV and media", "Multilingual campaigns, sponsorships and broadcaster deals"), ("For affiliates (B2B)", "Operator introductions and deal negotiation in Africa")])}</div>
<div class="box"><h4>Africa is different</h4>{ul(["<b>Mobile money first.</b> Deposits and withdrawals run on mobile wallets, so payments shape the product and the promotions.", "<b>SMS, not email.</b> CRM runs on SMS and USSD, often to feature phones.", "<b>TV and radio still lead.</b> Live jackpot shows and local-language commercials build trust fast.", "<b>Local advertising rules.</b> Every market has its own approvals and restrictions.", "<b>Affiliates are early.</b> Programmes built now set the terms for the next decade."])}</div></div>
<h3 class="sub" style="margin-top:56px">Track record</h3>{track([("Tivoli, Malta &amp; Denmark", "Head of Affiliates, Acquisition &amp; Marketing. Team grown from 3 to 18 and a seven-figure profit in the final year, reporting to the board."), ("Oxygen8 &amp; Moja Group", "Marketing across 10 African markets and eight launches, with rewards programmes, award-winning TV and live jackpot shows."), ("Redbet &amp; independent", "UK Country Manager, team grown from 1 to 7. Affiliate and acquisition consulting for BoyleSports, VIP Stakes, Betfred and others.")])}
{stats([("3 → 18", "affiliate and acquisition team built at Tivoli"), ("10", "African markets run from one marketing function"), ("Mid–high 7", "figure USD marketing budgets managed")])}''', "cream")

# ------------------------------------------------------------------ pillar 4
product = section("product", '<span class="pill-ix">4</span>Pillar four', "Products players trust, on rails that pay them out",
    "Licences and marketing bring players in. The product, the draw and the payment journey decide whether they stay. We have launched lottery products with live TV, built rewards programmes, integrated platforms and mobile money, and founded and run our own sports tipping platform.",
    f'''<div class="cols c-main"><div><h3 class="sub" style="margin-top:0">Services</h3>{svc([("Lottery and numbers-game launches", "National, state and private lotteries online: games, draws, retail-to-mobile and partners"), ("Broadcast draws and TV shows", "Live jackpot and draw shows with broadcasters, production houses and presenters"), ("Platform and vendor selection", "Running the RFP for sportsbook, casino or lottery platforms, games and data"), ("Payments and mobile money", "Choosing and integrating payment providers and mobile wallets, market by market"), ("Integration management", "Platform, product and payment integrations run to plan, through to go-live"), ("Tipping and content products", "Sports tips, analysis and tracked results for operators, media and affiliates"), ("Subscriptions and loyalty", "Subscription launches, rewards programmes and VIP schemes"), ("Product localisation", "Local games, virtuals, jackpots, and USSD and feature-phone journeys")])}</div>
<div class="stack"><div class="box dark"><h4>Our own business: BetMeisters</h4><p>BetMeisters is a sports and racing tipping platform that Keith founded and owns, launched in October 2026, with specialist analysis and publicly tracked results. He leads its product, brand and subscription launch, and set its standards for tip selection, staking and reporting.</p><p style="color:#9AA4B8">Clients get the same discipline: open numbers and a product built to be trusted.</p></div>
<div class="box"><h4>On air, not just online</h4><p>A live television production credit and national TV jackpot shows in four countries. In Africa, a draw players can watch is still the fastest way to earn their trust.</p></div></div></div>
<h3 class="sub" style="margin-top:56px">Track record</h3>{track([("National Lottery, Ghana", "Planned the online National Lottery launch with a weekly 30-minute live TV show, then ran the launch for the contract holder."), ("Moja Group", "National TV jackpot shows in Tanzania, Uganda, Ghana and Kenya, built with local media and production partners."), ("Oxygen8 &amp; MyAfrica", "A player rewards programme from concept to launch, and platform and payment integrations led for clients.")])}''')

# ------------------------------------------------------------------ recruitment & B2B
rec = [("Executive search", "CEO, COO, MD, country manager and other senior hires, found through twenty years of gaming contacts across Africa and Europe", "20% of first-year salary"),
       ("Specialist hires", "Heads of marketing, CRM, trading, payments and compliance", "15% of first-year salary" + SUG),
       ("Launch team build", "A full in-country team for a new market, up to 10 roles, hired and onboarded", "from $20,000" + SUG),
       ("Seat, then hire", "Keith in the seat as fractional leader while we recruit your permanent hire, then a clean handover", "retainer + 15% on hire" + SUG)]
b2b = [("Africa readiness review", "Is your product ready for African operators? Payments, mobile money, USSD and feature phones, low-bandwidth, local languages, certification and pricing", "$6,000" + SUG),
       ("Operator introductions", "A target list and warm introductions to operators and lotteries across East, West, Central and Southern Africa, over three months", "from $12,000 + success fee" + SUG),
       ("Integration management", "Your platform, games, data or payments product integrated with an African operator, run to plan through to go-live", "from $15,000 per integration" + SUG),
       ("Certification and local compliance", "Supplier licences and testing requirements, market by market", "from $7,500 per market" + SUG)]
def offer(rows):
    return '<div class="offers">' + "".join(f'<div class="offer"><h4>{a}</h4><div class="op">{c}</div><p>{b}</p></div>' for a, b, c in rows) + "</div>"
recruitment = section("recruitment", "Recruitment &amp; B2B integration", "The right people, and the right partners",
    "Keith can come in as a fractional leader, but some businesses need a permanent team, and some have a product that needs a way into Africa. We do both.",
    f'''<div class="cols c2" style="gap:44px">
<div><h3 class="sub" style="margin-top:0">Recruitment</h3><p class="intro">Senior and specialist gaming hires for operators, lotteries and suppliers in Africa, from a single country manager to a full launch team.</p>{offer(rec)}</div>
<div><h3 class="sub" style="margin-top:0">B2B integration</h3><p class="intro">Got a B2B product ready for Africa: a platform, games, data, payments or a tipping and content product? We get it in front of the right operators and integrated.</p>{offer(b2b)}</div></div>''')

# ------------------------------------------------------------------ specialist
items = [("Commercial due diligence", "For investors and acquirers: licence validity, market position, team, tax exposure and red flags."),
         ("Exit readiness &amp; M&amp;A", "Preparing an operator for sale, finding buyers, and the first 100 days after a deal, drawing on client acquisitions and exits successfully completed."),
         ("Board &amp; advisory seats", "Non-executive director and advisory board roles for operators, suppliers and start-ups."),
         ("Founder &amp; start-up support", "For founders launching a betting, tipping or payments venture: proposition, brand, launch plan and investor pack."),
         ("Affiliate sites &amp; domains", "Affiliate site builds, plus a portfolio of 33 gaming domains available for development partnerships or sale."),
         ("Responsible gambling &amp; compliance", "AML, KYC and player-protection frameworks for new regulations, with specialist partners."),
         ("Training &amp; workshops", "Operating in Africa for European teams, affiliate academies and leadership workshops."),
         ("Market intelligence", "Regulatory briefings and bespoke reports on African gaming markets.")]
specialist = section("specialist", "Beyond the four pillars", "Specialist support for operators, suppliers, investors and founders",
    "Each of these can be bought on its own or added to a fractional engagement.",
    '<div class="cols c2" style="gap:32px 44px">' + "".join(f'<div class="rule"><h4>{a}</h4><p>{b}</p></div>' for a, b in items) + "</div>", "cream")

# ------------------------------------------------------------------ fees
ret = [("Advisor", "2 days a month", "$3,500 / mo"), ("Fractional Core", "4 days a month", "$6,500 / mo"),
       ("Fractional Plus", "8 days a month", "$12,000 / mo"), ("Interim", "Full-time", "$22,000 / mo"), ("Ad hoc", "Per day", "$1,800")]
proj = [("Market-entry assessment, one country", "$7,500"), ("Licence application management*", "$15,000"),
        ("Operational health check", "$9,000"), ("Strategy sprint", "$15,000"), ("Acquisition audit", "$6,000"),
        ("Affiliate programme build", "$15,000"), ("Lottery or product launch plan", "$12,000"),
        ("Commercial due diligence", "$10,000")]
pk = [("Africa Entry Pack", "Market assessment, licence application and three months of launch leadership.", "from $55,000"),
      ("Seat on Demand", "A fractional CEO, COO, MD or CMO in your business, four or eight days a month.", "from $6,500<small> / mo</small>"),
      ("Acquisition Engine", "Acquisition audit, affiliate programme build and three months of fractional leadership.", "from $38,000"),
      ("Lottery Launch", "Launch plan, platform and payments selection, broadcast draw set-up and launch leadership.", "on application")]
fees = section("fees", "Engagement models &amp; fees", "Three ways to work with us",
    "Every engagement is scoped and quoted after a first call. These are our starting prices.",
    f'''<div class="cols c3">
<div class="rule"><h4>Fractional retainer</h4><p>An executive in a set seat for a fixed number of days a month. Three-month minimum, then monthly.</p></div>
<div class="rule"><h4>Fixed-fee project</h4><p>A defined outcome, such as an assessment, a licence or a programme build, at an agreed price.</p></div>
<div class="rule"><h4>Interim</h4><p>Full-time cover in a vacant CEO, COO or MD seat for 3 to 12 months.</p></div></div>
<div class="cols c2" style="gap:56px;margin-top:56px">
<div><h3 class="sub" style="margin-top:0">Retainers</h3><table class="pt"><tr><th>PACKAGE</th><th>TIME</th><th class="r">FROM (USD)</th></tr>{"".join(f'<tr><td>{a}</td><td>{b}</td><td class="r">{c}</td></tr>' for a, b, c in ret)}</table></div>
<div><h3 class="sub" style="margin-top:0">Selected projects</h3><table class="pt"><tr><th>PROJECT</th><th class="r">FROM (USD)</th></tr>{"".join(f'<tr><td>{a}</td><td class="r">{b}</td></tr>' for a, b in proj)}</table></div></div>
<div class="cols c2" style="gap:56px;margin-top:56px">
<div><h3 class="sub" style="margin-top:0">Recruitment</h3><table class="pt"><tr><th>SERVICE</th><th class="r">FROM (USD)</th></tr>{"".join(f'<tr><td>{a}</td><td class="r">{c}</td></tr>' for a, b, c in rec)}</table></div>
<div><h3 class="sub" style="margin-top:0">B2B integration</h3><table class="pt"><tr><th>SERVICE</th><th class="r">FROM (USD)</th></tr>{"".join(f'<tr><td>{a}</td><td class="r">{c}</td></tr>' for a, b, c in b2b)}</table></div></div>
<h3 class="sub" style="margin-top:56px">Packages</h3>
<div class="cols c4" style="gap:18px">{"".join(f'<div class="pkg"><h4>{a}</h4><p>{b}</p><div class="pr">{c}</div></div>' for a, b, c in pk)}</div>
<p class="small" style="margin-top:18px">Fees exclude VAT, travel, government licence fees and local legal fees. *Per jurisdiction, plus a success fee on licence award.</p>
<h3 class="sub" style="margin-top:56px">How an engagement runs</h3>{steps([("First call", "45 minutes, free: your markets, goals and timeline"), ("Scope", "We agree the seat, the outcome and the days needed"), ("Proposal", "A fixed fee or retainer, in writing, within a week"), ("Start", "Typically within two to four weeks"), ("Review", "Monthly check-ins, with a clean handover at the end")])}''')

# ------------------------------------------------------------------ experience
rows = [("2026 – today", "<b>Founder &amp; owner, BetMeisters.</b> His own sports and racing tipping platform with specialist analysis and publicly tracked results. Leads product, brand and the subscription launch."),
        ("2019 – today", "<b>Founder &amp; CEO, MyAfrica</b> (founded as African Gambling Elite). Fractional CEO, COO, CMO, CCO, Commercial Director and MD roles; licences in 12 African markets; platform and payment integrations; local tax arrangements; client acquisitions and exits successfully completed."),
        ("2018 – 2019", "<b>Chief Marketing Officer, Moja Group.</b> Group marketing across Tanzania, Uganda, Ghana and Kenya. Two territories taken live, national TV jackpot shows, high seven-figure USD budget, weekly board reporting."),
        ("2018", "<b>General Manager, Operations, BetYetu Uganda.</b> Ran the sportsbook launch for the Group CEO, hired the Kampala team and oversaw an award-winning TV campaign."),
        ("2017 – 2018", "<b>Head of Marketing, Oxygen8 Group.</b> Ten African markets, six launches, player rewards, multilingual TV and SMS-led CRM. Mid seven-figure USD budget; department restructured from 45 to 12 direct reports."),
        ("2013, 2016 – 17", "<b>Independent consultant.</b> Affiliate and acquisition work for FairPlayBets, Europe Entertainment, VIP Stakes, BoyleSports, BetBright, Betfred and others."),
        ("2014 – 2016", "<b>Head of Affiliates, Acquisition &amp; Marketing, Tivoli.</b> Malta and Denmark. Team from 3 to 18, seven-figure profit, reported to the board."),
        ("2010 – 2012", "<b>Country Manager &amp; Affiliate Manager, Redbet UK.</b> Casino, sportsbook and Whitebet launches; Hey Poker integration; team from 1 to 7."),
        ("2004 – today", "<b>Ventures.</b> Founder of Geeky Gambling (affiliate business, 33-domain portfolio) and former shareholder in Rockpokeronline, a UK poker community running live tours.")]
roles = ul(["Project Manager, National Lottery · Accra", "Managing Director · Nairobi", "Operations Director · Lagos",
            "Chief Commercial Officer · East Africa", "Head of Affiliates · FairPlayBets, Europe Entertainment",
            "Head of Acquisition · VIP Stakes", "Affiliate Management Consultant · BoyleSports"])
brands = ["Moja Group", "Oxygen8", "BetYetu", "Tivoli", "Redbet", "BoyleSports", "Betfred", "BetBright",
          "FairPlayBets", "VIP Stakes", "Europe Entertainment", "Seanie Mac"]
experience = section("about", "Keith Hathaway · Founder &amp; CEO", "Twenty years in gaming, from affiliate desks to the boardroom",
    "Keith has worked across every major vertical: sports betting, casino, lotteries, poker, virtual games and payments. His career has followed African gaming's move from retail shops to mobile-first online platforms.",
    f'''<div class="bio"><img src="img/keith.jpg" alt="Keith Hathaway" width="300" height="300"><div><p>Every MyAfrica engagement is led by Keith himself, not handed to a junior team. He has lived and worked in Africa since 2017, based between Kampala and Oxford, and before that built his career in the UK, Denmark and Malta.</p><p>He founded MyAfrica in 2019 (as African Gambling Elite) and in 2026 launched his own sports and racing tipping platform, BetMeisters.</p><p><a href="{LINKEDIN}" target="_blank" rel="noopener">Keith on LinkedIn →</a></p></div></div>
<table class="tl">{"".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)}</table>
<div class="cols c2" style="margin-top:48px;gap:44px">
<div><h3 class="sub" style="margin-top:0">Consulting roles</h3>{roles}</div>
<div><h3 class="sub" style="margin-top:0">Brands worked with</h3><div class="tags">{"".join(f'<span class="tag">{b}</span>' for b in brands)}</div>
<h3 class="sub">Markets</h3><p style="font-size:16px;color:var(--navy2)">Lived and worked in nine countries, closed deals or operated in 18 across Africa, and attended industry events in more than 30, including the UK, Ireland, Denmark, Malta, Austria and Latvia. Holds a live television production credit.</p></div></div>''', "cream")

# ------------------------------------------------------------------ contact
contact = f'''<section class="contact" id="contact"><div class="wrap">
<div class="kicker">Talk to Keith</div>
<h2>Start with a free<br><span>Africa Readiness Call</span></h2>
<p class="lede">45 minutes on your markets, licence routes, timeline and budget. No obligation. Tell us the problem, and we'll tell you honestly whether we're the right people to solve it, and if not, who is.</p>
<div class="cards">
<a class="card" href="mailto:{EMAIL}?subject=Africa%20Readiness%20Call"><span>Email</span><div>{EMAIL}</div></a>
<a class="card" href="tel:{PHONE_TEL}"><span>Phone</span><div>{PHONE}</div></a>
<a class="card" href="{LINKEDIN}" target="_blank" rel="noopener"><span>LinkedIn</span><div>Keith Hathaway</div></a>
<div class="card"><span>Based</span><div>{BASED}</div></div>
</div>
<p style="margin-top:36px"><a class="btn" href="mailto:{EMAIL}?subject=Africa%20Readiness%20Call">Email Keith to book a call</a></p>
</div></section>'''

nav = '''<nav class="nav"><div class="wrap">
<a class="logo" href="#top"><img src="img/logo.svg" alt="MyAfrica" width="158" height="40"></a>
<ul><li><a href="#services">Services</a></li><li><a href="#licensing">Licensing</a></li><li><a href="#leadership">Leadership</a></li><li><a href="#marketing">Marketing</a></li><li><a href="#product">Product</a></li><li><a href="#recruitment">Recruitment</a></li><li><a href="#fees">Fees</a></li><li><a href="#about">About</a></li></ul>
<a class="btn" href="#contact">Contact</a>
</div></nav>'''

footer = f'''<footer><div class="wrap"><div class="fl"><img src="img/logo-dark.svg" alt="MyAfrica" width="110" height="28"> Fractional gaming &amp; payments leadership</div><div>{EMAIL} · {PHONE} · {BASED}</div></div></footer>'''

DESC = "Fractional gaming and payments leadership across Africa: licensing and market entry, fractional CEO, COO and CMO roles, affiliates and acquisition, lotteries and payments."
html = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MyAfrica · Fractional gaming leadership across Africa</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://myafrica.io/">
<meta property="og:url" content="https://myafrica.io/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MyAfrica">
<meta property="og:title" content="MyAfrica · Licensed. Launched. Leading.">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://myafrica.io/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#13213A">
<link rel="preload" href="fonts/bricolage-grotesque-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head><body>
{nav}
{hero}
{overview}
{licensing}
{leadership}
{marketing}
{product}
{recruitment}
{specialist}
{fees}
{experience}
{contact}
{footer}
<script>
document.addEventListener('click',e=>{{const a=e.target.closest('a[href^="#"]');if(!a)return;e.preventDefault();const id=a.getAttribute('href').slice(1);const t=id==='top'?null:document.getElementById(id);if(t)t.scrollIntoView({{behavior:'smooth'}});else window.scrollTo({{top:0,behavior:'smooth'}});}});
if(location.hash){{const t=document.getElementById(location.hash.slice(1));history.replaceState(null,'',location.pathname);if(t)addEventListener('load',()=>t.scrollIntoView());}}
</script>
</body></html>
'''
open(os.path.join(HERE, "index.html"), "w").write(html)
print(len(html))
