def n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


K = "— Kevin Paffrath"
WHO = "Kevin Paffrath"

META = {
    "title": "The UNTHINKABLE is About to Happen to Stocks (Emergency Update)",
    "channel": "Meet Kevin",
    "speakers": "Kevin Paffrath",
    "date": "2026-12-11",
    "video_url": "https://youtu.be/DLXD36Rx5tw",
    "thread_line": "6 threads · Nscale's cash crunch, its books, Nvidia's financing web, catalyst pile-up, speed bump vs recession, Warsh and positioning",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "AI cloud builder **Nscale** is reportedly seeking urgent capital, including selling its 8 GW West Virginia campus built for Anthropic.",
    "The $45B Anthropic deal at that site is 40% of Nscale's backlog, with a financing deadline in February and a $35B IPO already delayed.",
    "Paffrath's read of the filing: $33M revenue, a $169.8M operating loss, **material weaknesses** in controls, and shares handed to Nvidia for guarantees.",
    "Nvidia's web of investments and guarantees means one stalled deal can stall others, in a way that reminds him of **2008**.",
    "His call: a big **speed bump**, not a recession, because the labor market is not flashing red.",
    "He keeps equities under 5% of exposure after calling summer valuations too high, and says valuations are now getting juicy.",
]

THEMES = [
    {
        "id": "nscale-crunch",
        "tags": ["ai-infra", "finance"],
        "color": "red",
        "badge": "Red flag",
        "status": "REPORTED DEC 2026 — FINANCING DEADLINE FEBRUARY",
        "title": "Nscale's scramble for cash puts a $45B Anthropic site at risk",
        "lead": "The Financial Times reports Nscale's board is discussing urgent ways to raise capital, and Paffrath calls it a possible first crack in the Bank of Nvidia.",
        "bullets": [
            "Options include bridge financing, a bailout from Nvidia, or selling the 8 GW West Virginia campus it was building for Anthropic.",
            "The **$45B** Anthropic deal at that one site is **40%** of Nscale's backlog; without full financing by February it may have to hand the project to someone else.",
            "He estimates about $13-18B of the $45B would go to Nvidia GPUs, the rest to land, power, shell and racks.",
            "With money velocity he puts the lost spending at around $200B of trickle-down: fiber, construction, HVAC, electrical and Nvidia payrolls.",
            "The planned **$35B** IPO has already been delayed.",
        ],
        "quote": {"text": "we're flying this plane and all of a sudden Oh, the engine just stopped. We're still kind of gliding, but we're starting to lose altitude", "cite": K},
        "watch": None,
        "names": [
            n("Nscale", "AI cloud builder seeking urgent capital; he doubts it is fit to list.", "NEGATIVE VIEW", "High"),
            n("Anthropic", "Customer for the $45B site that Nscale cannot yet finance."),
        ],
    },
    {
        "id": "nscale-books",
        "tags": ["finance", "ai-infra"],
        "color": "red",
        "badge": "Red flag",
        "status": "FROM NSCALE'S IPO FILING",
        "title": "Weak controls, big stock comp and shares traded for Nvidia guarantees",
        "lead": "Nscale's own filing shows a company losing heavily, disclosing material weaknesses and paying Nvidia in stock to guarantee its obligations.",
        "bullets": [
            "2025: $33M revenue against $45.6M cost of revenue before depreciation, further costs of $19.9M and $97.1M, and an **operating loss of $169.8M**, about $130M adding back $40.2M depreciation.",
            "SG&A was $97M, of which $47.9M was stock comp; he cites a $761M loss and negative $2B cash flow.",
            "The filing discloses a **material weakness** in internal control over financial reporting: gaps in documentation, IT controls and accounting staff.",
            "Under a warrant agreement Nvidia can acquire 9.47M shares in exchange for guaranteeing **$860M** of data-center obligations.",
            "CEO awards of $350M are proposed for taking the company public.",
            "Background: spun off from a Bitcoin miner that raised $110M for US mining capacity, then launched its AI cloud in Norway in 2023; he sees crypto-mining-era accounting habits in many such firms.",
        ],
        "quote": {"text": "This guy deserves to go bankrupt. This doesn't mean the entire AI bubble is over, in my opinion.", "cite": K},
        "watch": "He says he doesn't think the accounts are PCAOB audited; that is his guess.",
        "names": [n("Nvidia (NVDA)", "Takes Nscale warrants in return for guarantees; he warns the stake loses value if Nscale loses the deal.", "UNCERTAIN", "Low")],
    },
    {
        "id": "nvidia-web",
        "tags": ["ai-infra", "semis", "finance"],
        "color": "amber",
        "badge": "Contagion risk",
        "status": "VENDOR FINANCING WEB",
        "title": "Nvidia's financing web can turn one stalled deal into many",
        "lead": "Investments and guarantees link Nvidia to much of the AI buildout, so a slowdown in one place spreads through the rest.",
        "bullets": [
            "He lists a $105B guarantee tied to the OpenAI data-center facility and $125B toward a $500B deal with Brookfield, Apollo, BlackRock, Blackstone, Goldman Sachs and KKR.",
            "Also a **$20B** Groq license, money into Intel, and Intel and Nvidia money reaching Poolside, Safe Superintelligence, xAI, Anthropic and OpenAI.",
            "The Financial Times profiled Greg Brockman as OpenAI's leader in waiting; **talk of replacing Sam Altman** comes amid $45B of burn, stalling revenue and trouble closing a year-end raise.",
            "He recalls Jensen Huang saying the latest OpenAI investment would be the last because they want it to go public.",
            "Nvidia's 10-Q came through clean with no material weaknesses, and Broadcom slightly beat.",
        ],
        "quote": {"text": "One deal stalls, starts ricocheting and stalling other deals.", "cite": K},
        "watch": None,
        "names": [
            n("OpenAI", "Reportedly weighing a replacement CEO while struggling to close fundraising."),
            n("Groq", "Subject of a $20B Nvidia license."),
            n("Intel (INTC)", "Receives and passes on money in the same web."),
            n("Broadcom (AVGO)", "Slightly beat on earnings."),
            n("Brookfield, Apollo, BlackRock, Blackstone, Goldman Sachs, KKR", "Partners in the $500B financing deal he cites."),
        ],
    },
    {
        "id": "catalysts",
        "tags": ["ai-infra", "policy", "finance"],
        "color": "amber",
        "badge": "Headwinds",
        "status": "BAD NEWS STACKING UP",
        "title": "Debt, politics, export controls and GPU inventory all turn at once",
        "lead": "Each clear catalyst is followed by another, and together they make lenders unwilling to finance the buildout.",
        "bullets": [
            "Rates: no Iran deal turned the Fed hawkish, and he cites potentially **five total hikes** to nearly 5%.",
            "Capital: Meta, Anthropic, SpaceX and Google are all trying to raise money; he reads Elon Musk saying that if Meta struggles to borrow, weaker names have little hope.",
            "Politics: Democrats and now Republican Josh Hawley float data-center moratoriums; the New York Times says nitrogen dioxide downwind of SpaceX's Colossus 2 turbines runs at **19 times** the permitted rate.",
            "Chips: Jensen Huang's closed House Intelligence hearing drew a negative readout, and Todd Blanche described a **$2.5B** scheme diverting Nvidia-powered servers to China; Blue Owl is left holding Southeast Asia data centers.",
            "RTX 5090s he usually sees at $7,400-7,800 let him put nine in his Amazon cart at **$6,999.99**, the lowest since about August and a first sign of inventory building.",
            "The dead Tesla-SpaceX merger is a negative catalyst for the Nasdaq 100, and a **bank-stock bear market** alert landed as he recorded.",
        ],
        "quote": None,
        "watch": "He says the turbine story does not hit Bloom Energy, whose cells convert gas chemically and emit virtually no nitrous oxide.",
        "names": [
            n("SpaceX", "Memphis turbines under New York Times scrutiny.", "UNCERTAIN", "Low"),
            n("Bloom Energy (BE)", "Not exposed to the turbine pollution story, in his view."),
            n("Meta (META)", "Strong free cash flow yet reportedly finding debt harder to raise."),
            n("Blue Owl (OWL)", "Holding Southeast Asia data centers that can no longer rent to China."),
        ],
    },
    {
        "id": "speed-bump",
        "tags": ["macro-rates", "ai-infra"],
        "color": "amber",
        "badge": "Contested",
        "status": "HIS BASE CASE: SPEED BUMP, NOT RECESSION",
        "title": "A 2008-style payment freeze, but without a recession signal yet",
        "lead": "He expects the buildout to stall until richer capital restarts it, because the labor market is not firing red flags.",
        "bullets": [
            "2008 pattern: master-planned communities ran on **progress payments**; when a lender or investor failed, builders could not make payroll, yet the projects were eventually finished by patient capital.",
            "Second derivative: earnings going 100 to 150 to 195 still rise, but growth slows from **50%** to **30%**, which leaves investors unsure what EPS to value.",
            "Options, leveraged ETFs, perpetuals, margin and hedge-fund debt create real liquidation potential.",
            "A recession bottoms when the Fed U-turns and prints; a speed bump bottoms when Buffett-like buyers deploy cash and finish the data centers.",
            "No red flags: weeks-unemployed data looks good, about **20,000 jobs a week** per ADP, with ISM, S&P and JOLTS agreeing.",
            "Greed, margin and weak risk control are being shaken out; Situational Awareness is not wrong that AI is transformational, only on how it positioned.",
        ],
        "quote": {"text": "I actually don't think we're going into a recession.", "cite": K},
        "watch": None,
        "names": None,
    },
    {
        "id": "warsh-positioning",
        "tags": ["macro-rates", "career"],
        "color": "gray",
        "badge": "Positioning",
        "status": "LOW DEBT, MOSTLY CASH AND REAL ESTATE",
        "title": "Don't count on Warsh; stay unlevered and get good at AI",
        "lead": "He sees Fed chair Kevin Warsh as slow to rescue a downturn, and his defense is no debt, cash and AI skill.",
        "bullets": [
            "Warsh wanted to hike into 2008, focuses on the digit left of the decimal and now wants a four-week average of jobless claims; Paffrath calls it lag data squared.",
            "That is why he has been **bearish gold**.",
            "He puts the total at about 100 million of cash in real estate, with equity exposure under **5%** because summer valuations were too high.",
            "With near-zero debt, a recession would let him lever $100M into $300M once rates go to zero; he also wants a software business on top of the real estate.",
            "Pay off house, car and margin, then be the most AI-capable person at work in any job, or someone else takes your place.",
        ],
        "quote": {"text": "all year long, my mindset has been no debt, no debt, no debt.", "cite": K},
        "watch": "His own company, House Hack, is private and real-estate backed, so a downturn thesis that rewards its balance sheet is also his business pitch.",
        "names": [n("Gold", "Bearish, since he expects a Warsh Fed to be slow to ease.", "NEGATIVE VIEW", "Medium")],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Markets", "title": "Watch whether Nscale gets its Anthropic site financed by February, and who takes it if not."},
    {"icon": "\U0001F3AF", "tag": "AI infra", "title": "Check vendor-guarantee exposure before owning anything that depends on Nvidia money."},
    {"icon": "\U0001F3AF", "tag": "Macro", "title": "Treat the labor market as the recession trigger to monitor, not the AI headlines."},
    {"icon": "\U0001F3AF", "tag": "Risk", "title": "Cut debt and margin, and hold cash to buy distressed assets."},
    {"icon": "\U0001F3AF", "tag": "Careers", "title": "Use AI daily until you are the most capable person with it where you work."},
]

HOT_TAKES = [
    {"take": "I actually don't think we're going into a recession.", "cite": K, "why": "headline macro call"},
    {"take": "He is an anti-money printer guy and he's a little bit tarded.", "cite": K, "why": "attack on the Fed chair"},
    {"take": "That's why I've been bearish gold.", "cite": K, "why": "named asset call"},
    {"take": "What it is is a sign that massive greed that built up over this summer", "cite": K, "why": "diagnosis"},
    {"take": "If you're not maximizing AI in every one of these verticals, somebody else is, and you're going to take the L.", "cite": K, "why": "career call"},
]

CLAIMS = [
    {"who": WHO, "claim": "Nscale must fully finance the West Virginia project or may have to hand it on.", "metric": "project financing", "target": "fully financed", "by": "2027-02", "condition": None, "entity": "Nscale"},
    {"who": WHO, "claim": "The US is not going into a recession; this is a speed bump awaiting a data-center restart.", "metric": "US recession", "target": "none", "by": None, "condition": "labor market stays firm", "entity": "United States"},
    {"who": WHO, "claim": "The Fed could hike five times in this cycle to nearly 5%.", "metric": "policy rate", "target": "nearly 5%", "by": None, "condition": None, "entity": "Federal Reserve"},
]

RELATIONS = [
    {"from": "Nvidia (NVDA)", "rel": "invests_in", "to": "Nscale", "note": "warrants over 9.47M shares for an $860M guarantee"},
    {"from": "Nscale", "rel": "supplies", "to": "Anthropic", "note": "building the $45B West Virginia site"},
    {"from": "Nvidia (NVDA)", "rel": "invests_in", "to": "OpenAI", "note": None},
]

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Second derivative", "def": "The change in the growth rate itself; earnings can keep rising while it turns negative."},
    {"term": "Material weakness", "def": "A disclosed flaw in internal controls that could let a significant accounting error through."},
    {"term": "Warrant", "def": "A right to acquire a company's shares on set terms."},
    {"term": "PCAOB audit", "def": "An audit to the US public-company auditing standard."},
]
