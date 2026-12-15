"""Per-video data: Bill Ackman on The Master Investor Podcast (2026-12-14)."""

META = {
    "title": "Bill Ackman: The Biggest Risk Facing Investors Has Changed",
    "channel": "The Master Investor Podcast with Wilfred Frost",
    "speakers": "Bill Ackman, Wilfred Frost",
    "date": "2026-12-14",
    "video_url": "https://www.youtube.com/watch?v=DDNt5vKpK9Y",
    "thread_line": "6 threads · index-driven volatility · AI disruption · Microsoft vs Nvidia · portfolio method · Netflix & Restaurant Brands · permanent capital",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Bill Ackman (Pershing Square, $33B across funds and Howard Hughes) says **AI-driven disruption** is now the biggest risk to a long-term holder, and it is 'all we talk about'.",
    "Indexation and leveraged short-term pod traders are shrinking the effective float and raising volatility, which he says is handing long-term buyers **great businesses at prices that make no sense**.",
    "Bought **Microsoft** on the 2026 pullback (~19x earnings); sees ~24x as fair and would trim near 32x. Passes on **Nvidia** because its margins and competitive position are too hard to predict.",
    "Portfolio is ~14 names chosen for predictability, valued on DCF with a 20%-a-year hurdle. Owns **Uber**, **Netflix**, Fannie Mae and Freddie Mac; likes Restaurant Brands; sold Hilton on price.",
    "Fed is the macro worry: more hikes could tip the US into recession. A small **cyber-risk hedge** is already on.",
    "Calls intelligence a commoditizing input; the human edge left is creativity. Thinks Anthropic leads but SpaceX is the most differentiated of the three big private names.",
    "Would buy Pershing Square (ticker PS) for the next decade; Howard Hughes is being built into a 'modern day Berkshire Hathaway'.",
    "Closing advice: health first, spend time on what you want to do, and maximize the finite time you have.",
]

