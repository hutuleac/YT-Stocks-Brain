META = {
    "title": "The Singularity is Here with Elon Musk",
    "channel": "Tim Pool Show",
    "speakers": "Elon Musk, Tim Pool",
    "date": "2026-12-07",
    "video_url": "https://youtu.be/JtqP8AufO64",
    "thread_line": "6 threads · superintelligence now · Bitcoin and encryption · universal high income · birth rate and the debt · DOGE and waste · X, Grok and media",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Musk agrees we are in the singularity: AI is solving math no human can, and recursive self-improvement has been under way for a while.",
    "He says Bitcoin is fine: quantum-era fears are overblown and encryption can be fixed by adding bits.",
    "His end state in 10-15 years: **billions of robots** and AI far smarter than all humans combined.",
    "He predicts **universal high income** in 5 to 10 years; Pool thinks it comes sooner.",
    "Without superintelligent robots, he says the US goes bankrupt from senior entitlements even with zero fraud.",
    "He puts US waste and fraud at **$1-2 trillion** a year, roughly the deficit; DOGE's payment-code fix saved $100-200B a year by his estimate.",
    "SpaceX: uncrewed Starship on Mars in 5-6 years, uncrewed Moon landings in 2028, a decent shot at crewed late 2028.",
    "X is setting user-seconds all-time highs almost weekly; Musk says Google holds a better hand of AI-data aces than X.",
]


def n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


