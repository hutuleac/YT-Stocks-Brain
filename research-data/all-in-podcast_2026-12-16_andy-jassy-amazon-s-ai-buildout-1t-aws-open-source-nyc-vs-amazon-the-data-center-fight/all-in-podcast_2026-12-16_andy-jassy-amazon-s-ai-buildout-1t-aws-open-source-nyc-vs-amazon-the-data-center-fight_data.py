META = {
    "title": "Andy Jassy: Amazon's AI Buildout, $1T AWS, Open Source, NYC vs Amazon & the Data Center Fight",
    "channel": "All-In Podcast",
    "speakers": "Andy Jassy (guest), David Friedberg (host)",
    "date": "2026-12-16",
    "video_url": "https://www.youtube.com/watch?v=cvQpGNXe4kw",
    "thread_line": "6 threads · AWS to $1T · full-stack AI and Argo · the CapEx math · data-center backlash · cyber, quantum and open weights · NYC delivery fight and how Amazon picks bets",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Andy Jassy now expects AWS to pass **$1 trillion** in annual revenue within 10-20 years, up from 'a few hundred billion' three or four years ago.",
    "AWS AI revenue is already over $25B run rate, about **440x** faster than AWS's own first three years.",
    "Amazon plans to be at every layer of the AI stack: Trainium chips, Bedrock, its own open-weights model Argo, and agents.",
    "CapEx: $77B in one quarter, ~$220B this year and 'meaningfully more' next; Jassy guides 40% revenue growth in 2027 and 2028 on a ~$185B run rate.",
    "He calls data-center water and pollution claims myths and says ceding the build-out to China would be one of the country's greatest mistakes.",
    "The biggest near-term AI risk is cyber, because patches take weeks or months to deploy; quantum is a few years out.",
    "Banning open-weights models would be 'a very significant mistake'; Jassy says Dario Amodei believes there should be open models too.",
    "NYC's Delivery Protection Act would 'almost surely' push Amazon's delivery operations outside the city.",
]

