META = {
    "title": "Robinhood CEO: The Real AI Winners Aren’t Who You Think",
    "channel": "Silicon Valley Girl",
    "speakers": "Vlad Tenev (guest, co-founder and CEO of Robinhood), host (Silicon Valley Girl)",
    "date": "2026-11-24",
    "video_url": "https://www.youtube.com/watch?v=drrMoBocXZ0",
    "thread_line": "5 threads · AI gains sit in private markets · agentic trading and finance · retail sentiment · a 24/7 agent company · leadership lessons",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Tenev says much of the growth now sits in private markets: a $1T IPO would need to reach $1 quadrillion to return 1,000x.",
    "Robinhood Ventures and Trump accounts are his answers to a generation \"left behind\" if AI gains stay private.",
    "Robinhood agentic trading and a credit card connect to Claude or ChatGPT through MCP, with approvals by default and a segregated account.",
    "He doubts there is lasting alpha in prompts like \"make me money\"; edge comes from unique insight and data.",
    "Retail customers had Robinhood's largest equities trading day, buying dips in semiconductors and AI-adjacent stocks.",
    "Robinhood shipped 20-30 new products this year, more than double a year ago; every employee is meant to run 24/7 agents.",
    "Leadership: imagine a new CEO replaced you, and drop past decisions (he reversed remote-first); speed and perseverance beat pivoting.",
]