THEMES = [
    {
        "id": "singularity", "color": "green", "badge": "High conviction", "status": "Under way",
        "tags": ["ai-infra", "robotics"],
        "title": "Superintelligence has arrived, and it comes in quarters",
        "lead": "Musk says change is now so fast that any forecast needs a year, even a quarter, attached.",
        "bullets": [
            "AI is running out of math puzzles it can't solve; solving **Riemann** makes it superintelligence by definition, since no human can.",
            "Recursive self-improvement has run for a while; only the time constant has shortened.",
            "Ten to fifteen years out: most likely **billions of robots**, and AI orders of magnitude smarter than all humans combined.",
            "He calls it a **supersonic tsunami** and says he has had superintelligence cyber-psychosis about six times this year, despite predicting it within a year.",
            "AI safety: he funded MIT AI-safety work around 2012-2013 and wants a maximally truth-seeking AI; forcing it to believe contradictions makes it crazy, as with HAL in 2001.",
            "Pool's show replicated a political-compass test: other AIs cluster left-libertarian; earlier Grok scored right-libertarian, the latest centrist. Musk blames San Francisco's baseline.",
        ],
        "quote": {"text": "We've been in recursive self-improvement for a while. Um it's just the time constant of that recursion has shortened.", "cite": "— Elon Musk"},
        "watch": "Musk runs xAI and Tesla, whose products and valuations rest on this view of AI's pace.",
        "names": [n("xAI (Grok)", "Musk's AI; scored centrist on the political-compass test Pool ran", "POSITIVE VIEW", "High")],
    },
    {
        "id": "bitcoin-crypto", "color": "green", "badge": "Reassurance", "status": "No action needed",
        "tags": ["crypto"],
        "title": "Bitcoin and the encryption scare",
        "lead": "Musk says the Bitcoin sell-off over broken encryption is panic, and there is plenty of time.",
        "bullets": [
            "Systems built on prime factoring or elliptic curves are more vulnerable than before.",
            "The fix is more bits: go from 256-bit to **2048-bit** and superintelligence won't crack it for a very long time.",
            "The real trade-off is packet overhead: more bandwidth to send, more compute to decrypt.",
            "Pool says he did not sell; Musk says he is not a Bitcoin advocate, just not worried.",
        ],
        "quote": {"text": "I think the you don't need to worry about Bitcoin.", "cite": "— Elon Musk"},
        "watch": None,
        "names": [n("Bitcoin (BTC)", "Musk: fine despite encryption fears; Pool held", "POSITIVE VIEW", "Medium")],
    },
    {
        "id": "high-income", "color": "green", "badge": "Bullish", "status": "Forecast",
        "tags": ["robotics", "macro-rates", "consumer"],
        "title": "The happy path: own the fleet, manage the bots",
        "lead": "Musk's most likely outcome is universal high income; the path is people running fleets of AI and robots instead of selling their time.",
        "bullets": [
            "With Grok bots, one person can start a company doing digital work without much capital; lease the bots if revenue beats the lease.",
            "An Uber driver could own **20 autonomous cars** working 24/7; Tesla says it will make that happen. A builder could run 20 Optimus robots for ~20x income.",
            "Model S and X end of life was long planned; the future is autonomous (Pool cites production shifting to Optimus and Cybercab).",
            "Bottleneck is physical: shaping atoms is slower than moving electrons, with some 10,000 supply-chain issues to solve.",
            "Long term, currency becomes energy and mass, \"wattage and tonnage\". Capitalism, as free markets, survives superintelligence.",
            "What stays scarce: human interaction, live events like concerts and UFC. Ready Player One misses that such tech means abundance, not poverty.",
            "Mathematicians already lost; anyone whose goal was a longstanding math problem needs a new goal.",
        ],
        "quote": {"text": "Universal epic income in 5 to 10 years is my prediction.", "cite": "— Elon Musk"},
        "watch": "Musk sells the robots and autonomous cars this path runs on.",
        "names": [
            n("Tesla (TSLA)", "Autonomous fleets and Optimus robots; Musk sees a very high probability it is worth a lot", "OWNS", "High", "10-15 years"),
            n("SpaceX (SPCX)", "Musk's other main holding; high probability of being worth a lot", "OWNS", "High"),
        ],
    },
    {
        "id": "demographics-debt", "color": "amber", "badge": "Macro risk", "status": "Structural",
        "tags": ["macro-rates", "policy"],
        "title": "Birth rates make robots the only way out of the debt",
        "lead": "Musk argues that without superintelligent robots, aging populations bankrupt the US and Europe even with zero waste.",
        "bullets": [
            "US births have been below replacement since about 1971, roughly 55 years.",
            "Every prosperous society with no external threat saw births fall: Greeks, Romans after Carthage, Babylonians. Hedonism opportunities rise.",
            "Japan, Korea and Hong Kong are further along; Japan has ghost villages (akiya) as young people move to Tokyo.",
            "Land isn't scarce with good transport: all 8 billion people fit in New York on one floor; Earth could hold 10x today's population.",
            "Cure for aging is possible; if it comes fast, the current power structure stays. Immortality plus babies is why people go to other star systems.",
        ],
        "quote": {"text": "the only solution to the national debt that doesn't involve like total societal collapse and and bankruptcy is super intelligence robots.", "cite": "— Elon Musk"},
        "watch": None,
        "names": None,
    },
    {
        "id": "doge-waste", "color": "amber", "badge": "Contested", "status": "Partly fixed",
        "tags": ["policy"],
        "title": "DOGE, magic money computers and the wealth tax",
        "lead": "Musk says waste and fraud equal roughly the whole deficit, and one DOGE fix saved $100-200B a year.",
        "bullets": [
            "DOGE counted 14-15 **magic money computers** issuing money open-loop; the biggest is PAM, the payment accounts master.",
            "Appropriation code and explanation fields were optional; making them mandatory took months and saved **$100-200B** a year, his guess.",
            "Recurring payments kept flowing after administrators left or died; a friend tried for a year to stop Section 8 payments.",
            "Waste plus fraud: at least **$1-2 trillion**, about the deficit. Can it be fixed? \"No.\" California is worst.",
            "His wealth is shares, mostly Tesla and SpaceX; selling them all would tank the price, so a wealth tax would cause a cascade.",
            "Most modern democracies are really bureaucracies; he is less sure of democracy over time and calls monarchy maybe underrated.",
        ],
        "quote": {"text": "net net good. Obviously some people will disagree with that.", "cite": "— Elon Musk, on DOGE"},
        "watch": "Musk ran DOGE; the savings figures are his own estimates.",
        "names": None,
    },
    {
        "id": "x-media", "color": "blue", "badge": "Watching", "status": "Growing",
        "tags": ["software", "ai-infra"],
        "title": "X, Grok and the attention economy",
        "lead": "Musk says X is gaining while other networks shrink, but Google holds the stronger AI-data hand.",
        "bullets": [
            "X sees user-seconds all-time highs almost every week; an a16z report showed most networks declining while X grew.",
            "X open-sourced its algorithm; the creator program goes two steps forward, one back.",
            "Grok is the only AI allowed to train on X. OpenAI pays Reddit about **$50-60M** a year, which he says undermines Reddit's long-term value.",
            "Free speech was the number one reason for buying Twitter, not training data.",
            "Pool: X is second to YouTube on revenue per view; Grok automated many jobs at his company, while Gemini told him to act like Mr. Beast.",
            "Pool's growth came from volume, six videos a day; Musk counters that bangers drive views, and AI will be very good at the attention economy.",
        ],
        "quote": {"text": "I think Google's got a better hand of aces than we do, to be clear.", "cite": "— Elon Musk"},
        "watch": "Musk owns X and xAI.",
        "names": [
            n("X", "User-seconds at all-time highs; open-sourced algorithm", "POSITIVE VIEW", "Medium"),
            n("Alphabet (GOOGL)", "YouTube and Gmail data: a better hand of aces than X", "POSITIVE VIEW", "Medium"),
            n("Reddit (RDDT)", "Licensing data to AI labs undermines its long-term value", "NEGATIVE VIEW", "Low"),
            n("OpenAI", "Pays Reddit for training data"),
        ],
    },
]

