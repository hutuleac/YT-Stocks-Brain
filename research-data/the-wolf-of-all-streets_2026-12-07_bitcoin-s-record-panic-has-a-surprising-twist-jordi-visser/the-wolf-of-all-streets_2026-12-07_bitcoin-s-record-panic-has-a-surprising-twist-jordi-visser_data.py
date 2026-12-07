META = {
    "title": "Bitcoin's Record Panic Has A SURPRISING Twist | Jordi Visser",
    "channel": "The Wolf Of All Streets",
    "speakers": "Scott Melker, Jordi Visser, Mike McGlone, Dave Weisberger",
    "date": "2026-12-07",
    "video_url": "https://www.youtube.com/watch?v=ev2FcqpKbyk",
    "thread_line": "5 threads · crypto-break scare · bottom signals · Fed and macro · McGlone vs Visser · where the money goes",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Bitcoin hit about 40,600 over the weekend amid reports that frontier AI models had advanced on breaking elliptic curve cryptography; accumulation wallets took in 85,000 BTC.",
    "Visser reads it as deleveraging: AI progress creates uncertainty and leverage needs certainty.",
    "Melker says every Bitcoin bottom metric he tracks is firing, possibly followed by months of chop.",
    "McGlone says the roll-over is only starting: sell every rally in stocks, metals and crypto.",
    "Weisberger's bigger fear is the banking system, with small and mid-size banks exposed to AI-driven hacks.",
    "Visser sees money moving over time from public stocks to AI-native private businesses, and expects inflation to surprise lower next year.",
]