THEMES = [
    {
        "id": "private-markets",
        "tags": ["finance", "ai-infra"],
        "color": "green",
        "badge": "High conviction",
        "status": "ACCESS TO AI GAINS",
        "title": "Growth moved to private markets, so retail needs a way in",
        "lead": "Tenev argues the biggest AI gains are accruing before IPO, and his company is building the route for retail investors.",
        "bullets": [
            "Math: Home Depot IPO'd near **$50 million** (his recollection) for roughly a 1,000x since; a $1T IPO would need a $1 quadrillion valuation to repeat it.",
            "\"A lot of the growth is increasingly in private markets\"; AI began with ChatGPT about four years ago, too short a time for most firms to list.",
            "**Robinhood Ventures** gives retail investors exposure to private companies before IPO; he calls it the only real attempt in the US and his \"big crusade\".",
            "He backs **Trump accounts**: stock for every child under 18, with Michael and Susan Dell adding $250 in lower-income zip codes; over 60 million children have accounts and about 25 million are funded.",
            "Advice: buy a single stock early; US equities have been \"the largest engine of wealth creation in human history\". His first was 3Com (Palm Pilot) at age 13.",
            "Host context: she owns Google because it holds part of Anthropic and invested in SpaceX; Anthropic listed nine days after the interview at about $1.5T, and SpaceX had fallen from +19% on day one to about +5% over its IPO price.",
        ],
        "quote": {"text": "there's a good chance that an entire generation could be left behind", "cite": "— Vlad Tenev"},
        "watch": "Tenev runs Robinhood, which sells Robinhood Ventures and Trump account tools; he says he is wary of \"talking my book\".",
        "names": [
            {"name": "Robinhood (HOOD)", "blurb": "Tenev's brokerage, with 28 million funded customers per the host; launching private-market and agentic products.", "stance": "POSITIVE VIEW", "conviction": "High", "horizon": None},
            {"name": "Google (GOOGL)", "blurb": "The host's main holding and her route to Anthropic and SpaceX exposure.", "stance": "OWNS", "conviction": "Medium", "horizon": None},
            {"name": "Anthropic", "blurb": "Went public days after the interview at about $1.5T, per the host.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "SpaceX", "blurb": "IPO'd; host says it faded from +19% on day one to about +5% over its IPO price.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "agentic-trading",
        "tags": ["finance", "software"],
        "color": "green",
        "badge": "Confirmed product",
        "status": "ROBINHOOD AGENTS ROLLING OUT",
        "title": "Agentic trading and a financial controller, with little lasting alpha in generic prompts",
        "lead": "Agents can already trade and shop through Robinhood, but he thinks edge comes from your own insight, not a generic ask.",
        "bullets": [
            "Two MCPs shipped first: **agentic trading** and an **agentic credit card**, letting ChatGPT or Claude connect to Robinhood.",
            "Safety design: transactions can require approval, agentic trading runs in a segregated account you fund, other accounts are read-only.",
            "Coming: \"agentic loops\" (scheduled runs like in Claude Code or Codex) for morning checks, rebalancing and tax-aware strategies.",
            "Robinhood Strategies is the \"invest my money button\": questions on risk and timing, then autonomous investing, with recurring deposits or per-stock recurring buys.",
            "A second product he says nobody has nailed: a **financial controller** that sits across accounts, spots misallocation and advises.",
            "On a prompt like \"make me money\": \"very unlikely that there will be alpha\" in it, and any alpha fades; edge comes from unique insight or data.",
            "On connecting accounts to AI apps: some paranoia about data is warranted given breaches, but models mostly do what you prompt.",
        ],
        "quote": None,
        "watch": "Robinhood sells these agent products and the accounts they run on.",
        "names": None,
    },
    {
        "id": "retail-sentiment",
        "tags": ["ai-infra", "semis", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "RETAIL BULLISH",
        "title": "Retail bought the dip in chips and AI, and he says software isn't dead",
        "lead": "Robinhood customers see AI as early-cycle, while Tenev expects software to get cheaper and better.",
        "bullets": [
            "The prior Friday was Robinhood's **largest equities trading day ever**; customers bought the dip aggressively in semiconductors and AI-adjacent stocks.",
            "Customers believe chips, memory and infrastructure are \"closer to the beginning than the end\" of the cycle; asked about a bubble, he cites this retail optimism rather than a valuation call.",
            "On software: models won't replace every app; products still matter, with innovation at all layers of the stack.",
            "Software will be much cheaper to create, so more of it will compete for attention, but better and more powerful.",
            "Where AI hasn't reached: healthcare experiences end to end, and robotics and construction, over the next 10 years.",
        ],
        "quote": {"text": "I don't think software is dead.", "cite": "— Vlad Tenev"},
        "watch": "Retail trading figures come from Robinhood's own platform; he gave no valuation view of his own.",
        "names": None,
    },
    {
        "id": "agent-company",
        "tags": ["dev-workflow", "software"],
        "color": "green",
        "badge": "Practice",
        "status": "THE 24/7 EMPLOYEE",
        "title": "Run engineering and marketing as 24/7 agent teams, measured on output",
        "lead": "Robinhood expects each employee to manage autonomous agents and has doubled its shipping pace.",
        "bullets": [
            "Pace: 20-30 new products this year, more than double a year ago and triple two years ago; repeatable agent \"recipes\" for account and money-movement plumbing.",
            "Progression: autocomplete, then agents writing diffs, now agentic teammates in Slack that take jobs and iterate; he codes again himself.",
            "Hand coding is hard to justify; next, code review, testing and deployment get automated, with human review on bigger chunks.",
            "Output \"holy trinity\" for coding: amount of code, correctness (production incidents per PR), and throughput and latency.",
            "Marketing test: run AI and non-AI campaigns side by side on payback, lifetime value and CAC; AI ads look human at launch, then people spot them, and static images beat video.",
            "He wants to see what everyone does now that AI can read the work; every manager now manages human and agent teams.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "leadership",
        "tags": ["mindset", "career"],
        "color": "gray",
        "badge": "Principle",
        "status": "FOUNDER LESSONS",
        "title": "Fire your old self, keep values aligned and move fast",
        "lead": "Tenev's 2022 turnaround came from letting go of past decisions and refusing to fear inconsistency.",
        "bullets": [
            "In 2022 the stock fell from about **$75 a share** a month after IPO to below $7, losing 90% of market value, after two rounds of layoffs.",
            "Exercise: imagine a tough new CEO brought in by the board; it led him to reverse remote-first, announced February 2022.",
            "Fear of looking inconsistent is \"a false fear\"; one or two reversals are normal.",
            "Learned from Elon Musk (do the work, explain the why) and Marc Benioff (V2MOM: values drive the plan and headcount), but copying didn't work; take pieces.",
            "Founder and company values must match or you sound inauthentic; he is executive chairman of Harmonic, where small-company building informs Robinhood.",
            "For startups: speed lets you discard bad ideas fast and avoid failing slowly; persevere, since hard doesn't mean a bad idea.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4B8", "tag": "Markets", "title": "Check whether your AI exposure sits in public stocks or only in private companies before assuming you're participating."},
    {"icon": "\U0001F6E1", "tag": "AI agents", "title": "Connect agents to money through segregated accounts and required approvals, not your main account."},
    {"icon": "\U0001F4A1", "tag": "Investing", "title": "Feed any trading agent your own thesis and data; a generic prompt has no lasting edge."},
    {"icon": "\U0001F4CF", "tag": "Engineering", "title": "Track agent output on code volume, defect rate and throughput together, not token spend alone."},
    {"icon": "\U0001F9ED", "tag": "Leadership", "title": "Ask what a newly hired CEO would reverse, then reverse it without worrying about consistency."},
]

HOT_TAKES = [
    {"take": "if you're not thinking about how to automate your entire software development life cycle, you're probably not going to make it", "cite": "— Vlad Tenev", "why": "Existential claim for companies"},
    {"take": "I don't think software is dead.", "cite": "— Vlad Tenev", "why": "Against the software-is-dead thesis"},
    {"take": "it's very unlikely that there will be alpha in those strategies probably not even now.", "cite": "— Vlad Tenev", "why": "No edge in generic 'make me money' prompts"},
    {"take": "the US equity markets have been the largest engine of wealth creation in human history.", "cite": "— Vlad Tenev", "why": "Superlative about US equities"},
]

CLAIMS = [
    {"who": "Vlad Tenev", "claim": "Companies that do not automate their whole software development lifecycle will be at a disadvantage within a few years.",
     "metric": "software lifecycle automation", "target": "competitive disadvantage if absent", "by": "a few years", "condition": None, "entity": None},
    {"who": "Vlad Tenev", "claim": "Over the next ten years, AI intelligence gets applied to healthcare, robotics and other physical domains it has barely touched.",
     "metric": "AI diffusion to healthcare and robotics", "target": "next 10 years", "by": "2036", "condition": None, "entity": None},
    {"who": "Vlad Tenev", "claim": "Generic \"make me money\" agent strategies will not deliver lasting alpha.",
     "metric": "alpha from generic agent prompts", "target": "unlikely", "by": None, "condition": None, "entity": "Robinhood (HOOD)"},
]

RELATIONS = [
    {"from": "Google (GOOGL)", "rel": "invests_in", "to": "Anthropic", "note": "host says Google owns part of Anthropic"},
    {"from": "Google (GOOGL)", "rel": "invests_in", "to": "SpaceX", "note": "host says Google invested in SpaceX"},
]

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: Tony Robbins' *Money*, Graham Stephan's podcast and the Iced Coffee Hour, a podcast on Home Depot, a Vanity Fair piece on single-person unicorns, Ethan Mollick (next video), the host's recent LinkedIn CEO interview.", "tag": "Sources"},
    {"icon": "\U0001F1E7\U0001F1EC", "title": "Bulgaria's inflation: about 130% in 1991 and about 1,700% a few years later; Tenev's grandparents stored wealth in copper cookware.", "tag": "Macro"},
]

GLOSSARY = [
    {"term": "MCP", "def": "Model Context Protocol, an API-like standard that lets agents such as ChatGPT or Claude connect to a service."},
    {"term": "Agentic loop", "def": "A scheduled instruction set an AI model runs repeatedly, such as a daily 7 a.m. portfolio check."},
    {"term": "Trump accounts", "def": "Accounts that give stock to every child under 18; up to $5,000 per year, owned at 18 as described."},
    {"term": "V2MOM", "def": "Salesforce's planning system, in which company values drive the annual plan and budget."},
]