TAKEAWAYS = [
    {"title": "Don't sell Bitcoin on quantum headlines; watch for bit-length upgrades instead.", "tag": "Crypto"},
    {"title": "Frame robotics and autonomy as income tools you own or lease, not job loss.", "tag": "AI"},
    {"title": "Anchor long-run macro views on birth rates and entitlements, not fraud cuts.", "tag": "Macro"},
    {"title": "Track SpaceX's 2028 Moon landing as the test of Musk's timelines.", "tag": "Space"},
    {"title": "Invest in what stays scarce: live, human experiences.", "tag": "Consumer"},
]

CLAIMS = [
    {"who": "Elon Musk", "claim": "Universal high income arrives in 5 to 10 years.", "metric": "universal high income", "target": "achieved", "by": "5-10 years", "condition": None, "entity": None},
    {"who": "Elon Musk", "claim": "In 10-15 years there will most likely be billions of robots and AI far smarter than all humans combined.", "metric": "robots", "target": "billions", "by": "10-15 years", "condition": None, "entity": None},
    {"who": "Elon Musk", "claim": "SpaceX lands an uncrewed Starship on Mars within five or six years.", "metric": "Starship Mars landing", "target": "uncrewed landing", "by": "5-6 years", "condition": None, "entity": "SpaceX (SPCX)"},
    {"who": "Elon Musk", "claim": "SpaceX does uncrewed Moon landings in 2028, with a decent shot at crewed landings at the end of 2028.", "metric": "Moon landing", "target": "crewed", "by": "2028-12", "condition": None, "entity": "SpaceX (SPCX)"},
    {"who": "Elon Musk", "claim": "Autonomous vehicles will make traffic much worse for a decade or more until all cars are autonomous.", "metric": "traffic", "target": "much worse", "by": "10+ years", "condition": None, "entity": None},
    {"who": "Elon Musk", "claim": "Bitcoin's encryption is safe for plenty of time.", "metric": "Bitcoin encryption", "target": "not broken", "by": None, "condition": None, "entity": "Bitcoin (BTC)"},
    {"who": "Tim Pool", "claim": "Universal high income comes sooner than five years.", "metric": "universal high income", "target": "achieved", "by": "under 5 years", "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "OpenAI", "rel": "customer_of", "to": "Reddit (RDDT)", "note": "about $50-60M a year for content"},
    {"from": "X", "rel": "competes_with", "to": "Alphabet (GOOGL)", "note": "YouTube on creator revenue and AI data"},
]

HOT_TAKES = [
    {"take": "Yeah, we're in the singularity yeah.", "cite": "— Elon Musk", "why": "Dated call."},
    {"take": "I think the you don't need to worry about Bitcoin.", "cite": "— Elon Musk", "why": "Against the panic."},
    {"take": "Universal epic income in 5 to 10 years is my prediction.", "cite": "— Elon Musk", "why": "Dated."},
    {"take": "traffic will get much worse with autonomous vehicles.", "cite": "— Elon Musk", "why": "Counterintuitive."},
    {"take": "Maybe monarchy's actually underrated.", "cite": "— Elon Musk", "why": "Contrarian."},
    {"take": "my rebuttal to that is that I might be late, but I always deliver.", "cite": "— Elon Musk", "why": "On his timelines."},
]

OTHER_NEWS = [
    {"icon": "\u2022", "title": "Neuralink: Telepathy lets paralysed patients control computers by thought; Musk expects fast shooters played by thinking and, eventually, mind snapshots uploaded to a computer. Wireless high-resolution writing to the brain has no known path.", "tag": "Neurotech"},
    {"icon": "\u2022", "title": "Boring Company tunnels are his answer to autonomy traffic: roads go 3D, 20-30 levels deep if needed.", "tag": "Infrastructure"},
    {"icon": "\u2022", "title": "Musk on Tesla's IPO: market cap was about $1.5B, now roughly 1,000x higher. Pool says he bought Tesla when it fell during the Twitter purchase.", "tag": "Markets"},
    {"icon": "\u2022", "title": "Musk says Lewis Hamilton is wrong that people are starving in America; the problem is excess, low-quality calories.", "tag": "Culture"},
    {"icon": "\u2022", "title": "Musk endorses Taco Bell's breakfast Crunchwrap and says McDonald's quality improved after In-N-Out pressure.", "tag": "Food"},
    {"icon": "\u2022", "title": "Sources referenced: an a16z report on user-seconds, Colin Wright's political-spectrum cartoon, the political-compass test, Bloomberg/Forbes wealth figures.", "tag": "Cited sources"},
    {"icon": "\u2022", "title": "The transcript ends mid-sentence in the sign-off.", "tag": "Note"},
]

GLOSSARY = [
    {"term": "Recursive self-improvement", "def": "AI doing the research that produces better AI."},
    {"term": "Universal high income", "def": "Musk's term for robot-driven abundance beyond basic income; he also calls it universal epic income."},
    {"term": "PAM", "def": "The payment accounts master system, the biggest of the open-loop payment computers DOGE found."},
    {"term": "Akiya", "def": "Abandoned homes in Japan's emptying villages."},
]