THEMES = [
    {
        "id": "crypto-break", "tags": ["crypto", "software"], "color": "red", "badge": "Contested",
        "status": "CRYPTOGRAPHY SCARE",
        "title": "The AI cryptography scare, and why banks may be the weaker link",
        "lead": "The panel treats the fix as solvable for Bitcoin and the legacy financial system as the larger exposure.",
        "bullets": [
            "Visser says the market reacted rationally to new mathematics that brings quantum-style risk closer, and that having 90% of net worth in Bitcoin is dangerous; he cites Elon Musk calling it an easy fix.",
            "Weisberger raises the theory that back doors in some elliptic curves, not Bitcoin's, are what the models found.",
            "Visser expects small regional banks, among 4,000 plus, to lack the money and technology to go post-quantum; one failure could spread as Silicon Valley Bank did.",
            "Weisberger compares it to Y2K, when policymakers flooded markets with liquidity, and calls trouble in the financial system the next shoe to watch.",
            "Old tokens with small security budgets are already being hacked, about five a week, as Melker describes it.",
            "The key Bitcoin test is moving to post-quantum addresses, with the question of Satoshi's coins likely deferred; Weisberger says failure would mean zero, and thinks Nick Carter's warnings kept fundamental buyers away.",
        ],
        "quote": {"text": "My base thesis is panic creates opportunity.", "cite": "— Dave Weisberger"},
        "watch": "Whether anything was actually broken is open on the show; Visser declines to speculate on the technical side.",
        "names": None,
    },
    {
        "id": "bitcoin-bottom", "tags": ["crypto"], "color": "amber", "badge": "Contested",
        "status": "~40,600 WEEKEND LOW",
        "title": "Bitcoin: record bottom signals against a call for much lower",
        "lead": "Melker and Weisberger see capitulation; McGlone sees the first stage of a longer fall; Visser waits for stability.",
        "bullets": [
            "Melker: fear and greed at historical lows, RSI the most oversold ever, the largest realized-loss capitulation, further below the 200-day than after FTX.",
            "His last similar read came at 58 and preceded a move to 88; this time he allows for a 35-55 range for six months.",
            "Weisberger: Bitcoin bounced about $6,000 off Friday's low and stopped being panic-sold; it trades like an option on its own adoption.",
            "McGlone, bearish through a year that ran from near 100 to 41, would sell resistance next year and sees no bottom until Dogecoin, Shiba Inu and millions of tokens go to zero.",
            "He notes Doge and Shiba hold $10B combined, down from $80B two years ago, and that 96% of NFTs went to zero.",
            "Visser: by the time the community's fix is visible, well-funded buyers will already have lifted the price.",
        ],
        "quote": {"text": "when the community solves this problem, which they will, this it will already be higher.", "cite": "— Jordi Visser"},
        "watch": None,
        "names": [
            {"name": "Bitcoin (BTC)", "blurb": "Visser expects the cryptography fix and recovery, but waits for a bottom", "stance": "WATCHING", "conviction": "Medium", "horizon": None},
            {"name": "Dogecoin (DOGE)", "blurb": "McGlone expects it to go to zero", "stance": "NEGATIVE VIEW", "conviction": "High", "horizon": None},
            {"name": "Zcash (ZEC)", "blurb": "Rose in the sell-off, then fell 20% to under 800 on doubts about its proofs", "stance": "UNCERTAIN", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "fed-macro", "tags": ["macro-rates"], "color": "red", "badge": "Headwind",
        "status": "HIKE EXPECTED THIS WEEK",
        "title": "A hawkish Fed, 5% yields and everything below the 200-day",
        "lead": "High real rates and a strong dollar are draining risk assets while money supply still grows.",
        "bullets": [
            "Bloomberg's Anna Wong, relayed by McGlone: a hawkish 25bp hike, no January hike with headline CPI near -0.2% and core near 0.12%, and perhaps another 15-20% S&P 500 fall to make the Fed pivot.",
            "Ira Jersey thinks three priced hikes is too much, sees the two-year at 4.60-4.90% and notes another debt limit by August; Bloomberg's equity strategist stays bullish on the V-bottom and valuations.",
            "The 10-year at 5.01% is the highest since 2001 while China's is 1.55%; McGlone says markets price the most hikes for a December start since 2004.",
            "Visser: Russell 2000, S&P, Nasdaq, metals and Bitcoin all sit below the 200-day with real two-year rates very high, which means deleveraging.",
            "Weisberger: October M2 grew almost 6%, Steve Hanke's Divisia M4 7.3%, global money about 8%.",
            "McGlone stays bearish commodities: crude back toward $55, PPI from 9.2% to negative next year, copper broken down to about $5.56 from near $6.80-6.90.",
        ],
        "quote": {"text": "markets react most violently to surprises.", "cite": "— Dave Weisberger"},
        "watch": "Weisberger says the hike itself is priced; what the Fed does next is not.",
        "names": [
            {"name": "Copper", "blurb": "Breaking down, McGlone expects lower", "stance": "NEGATIVE VIEW", "conviction": "High", "horizon": "year-end"},
            {"name": "Gold", "blurb": "McGlone: volatility at twice the S&P 500, sell rallies", "stance": "NEGATIVE VIEW", "conviction": "High", "horizon": "year-end"},
            {"name": "Silver (SLV)", "blurb": "McGlone: volatility five times the S&P 500, sell rallies", "stance": "NEGATIVE VIEW", "conviction": "High", "horizon": "year-end"},
        ],
    },
    {
        "id": "endgame", "tags": ["macro-rates", "policy"], "color": "amber", "badge": "Contested",
        "status": "MCGLONE VS VISSER",
        "title": "Does this end in a crash, or does the government cushion it?",
        "lead": "Both see peak equity exposure and hedge fund leverage; they split on how it unwinds.",
        "bullets": [
            "McGlone: the S&P 500's total return has slid from about 20% to 7.8% on the year and Bitcoin gave the warning; valuations compare only with US 1929 and Japan 1989.",
            "He reads Bitcoin, the S&P, QQQ and metals crossing their 50-week averages as a global exit, set off when Kevin Warsh hiked instead of cutting, and likens Trump to Hoover.",
            "Visser: McGlone's path needs job losses and a normal recession, which a 5-6% deficit makes politically unaffordable; any shock would get a COVID or SVB style liquidity response.",
            "Visser thinks the Fed was briefed on the NSA situation; any softening in its language would bottom Bitcoin well before the S&P, with a sharper rally.",
            "His surprise for next year: inflation comes in lower on base effects, flat oil, stable DRAM and GPU rental prices, plus a big print on AI fears.",
            "McGlone: even if they print, assets need not rise, and only falling markets will make the Fed ease; the crisis might even bring austerity.",
        ],
        "quote": {"text": "I would say don't even think about buying dips.", "cite": "— Mike McGlone"},
        "watch": "Weisberger sees both a divergence (stocks catch down while Bitcoin holds) and an everything-gets-crushed path as possible.",
        "names": None,
    },
    {
        "id": "where-money-goes", "tags": ["ai-infra", "finance"], "color": "green", "badge": "Structural shift",
        "status": "PUBLIC TO AI-NATIVE",
        "title": "Money moves to AI-native private companies and on-chain rails",
        "lead": "Visser expects a long deleveraging inside a growing economy, with wealth shifting away from public stocks.",
        "bullets": [
            "He expects productivity and margins to show next year, and says that by 2030 company growth will no longer be forecastable because of AI competition.",
            "Public multiples compressed despite earnings growth while private names such as Anthropic, OpenAI, SpaceX, Stripe and Instinct AI surged; he wants a tokenized index for them.",
            "Visser and Weisberger call tokenization necessary because slow settlement is exposed to AI hacks; Weisberger warns token value (XRP is down about 70%) does not follow from usage.",
            "Weisberger says AI lets him do a ten-person week of research in two hours, and expects very large companies with very few people.",
            "Nvidia was down another 6-7% pre-market; he calls it dirt cheap on forward P/E while the market fears a breakup push from figures like Elizabeth Warren.",
            "McGlone says Ethereum is a few ticks from being overtaken by Tether and sees tokenized dollars ranking second only to Bitcoin by year-end.",
        ],
        "quote": {"text": "It is not a liquidity problem. It is a human being working for company problem.", "cite": "— Jordi Visser"},
        "watch": "Melker asks whether buying Nvidia now is catching a falling knife.",
        "names": [
            {"name": "Nvidia (NVDA)", "blurb": "Weisberger: dirt cheap on forward P/E", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Ethereum (ETH)", "blurb": "McGlone: about to be passed by Tether", "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": "year-end"},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F510", "tag": "Crypto", "title": "Track Bitcoin's post-quantum upgrade progress above price commentary"},
    {"icon": "\U0001F3E6", "tag": "Banks", "title": "Watch small and mid-size banks for the first AI-driven security failure"},
    {"icon": "\U0001F6D1", "tag": "Risk", "title": "Size positions so a deleveraging phase cannot force a sale"},
    {"icon": "\U0001F3DB", "tag": "Macro", "title": "Listen for the Fed's forward language, not the hike itself"},
    {"icon": "\U0001F4C9", "tag": "Inflation", "title": "Prepare for a downside inflation surprise next year"},
]

HOT_TAKES = [
    {"take": "I would say don't even think about buying dips.", "cite": "— Mike McGlone", "why": "against the bottom signals"},
    {"take": "This is just getting started.", "cite": "— Mike McGlone", "why": "after a deep fall"},
    {"take": "we are in a long-term deleveraging phase.", "cite": "— Jordi Visser", "why": "agrees with the bear on this"},
    {"take": "I still think there will be a big print next year because of the fears on AI.", "cite": "— Jordi Visser", "why": "dated call"},
    {"take": "Mr. Trump is going to go down in history like Mr. Hoover.", "cite": "— Mike McGlone", "why": "contestable"},
    {"take": "the solution is going to be upgrading the financial plumbing in our system.", "cite": "— Dave Weisberger", "why": "against hardening legacy rails"},
]

def c(who, claim, metric, target, by, entity):
    return {"who": who, "claim": claim, "metric": metric, "target": target, "by": by, "condition": None, "entity": entity}

CLAIMS = [
    c("Anna Wong (cited by Mike McGlone)", "The Fed delivers a hawkish 25bp hike and does not hike in January", "Fed funds", "+25bp then hold", "2027-01", None),
    c("Mike McGlone", "Crude oil heads back toward $55", "US crude", "$55", None, None),
    c("Mike McGlone", "PPI turns negative", "PPI", "below 0%", "2027", None),
    c("Mike McGlone", "Tokenized dollars rank second only to Bitcoin among crypto assets", "market cap rank", "second", "2026-12", "Tether"),
    c("Scott Melker", "Bitcoin may chop in a 35-55 range", "price range", "35-55", "2027-06", "Bitcoin (BTC)"),
    c("Jordi Visser", "Inflation surprises to the downside next year", "inflation", "lower", "2027", None),
    c("Jordi Visser", "A big liquidity print comes on AI fears", "money printing", "large", "2027", None),
    c("Jordi Visser", "Company growth can no longer be forecast because of AI competition", "forecastability", "none", "2030", None),
]

RELATIONS = []
OTHER_NEWS = []
GLOSSARY = [
    {"term": "Elliptic curve cryptography", "def": "The public-key math that secures Bitcoin signatures and much internet traffic."},
    {"term": "Post-quantum address", "def": "An address using signatures designed to resist quantum-style attacks."},
    {"term": "MVRV", "def": "Bitcoin's market value relative to the price coins last moved at."},
    {"term": "Divisia M4", "def": "A broad money measure that weights assets by how readily they are spent."},
]