THEMES = [
    {
        "id": "aws-trillion",
        "tags": ["ai-infra", "software"],
        "color": "green",
        "badge": "High conviction",
        "status": "AWS AI REVENUE OVER $25B RUN RATE",
        "title": "AWS raises its own ceiling to a trillion dollars",
        "lead": "Jassy says AI will rebuild every application, turning AWS from a few-hundred-billion business into one of Amazon's two trillion-dollar businesses.",
        "bullets": [
            "AWS's first three years reached a $57M run rate; the first three years of generative AI put AWS AI revenue above $25B, about 440x faster.",
            "AWS should pass $1 trillion in annual revenue in 10-20 years; retail is the other candidate, and no business has ever reached $1T in revenue.",
            "Demand is a **barbell**: AI labs, ChatGPT and Claude Code on one end, enterprise cost and productivity wins on the other, with most production apps not yet rewritten for inference.",
            "Anthropic and OpenAI have made multi-year, multi-gigawatt commitments to Trainium and use Graviton CPUs.",
            "About 80% of the Fortune 1000 use Bedrock; the roughly $580B backlog is diversified, not one or two customers.",
            "Enterprises avoid lock-in: 'there is no one tool to rule the world,' just as PyTorch overtook TensorFlow.",
            "Every app and customer experience gets reinvented as a new winning solution within three to five years.",
        ],
        "quote": {"text": "We haven't had a trillion dollar revenue business in the history of business; and we think we have a chance to have two of them at Amazon", "cite": "— Andy Jassy"},
        "watch": "The CEO is giving his own company's long-range revenue target.",
        "names": [
            {"name": "Amazon (AMZN)", "blurb": "AWS to $1T+ annual revenue in 10-20 years.", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": "10-20 years"},
            {"name": "Anthropic", "blurb": "Multi-gigawatt Trainium commitment; Amazon owns roughly 20-25%.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "OpenAI", "blurb": "Multi-gigawatt Trainium commitment.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "full-stack-argo",
        "tags": ["ai-infra", "dev-workflow"],
        "color": "green",
        "badge": "Confirmed event",
        "status": "ARGO LAUNCHED — OPEN WEIGHTS",
        "title": "Every layer of the stack, Argo included, and much smaller teams",
        "lead": "Amazon says it doesn't need a frontier model to win but wants its own to push inference costs down for itself and its customers.",
        "bullets": [
            "Owning a model gives control over cost, speed and features; inference is 'still too high' and the only way AI goes everywhere is cheaper inference.",
            "**Argo**, a reasoning model built for software development and agents, is open-weights; Jassy calls it the best open model, close to the leading closed models and cheaper and faster.",
            "Capable companies will train smaller models on their own data rather than leak it to model providers; agents sit at the top of the stack.",
            "Five or six AI-forward engineers rebuilt Bedrock's engine in about 65 days, a job that normally takes about 40 people a year.",
            "Three or four people built word processing, spreadsheets and presentations into **Amazon Quick** in two weeks.",
            "Teams get smaller and cross-functional; most apps must be rebuilt to work with agents, with teams' agents negotiating with each other, but judgment and creativity stay with people.",
            "Competitive intelligence that took smart people a week now takes seconds to a couple of minutes.",
        ],
        "quote": {"text": "We will be at every layer of the stack that you can imagine", "cite": "— Andy Jassy"},
        "watch": None,
        "names": None,
    },
    {
        "id": "capex-math",
        "tags": ["ai-infra", "energy"],
        "color": "green",
        "badge": "Confirmed event",
        "status": "~$220B CAPEX THIS YEAR — MORE NEXT YEAR",
        "title": "The CapEx math: front-loaded spend, two-to-three-year break-even",
        "lead": "Jassy says the free-cash-flow hit is timing: the gear pays back in two to three years and data-center shells last 30.",
        "bullets": [
            "$77B of CapEx last quarter and ~$220B this year; next year 'meaningfully more'.",
            "Data-center shells are committed a little more than two years ahead and last 30 years, so they hold several generations of servers.",
            "Server and networking gear (the larger share) is bought months ahead only on demand signals, lasts five to six years, sits on mostly five-year deals and breaks even in two to three years.",
            "The 'One Big Beautiful Bill' accelerated depreciation helps only at the margin given spend this size.",
            "Guides 40% revenue growth in both 2027 and 2028 on a roughly $185B run rate; growth is limited by power, memory and chips.",
            "Power: a lot is being added in 2025-2029, though less than wanted; hopes nuclear and SMRs become a meaningful part.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "datacenter-backlash",
        "tags": ["policy", "energy"],
        "color": "amber",
        "badge": "Contested",
        "status": "BACKLASH — 6-9 MONTHS OF PUSHBACK",
        "title": "Data-center backlash: myths, taxes and a race with China",
        "lead": "Jassy concedes not every builder has been transparent with communities but calls the water and pollution claims myths.",
        "bullets": [
            "The build-out is the biggest since the highways and bridges of the 1950s; ceding it to China would be 'one of the greatest mistakes in the history of the country.'",
            "An average Amazon data center uses 13,000 gallons of water a day, not the 5 million often claimed; US golf courses use 200x more in a year.",
            "Backup diesel generators must be registered as running 100% of the time but run 0.1% of it, about 10 hours a year.",
            "Power prices rose in some communities and fell in others; the US grid is 'aged', and AI only pushed it over faster.",
            "St. Joseph County, Indiana gets over $3B in taxes versus about $1M from the old landowners; **Built Together** just added another $1B; Pennsylvania deal with Governor Shapiro.",
            "Friedberg: lowest new jobless claims in 50 years, AI build-out about 6% of GDP, and a rumor that trade unions won't back any 2028 Democrat who opposes data centers.",
        ],
        "quote": {"text": "Our average data center consumes 13,000 gallons of water a day versus 5 million gallons a day.", "cite": "— Andy Jassy"},
        "watch": "Amazon is one of the largest data-center builders, so it has a direct stake in this debate.",
        "names": None,
    },
    {
        "id": "cyber-quantum-open",
        "tags": ["policy", "software"],
        "color": "amber",
        "badge": "Risk flag",
        "status": "CYBER RISK 'NOT THEORETICAL'",
        "title": "Cyber is the real risk; open weights must stay legal",
        "lead": "Jassy worries less about rogue AI than about models finding vulnerabilities faster than companies can patch.",
        "bullets": [
            "Companies using the latest models find vulnerabilities at an exponentially higher rate, but most deploy patches in weeks, big companies in months.",
            "Older encryption schemes should be upgraded quickly; most of Amazon's systems are already post-quantum. 'Not a red hot panic' (Friedberg cited the NSA's post-quantum request).",
            "AI won't replace quantum; Amazon is building its own quantum computer, but it is a few years from meaningful use cases.",
            "Concentrating AI power in a couple of companies is dangerous for security, control, cost and innovation; think Linux, Postgres and MySQL versus Windows alone.",
            "All leading open-weights models are Chinese, a practical and regulatory risk for US firms; 'the world desperately wants western open models.'",
            "Expects 6-8 comparable western models, Anthropic, OpenAI and Amazon's among them; industry should set up pre-release vetting, fix SLAs and disclosure itself rather than wait for governments.",
        ],
        "quote": {"text": "When I speak with Dario, um you know, I think he would tell you he actually believes there should be open weights models.", "cite": "— Andy Jassy"},
        "watch": "Amazon just launched Argo as an open-weights model, so it benefits if open weights stay legal.",
        "names": None,
    },
    {
        "id": "nyc-and-bets",
        "tags": ["policy", "consumer"],
        "color": "red",
        "badge": "Negative",
        "status": "NYC DELIVERY PROTECTION ACT — LIKELY EXIT",
        "title": "NYC delivery fight and how Amazon picks and kills bets",
        "lead": "Jassy says NYC's law would push Amazon's delivery operations out of the city; he also explains Amazon's four-question test for new bets.",
        "bullets": [
            "Amazon uses dozens of delivery service providers (DSPs) in NYC; drivers average at least $24 an hour, and the vans carry Amazon's safety tech.",
            "The bill bars Amazon from setting wage floors or putting tech in vehicles and lets an inexperienced body suspend operations over vague violations.",
            "Expected result: delivery moved to surrounding areas, higher costs, lost jobs; Jassy expects voters to sour on such laws over time.",
            "Friedberg frames it as an attack on capitalism; Jassy asks critics to name one place where those policies have worked.",
            "Four questions for a new bet: could it move the needle, is it well served today, do we have a different approach, and do we have the expertise or can we hire it quickly?",
            "Marketplace took years: auctions (too 'me too' vs half.com and eBay), then zShops, before third-party sellers moved onto main product pages; now about 60% of units. Phones were dropped.",
            "Time split: largest businesses, newer bets such as Amazon Leo, Zoox, healthcare and grocery, and culture; Amazon has 2 million sellers.",
        ],
        "quote": {"text": "It's almost surely going to end up with us having to move our, you know, our delivery operations in the city outside the city", "cite": "— Andy Jassy"},
        "watch": None,
        "names": [
            {"name": "Zoox", "blurb": "Amazon autonomous-driving unit Jassy spends time on.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "eBay (EBAY)", "blurb": "Its early marketplace success pulled Amazon into third-party selling.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4C8", "tag": "Markets", "title": "Track AWS growth against the 40% guide for 2027-2028; a miss tests the $1T story."},
    {"icon": "\U0001F4B5", "tag": "AI infra", "title": "Judge hyperscaler free-cash-flow dips by gear payback (2-3 years), not by spend alone."},
    {"icon": "\U0001F512", "tag": "Security", "title": "Shorten patch deployment cycles and move off old encryption before AI-found vulnerabilities pile up."},
    {"icon": "\U0001F3DB", "tag": "Policy", "title": "Watch open-weights regulation and NYC's delivery bill as tests of AI and gig-model politics."},
    {"icon": "\U0001F9E9", "tag": "Strategy", "title": "Use the four-question test (needle, underserved, different approach, expertise) for big bets."},
]

HOT_TAKES = [
    {"take": "We think the AWS business in the next 10 to 20 years is going to end up being over a trillion dollars in annual revenue", "cite": "— Andy Jassy", "why": "dated numeric target"},
    {"take": "I cannot fathom a world right now where we don't build data centers in this country and we seed that leadership position and all the establishment of the norms to another country like China. I think that would be one of the greatest mistakes in the history of the country.", "cite": "— Andy Jassy", "why": "policy stance"},
    {"take": "I think it would be a very significant mistake to get rid of or to legislate out open weights models.", "cite": "— Andy Jassy", "why": "against regulation camp"},
    {"take": "I really believe the industry needs to stop talking about it and do something about it.", "cite": "— Andy Jassy", "why": "industry self-regulation over government"},
    {"take": "They're all going to be reinvented in in a different winning solution in three to five years from now.", "cite": "— Andy Jassy", "why": "dated prediction"},
]

CLAIMS = [
    {"who": "Andy Jassy", "claim": "AWS exceeds $1 trillion in annual revenue.", "metric": "AWS annual revenue", "target": ">$1 trillion", "by": "10-20 years", "condition": None, "entity": "Amazon (AMZN)"},
    {"who": "Andy Jassy", "claim": "AWS grows revenue about 40% year over year in 2027 and 2028 from a ~$185B run rate.", "metric": "AWS revenue growth", "target": "40% YoY", "by": "2028", "condition": None, "entity": "Amazon (AMZN)"},
    {"who": "Andy Jassy", "claim": "Amazon spends meaningfully more than ~$220B on CapEx next year.", "metric": "CapEx", "target": ">$220B", "by": "2027", "condition": None, "entity": "Amazon (AMZN)"},
    {"who": "Andy Jassy", "claim": "Every application and customer experience is reinvented as a new winning solution.", "metric": "application reinvention", "target": "all", "by": "three to five years", "condition": None, "entity": None},
    {"who": "Andy Jassy", "claim": "About six to eight comparable western frontier models exist, Anthropic, OpenAI and Amazon's among them.", "metric": "comparable western models", "target": "6-8", "by": "years", "condition": None, "entity": None},
    {"who": "Andy Jassy", "claim": "Quantum computing solves meaningful computationally intensive use cases only a few years out, not within a year.", "metric": "quantum usefulness", "target": "meaningful use cases", "by": "a few years", "condition": None, "entity": None},
    {"who": "Andy Jassy", "claim": "Amazon moves NYC delivery operations outside the city if the Delivery Protection Act passes.", "metric": "NYC delivery operations", "target": "moved outside city", "by": None, "condition": "if the NYC Delivery Protection Act passes as written", "entity": "Amazon (AMZN)"},
]

RELATIONS = [
    {"from": "Anthropic", "rel": "customer_of", "to": "Amazon (AMZN)", "note": "multi-gigawatt Trainium commitment"},
    {"from": "OpenAI", "rel": "customer_of", "to": "Amazon (AMZN)", "note": "multi-gigawatt Trainium commitment"},
    {"from": "Amazon (AMZN)", "rel": "owns_stake", "to": "Anthropic", "note": "roughly 20-25%, per Friedberg"},
    {"from": "Amazon (AMZN)", "rel": "owns_stake", "to": "Zoox", "note": "Amazon business"},
]

OTHER_NEWS = [
    {"icon": "\U0001F464", "title": "Jassy has been at Amazon 29.5 years: assistant product manager in 1997, ran AWS from its 2003 vision doc through the 2006 launch until 2021.", "tag": "Background"},
    {"icon": "\U0001F4DA", "title": "Amazon started books-only; music, video, toys, kitchen and electronics once seemed radical. Its unifying mission is making customers' lives easier, with highly decentralized, separable teams.", "tag": "Strategy"},
]

GLOSSARY = [
    {"term": "Trainium / Graviton", "def": "Amazon's custom AI accelerator and custom CPU."},
    {"term": "Bedrock", "def": "AWS's managed inference service offering many frontier models."},
    {"term": "DSP", "def": "Delivery service provider: an independent firm running Amazon delivery routes with its own staff."},
    {"term": "Post-quantum encryption", "def": "Cryptography designed to resist attacks from future quantum computers."},
    {"term": "Open-weights model", "def": "A model whose weights are published so others can run and post-train it."},
]