THEMES = [
    {
        "id": "market-structure",
        "tags": ["macro-rates", "finance"],
        "color": "amber",
        "badge": "Contested",
        "status": "NASDAQ DOWN 15-16% FROM OCTOBER HIGH",
        "title": "Index funds and pod traders are making volatility the opportunity",
        "lead": "Indexation plus leveraged short-term traders mean more price swings, and he says that rewards anyone who can hold for more than a few months.",
        "bullets": [
            "Indexation shrinks the effective public float of companies, and pod-based multi-manager firms like Millennium and Citadel run highly leveraged, short-horizon books with little volatility tolerance.",
            "Nasdaq is down 15-16% from its October high; he ties it to fear the AI infrastructure trade will not be fully achieved: political shutdowns of some data centers and sharply higher cost of capital for neoclouds.",
            "Says the board mishandled Jensen Huang's dismissal at Nvidia; the shares are back near where they were before he returned.",
            "On the Fed, a quarter-point rise made sense but telegraphing more increases may be a mistake; financial conditions are tightening and equity and debt capital costs are up materially.",
            "He puts the S&P 500 at about 17x forward earnings, not 20x.",
            "Says some of the best businesses he owns trade materially below worth, more so than any time he can remember apart from a brief moment in March 2020.",
            "Market psychology: if everyone is buying X, X's price rises, but the best opportunities are often the counterpoint, and he calls the right temperament the hard part.",
        ],
        "quote": {
            "text": "we are at risk of being tipped into a recession if the Fed actually does what it says it's going to do.",
            "cite": "— Bill Ackman",
        },
        "watch": None,
        "names": [
            {"name": "Nvidia (NVDA)", "blurb": "Board's handling of Jensen Huang called a mistake; shares back to pre-return levels.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "ai-disruption",
        "tags": ["software", "ai-infra"],
        "color": "red",
        "badge": "Red flag",
        "status": "BIGGEST RISK TO LONG-TERM HOLDERS",
        "title": "AI disruption is the first thing Pershing Square thinks about",
        "lead": "Intelligence is turning into a commodity, so a company's edge has to come from somewhere else.",
        "bullets": [
            "The biggest risk to a long-term investor is a competitor disrupting the company they own; AI makes that 'all we talk about'.",
            "Anthropic became one of the most valuable businesses in the world in a very short time, and smaller AI-native challengers can threaten a $100 billion market cap incumbent.",
            "Chinese models give very low-cost, high-level intelligence; frontier models stay ahead, but anyone can buy access at a price.",
            "AI has proven itself on intelligence (he uses an 'AI doctor' alongside human doctors for his daughter, and checks everything), but models are trained on the past and he has seen no creative idea yet; Einstein's relativity is his example.",
            "Venture-style investing differs from public markets: the founder matters enormously and cannot simply be replaced, and cash-burning companies depend on capital markets. OpenAI has to raise tens of billions to execute its plan, and a down round sends a negative message.",
            "He thinks Anthropic was smart to go public first and get near cash flow so it can toggle its business back if capital markets shut.",
            "Ranking the big three: Anthropic is the leading model company; SpaceX is the most differentiated, with low-cost space access, Starlink pulling customers from wireline, and its own foundation model.",
        ],
        "quote": {
            "text": "I would say today intelligence is becoming not a competitive advantage.",
            "cite": "— Bill Ackman",
        },
        "watch": "He is a shareholder in public companies he is assessing for AI disruption risk; the OpenAI, Anthropic and SpaceX comparison is an outside-investor view.",
        "names": [
            {"name": "Anthropic", "blurb": "Clear leader among model companies; went public first and near cash flow.", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "OpenAI", "blurb": "Needs tens of billions in new capital; named a major risk factor for investors.", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "SpaceX", "blurb": "Most differentiated of the three: low-cost access to space, Starlink, own foundation model.", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "microsoft-nvidia",
        "tags": ["ai-infra", "semis", "software"],
        "color": "green",
        "badge": "High conviction",
        "status": "OWNS MICROSOFT; PASSES ON NVIDIA",
        "title": "Microsoft is a buy on the dip; Nvidia fails the predictability test",
        "lead": "He wants bond-like cash flows whose coupon grows, and Microsoft fits where Nvidia does not.",
        "bullets": [
            "Pershing follows about 300 companies it thinks could meet its standards; when Microsoft fell and looked cheap, the team jumped and spent a couple of weeks updating the model.",
            "He bought around 19x earnings; it ran to about 25x. He calls ~24x a very fair price given expected earnings growth and says he would trim pretty meaningfully at 32x.",
            "Thesis part one: being long compute; Microsoft's cloud adds layers of software and services on top of GPU access.",
            "Thesis part two: Microsoft 365 is table stakes for nearly every business, cheaper than any assembled alternative, with security included and AI layered in a way enterprises are comfortable with.",
            "He sees 'token maxing' (defaulting users to the most powerful model) as a big issue; Microsoft helps enterprises allocate AI usage efficiently across open-weight and frontier models, and he says Anthropic's prospectus, per a team summary, shows approaching half of its revenue comes through partners like Microsoft.",
            "Negative free cash flow from capex is fine: he compares it to offering Warren Buffett a chance to invest a couple hundred billion at high returns across all his companies. A AAA-rated, almost debt-free Microsoft building gigawatts of capacity should see faster revenue and earnings growth.",
            "Enterprises will buy compute from Microsoft or Amazon rather than levered neoclouds; he thinks neoclouds in real distress could be acquired by companies wanting their compute.",
            "Nvidia: the team has looked, but the gross margin five years out and the risk of new entrants are hard to predict; Amazon, Google and well-funded startups are designing their own chips. He says the lower P/E 'could be' a warning sign, citing China exposure, regulatory risk and revenue-growth uncertainty.",
        ],
        "quote": {
            "text": "we're looking for bond-like cash flows in that sense that we can predict them",
            "cite": "— Bill Ackman",
        },
        "watch": "Pershing Square owns Microsoft; the host and guest both note the Nvidia view reflects Pershing's predictability criteria, not a view that Nvidia is a bad business.",
        "names": [
            {"name": "Microsoft (MSFT)", "blurb": "Bought on the 2026 pullback near 19x; fair around 24x; would trim at 32x.", "stance": "OWNS", "conviction": "High", "horizon": "long term"},
            {"name": "Nvidia (NVDA)", "blurb": "Team looked and passed: margins and competition too hard to predict.", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "Amazon (AMZN)", "blurb": "Grouped with Microsoft as a predictable business; building own chips.", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None},
            {"name": "Alphabet (GOOGL)", "blurb": "Designing its own chips; earlier Google position returned almost 4x.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "portfolio-method",
        "tags": ["finance", "macro-rates"],
        "color": "green",
        "badge": "High conviction",
        "status": "~14 POSITIONS; 20%+ ANNUAL RETURN TARGET",
        "title": "A dozen-plus compounders, DCF-valued, with macro hedges when worried",
        "lead": "Pershing buys predictable, high-growth businesses on DCF value and adds macro hedges only when something specific worries it.",
        "bullets": [
            "A great business withstands the test of time: low disruption risk, no reliance on constant capital access, resilient to rates and pandemics, and persistently growing profitability. He estimates truly great is about 15% of the S&P 500.",
            "Holds about 14 names; he says they could fill a dozen to 15 but probably not 50, and fewer names means deeper knowledge and more influence as a top shareholder.",
            "Targets at least 20% a year per investment and about 20% earnings growth; valuation is on DCF and price is secondary to compounding.",
            "Uber: bought at 24x earnings a little over a year ago, now under 16x with the stock not down much; he expects earnings 30-35% higher in a year and calls a fall to 12x very remote.",
            "Fannie Mae and Freddie Mac were roughly nine percentage points of cost to Pershing this year, the biggest drag.",
            "Sold a stake in Hilton on price because forward returns fell below alternatives, and says he would buy it back at the right price.",
            "2020 macro: bought investment-grade credit protection when Wuhan shut down, then bought stocks 30-50% cheaper; nine months later he put on an interest-rate hedge for inflation after checking the case with a Harvard economics chair.",
            "Triggers for macro bets are specific worries: credit before the financial crisis, COVID before COVID, rates, and now cyber risk. He says Pershing has a small cyber-related hedge but would not share how it is built.",
        ],
        "quote": {
            "text": "Truly great, probably 15%.",
            "cite": "— Bill Ackman",
        },
        "watch": "He expects Pershing to underperform the market in stretches because of concentration; he calls 2027 bullish because portfolio earnings are compounding rapidly.",
        "names": [
            {"name": "Uber (UBER)", "blurb": "Bought at 24x earnings, now under 16x; earnings seen up 30-35% in a year.", "stance": "OWNS", "conviction": "High", "horizon": "3-5 years"},
            {"name": "Fannie Mae (FNMA), Freddie Mac (FMCC)", "blurb": "Big special-situation position; roughly nine points of drag this year.", "stance": "OWNS", "conviction": "High", "horizon": None},
            {"name": "Hilton (HLT)", "blurb": "Sold a stake on price; would buy back if it offered the right return.", "stance": "WATCHING", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "netflix-rbi",
        "tags": ["consumer"],
        "color": "green",
        "badge": "High conviction",
        "status": "NETFLIX REBOUGHT; RESTAURANT BRANDS LIKED",
        "title": "Netflix and Restaurant Brands: cheap compounders the market is mispricing",
        "lead": "Netflix is down about 60% from its highs on engagement worries he reads as noise, and Restaurant Brands is a royalty stream at ~15x earnings.",
        "bullets": [
            "Netflix: Pershing first bought after a roughly 100-page deck it presented to management, then sold when subscriber declines and the shift to advertising widened the range of outcomes, redeploying into Google at a tax-loss advantage (almost 3.5-4x since).",
            "He rebought Netflix after a roughly 60% fall from the highs; falling time spent reflects more sports viewers and international mix, while renewal rates stay very high. Calls it one of the cheapest stocks Pershing owns.",
            "At about $20 a month ad-free he argues Netflix is cheaper than a single movie ticket and is the last subscription people cancel.",
            "Restaurant Brands: Pershing took Burger King public through a SPAC in 2012; the pure franchisor model is an inflation-protected royalty (about 5% of sales) that grows with same-store sales and new units.",
            "It trades around 15x earnings with a dividend near 4% (he flagged he would have to check), double-digit earnings growth, and new management under Patrick Doyle. He does not see AI as a threat; he sees faster drive-throughs and lower overhead.",
            "Passed on Starbucks after Brian Niccol left Chipotle: the price was not cheap once the market recognized his value, and he sees little room for price increases.",
        ],
        "quote": None,
        "watch": None,
        "names": [
            {"name": "Netflix (NFLX)", "blurb": "Rebought after ~60% drawdown; renewal rates high.", "stance": "OWNS", "conviction": "High", "horizon": "3-5 years"},
            {"name": "Restaurant Brands International (QSR)", "blurb": "Royalty franchisor at ~15x earnings with ~4% dividend.", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Starbucks (SBUX)", "blurb": "Put in the 'too hard' pile; respects Niccol's work.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Chipotle (CMG)", "blurb": "Past Pershing investment; was disappointed when Niccol left.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "permanent-capital",
        "tags": ["finance", "mindset"],
        "color": "green",
        "badge": "High conviction",
        "status": "BUILDING A 'MODERN DAY BERKSHIRE'",
        "title": "Permanent capital is the edge, and Pershing Square is his own top pick",
        "lead": "He says long-term investing only works if your investors let you be one, and Buffett's real advantage was permanency.",
        "bullets": [
            "Pershing manages $33 billion across its funds and Howard Hughes, $23 billion of it fee-paying. Host cites PSH returning 17% a year over 10 years (364%).",
            "Buffett ran a concentrated, partly activist partnership, returned capital in 1969 and took permanent control of Berkshire Hathaway; Ackman wants the same permanence.",
            "Institutional investors demand regular meetings, each of which breaks up the work of managing assets.",
            "He says he figured out early not to be emotional about investments, and that his mistake was letting short selling (such as Herbalife) creep into the portfolio.",
            "Key principles are carved on a small stone tablet at the office so the team follows them.",
            "If he could buy one asset for a decade he would buy Pershing Square (PS), which he calls cheap, and which was added to the Russell Index that day, a long-term support he links to indexation.",
            "Howard Hughes has acquired an insurance company and seated a new management team; he calls it a 'Michael Jordan, Scotty Pippen' dream team with a Friday 9:00 call.",
        ],
        "quote": {
            "text": "I'd buy Pershing Square.",
            "cite": "— Bill Ackman",
        },
        "watch": "He runs and is paid by Pershing Square, so naming it as his top pick is an owner's view.",
        "names": [
            {"name": "Pershing Square (PS)", "blurb": "His pick for a decade hold; cheap and just added to the Russell Index.", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": "next decade"},
            {"name": "Howard Hughes (HHH)", "blurb": "Being built into a 'modern day Berkshire Hathaway' with a new insurance arm.", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": None},
            {"name": "Berkshire Hathaway (BRK.B)", "blurb": "Buffett's permanent-capital vehicle and Ackman's model.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Markets", "title": "Stress-test every holding for AI disruption first: ask what edge survives when intelligence is cheap."},
    {"icon": "\U0001F4C8", "tag": "Valuation", "title": "Anchor on forward earnings growth and a price you would trim at, not the day's headline."},
    {"icon": "\U0001F6E1", "tag": "Risk", "title": "Hedge a named worry (credit, pandemic, rates, cyber) rather than the market in general."},
    {"icon": "\U0001F4B0", "tag": "Capital", "title": "Prefer businesses that do not depend on raising new money to execute their plan."},
    {"icon": "\U0001FA7A", "tag": "Health", "title": "Put health first and cut time spent on things you do not want to do."},
]

HOT_TAKES = [
    {"take": "I would say today intelligence is becoming not a competitive advantage.", "cite": "— Bill Ackman", "why": "Calls AI intelligence a commodity input"},
    {"take": "There are other Anthropics on the way.", "cite": "— Bill Ackman", "why": "Predicts more AI-native giants"},
    {"take": "I wouldn't bet against Elon on any aspect of his business.", "cite": "— Bill Ackman", "why": "Backs SpaceX as most differentiated"},
    {"take": "we are at risk of being tipped into a recession if the Fed actually does what it says it's going to do.", "cite": "— Bill Ackman", "why": "Fed policy-error call"},
    {"take": "I never liked short selling.", "cite": "— Bill Ackman", "why": "Reverses his hedge-fund-era image"},
    {"take": "I'd buy Pershing Square.", "cite": "— Bill Ackman", "why": "Top 10-year pick"},
]

CLAIMS = [
    {"who": "Bill Ackman", "claim": "Uber's earnings will be 30-35% higher a year from now.", "metric": "Uber earnings growth", "target": "+30-35%", "by": "2027-12", "condition": None, "entity": "Uber (UBER)"},
    {"who": "Bill Ackman", "claim": "He would trim Microsoft pretty meaningfully if it reached 32x earnings.", "metric": "Microsoft P/E trim level", "target": "32x", "by": None, "condition": "if the stock reaches 32x earnings", "entity": "Microsoft (MSFT)"},
    {"who": "Bill Ackman", "claim": "The Fed's further rate increases could tip the US into recession.", "metric": "US recession risk", "target": None, "by": None, "condition": "if the Fed does what it says it will", "entity": None},
    {"who": "Bill Ackman", "claim": "Neoclouds in real distress could be acquired by companies wanting their compute.", "metric": "neocloud acquisitions", "target": None, "by": None, "condition": "if neoclouds enter real distress", "entity": None},
    {"who": "Bill Ackman", "claim": "Pershing Square is bullish for 2027 as portfolio earnings compound rapidly.", "metric": "Pershing Square performance", "target": "outperformance", "by": "2027", "condition": None, "entity": "Pershing Square (PS)"},
]

RELATIONS = [
    {"from": "Pershing Square (PS)", "rel": "owns_stake", "to": "Microsoft (MSFT)", "note": "bought on the 2026 pullback"},
    {"from": "Pershing Square (PS)", "rel": "owns_stake", "to": "Uber (UBER)", "note": "bought at 24x earnings"},
    {"from": "Pershing Square (PS)", "rel": "owns_stake", "to": "Netflix (NFLX)", "note": "rebought after a 60% fall"},
    {"from": "Pershing Square (PS)", "rel": "owns_stake", "to": "Fannie Mae (FNMA)", "note": "large special-situation position"},
    {"from": "Anthropic", "rel": "partners_with", "to": "Microsoft (MSFT)", "note": "approaching half of Anthropic revenue via partners like Microsoft, per a team summary of its prospectus"},
    {"from": "Amazon (AMZN)", "rel": "competes_with", "to": "Nvidia (NVDA)", "note": "designing own chips"},
    {"from": "Alphabet (GOOGL)", "rel": "competes_with", "to": "Nvidia (NVDA)", "note": "designing own chips"},
]

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: a Pershing team summary of the Anthropic prospectus, Twitter epidemiologists in early 2020, and a Harvard economics chair he called to test his inflation thesis.", "tag": "Sources"},
    {"icon": "\U0001FA7A", "title": "Life advice: take care of your health first; a family medical scare this year and a visit to mentor Marty Peretz reinforced that time is finite.", "tag": "Health"},
    {"icon": "\U0001F9EC", "title": "Evolution analogy: a herd running means danger in nature, but in markets the crowd buying X pushes X's price up, so contrarian moves are counter-instinctive.", "tag": "Psychology"},
]

GLOSSARY = [
    {"term": "Token maxing", "def": "Defaulting users to the most powerful, most expensive AI model for simple questions."},
    {"term": "Neocloud", "def": "A newer, often debt-funded cloud company built to rent AI compute."},
    {"term": "Permanent capital", "def": "Investor money that cannot be withdrawn on demand, letting the manager hold for the long term."},
    {"term": "Pod trader", "def": "A highly compensated trader at a multi-manager fund who runs a leveraged short-term book."},
]
