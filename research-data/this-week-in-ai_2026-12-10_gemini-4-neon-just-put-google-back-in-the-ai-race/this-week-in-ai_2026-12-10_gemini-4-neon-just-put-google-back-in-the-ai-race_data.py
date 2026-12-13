META = {
    "title": "Gemini 4 Neon Just Put Google Back in the AI Race",
    "channel": "This Week in AI",
    "speakers": "Jason Calacanis, Lon Harris, Eno Reyes (Factory), Andrew Farah (Density)",
    "date": "2026-12-10",
    "video_url": "https://www.youtube.com/watch?v=Mim2RU7zMqo",
    "thread_line": "6 threads · Neon, multi-agent interop, routing economics, who wins, org design, world models",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Gemini 4 Neon puts Google back at the frontier; the panel treats a third strong lab as good for buyers",
    "Orchestrating several bots is turning into overhead, and a new OpenAI/Microsoft/Nvidia/Notion letter promises shared standards",
    "Routers and subsidized $200 plans point to a fight over model margins",
    "Eno Reyes calls OpenAI and Anthropic the IBM and Oracle of a mainframe-era AI; Jason Calacanis was looking at Anthropic as a potential buy at about $80 a share",
    "Firms should organize around outcomes with humans at accountability points; seniority is decoupling from impact",
    "World models and driverless rollouts push the panel into simulation theory; the captured recording ends mid-sentence",
]

THEMES = [
    {
        "id": "neon", "tags": ["ai-infra", "software"], "color": "green",
        "badge": "Confirmed event", "status": "RELEASED NOVEMBER 18, 2026",
        "title": "Gemini 4 Neon beats other mid-tier models and keeps Google in the frontier race",
        "lead": "A mid-tier Google model is drawing frontier-level praise, which strengthens the case for switching models freely.",
        "bullets": [
            "Google's Logan Kilpatrick says **100 trillion** Neon tokens have gone through the Gemini API since the November 18th launch; it is the middle Gemini 4 model at $3 per million input tokens and $15 output",
            "DHH put the value of a $200-a-month Gemini Ultra subscription at $1 million or more; Tim Sweeney and a16z's Martin Casado also praised it, Casado saying he had almost switched fully",
            "Reyes: it outperforms mid-tier Opus 5.5 and OpenAI equivalents, and reminds enterprises that model independence matters",
            "Farah pairs Neon with Opus 5.5 for implementation inside Antigravity, and suggests pointing it at a codebase another model built to see how they differ",
            "Calacanis couldn't tell the difference for knowledge work; Lon Harris says Cursor's dashboard shows only 5-10% of his tasks going to Opus, the rest to Grok",
            "Google also shipped **Nano Banana 3**, which splits an image into editable layers",
        ],
        "quote": {"text": "it is just it's awesome that we have a third player", "cite": "— Andrew Farah"},
        "watch": "Praise is early and largely from social posts and the panel's own first use.",
        "names": [
            {"name": "Google (GOOGL)", "blurb": "Neon puts it at the frontier", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "interop", "tags": ["ai-infra", "dev-workflow"], "color": "amber",
        "badge": "Contested", "status": "STANDARDS LETTER PUBLISHED",
        "title": "Multi-bot overhead meets a shared-standards letter",
        "lead": "Users want agents that share context across vendors, and the panel doubts a new letter is the way there.",
        "bullets": [
            "OpenAI, Microsoft, Nvidia and Notion committed to shared standards for knowledge bases, skills, plugins and instructions, building on MCP, agents.md and agent skills; memories and chat histories stay private",
            "Obsidian CEO Steph Ango objects that API access is only permissioned access; real interoperability is open files such as markdown that you own. Reyes leans the same way and Farah is file over app",
            "Farah: **permissions** are the part worth solving, one place instead of nine logins; Notion's big upside is becoming the database for your context",
            "Calacanis runs Grokbot (upgraded from $100 to $200 a month) and OpenAI's dot in Slack but can't get them to work together; he points to Ando, a multi-bot Slack built by a Thiel fellow",
            "Workaround: let Codex orchestrate other logged-in CLI models; Farah's open-source onboard.computer sets this up without living in a terminal",
            "Reyes: mirroring a human org chart in agents hits a limit because all the context lands on the user; the product opening is an app that hides the orchestration",
        ],
        "quote": {"text": "replicating this org chart that humans have just in AI world sort of has a very fast limit", "cite": "— Eno Reyes"},
        "watch": "Reyes's company Factory sells a model-independent agent harness.",
        "names": [
            {"name": "OpenAI", "blurb": "Co-signed the standards letter", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Microsoft (MSFT)", "blurb": "Co-signed the standards letter", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Nvidia (NVDA)", "blurb": "Co-signed the standards letter", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Notion", "blurb": "Stands to become the context database", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "routing", "tags": ["ai-infra", "finance"], "color": "amber",
        "badge": "Margin pressure", "status": "ROUTERS VS SUBSIDIZED PLANS",
        "title": "Model routers and subsidized plans set up a fight over margin",
        "lead": "Flat-fee plans sell far more inference than they charge for, while routers make models easier to swap.",
        "bullets": [
            "Perplexity's orchestrator API, launched November 17th, offers 45+ models with no platform fee; Aravind Srinivas reports 8.59 trillion tokens in 18 days, a ~15 trillion monthly pace, 11% weekly growth and 6x the active organizations",
            "A $200 plan carries roughly **$6,000-12,000** of API-priced usage a month (Reyes later cites close to $20,000); heavy users are paid for by light ones, and Farah holds three such plans",
            "Reyes: Anthropic's IPO documents show 80-90% margin on the API, so $200 could cover near $1,000 of list-price inference at breakeven; OpenAI has a $500 plan",
            "Farah: app-layer **auto** routing can send cheap tasks to Haiku and keep the spread; OpenRouter, which Stripe bought, is different because builders choose the model on one key",
            "Reyes: app-layer aggregators will force models to price at the nearest comparable, with local and open models speeding it up",
            "Calacanis found a Thinking Machines model too slow on a new 256GB Mac Studio; he can see $500-1,000 a month per employee being fine, and wonders when the subsidies end",
        ],
        "quote": {"text": "auto obscures a little bit", "cite": "— Andrew Farah"},
        "watch": "Reyes says the real subsidy numbers haven't been precisely described; the plan-value figures are estimates.",
        "names": [
            {"name": "Perplexity", "blurb": "Launched an orchestrator API across 45+ models", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None},
            {"name": "OpenRouter", "blurb": "One API key to many models; bought by Stripe", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "Stripe", "blurb": "Acquired OpenRouter", "stance": "POSITIVE VIEW", "conviction": "Low", "horizon": None},
        ],
    },
    {
        "id": "who-wins", "tags": ["ai-infra", "finance", "software"], "color": "amber",
        "badge": "Contested", "status": "WHERE VALUE ACCRUES",
        "title": "Are OpenAI and Anthropic the next hyperscalers, the next IBM, or the last company?",
        "lead": "The panel splits on whether today's labs keep the value as models commoditize.",
        "bullets": [
            "Calacanis on Anthropic at about $80 a share: $300-400 billion revenue at a 20-30% margin could support **$3 trillion** at 30x earnings, but OpenAI might commoditize Claude as Claude is commoditizing Microsoft's tools",
            "Reyes: the Microsoft, Google and Amazon of AI aren't crowned yet and will be aggregators; labs may shift to bio, science and math (a next GLP-1) as office and coding work gets margin-crushed",
            "Farah disagrees: it is a clunky first-iPhone moment with compounding effects; with internal models and perhaps 40% (up to 70% by some estimates) of Anthropic's token spend internal, per a Situational Awareness filing, they are going after Apple's share",
            "Reyes counters that internal models are only weeks ahead, competition forces release, and Dario's race to the top keeps others within about a month",
            "Calacanis predicts Anthropic email, Slack and OS rivals, floating Claude laptops in 2028, pointing to DHH writing firmware on demand in Omarchy",
            "Reyes: Microsoft has the products (Copilot, Copilot Cowork, GitHub Copilot) but lost mindshare on branding; its likely play is the layer around others' models",
            "Farah: engineering was called dead about 60 days after Opus 4.5 a year ago; some of Farah's engineers haven't written code in nine months, and nobody would now choose that model",
        ],
        "quote": {"text": "we're still in my mind in the mainframe era of AI", "cite": "— Eno Reyes"},
        "watch": "Anthropic IPO and revenue figures are the panel's own math and recollection.",
        "names": [
            {"name": "Anthropic (ANT)", "blurb": "Calacanis weighed buying at ~$80", "stance": "WATCHING", "conviction": "Low", "horizon": None},
            {"name": "Apple (AAPL)", "blurb": "Farah thinks AI labs are after its market share", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "IBM (IBM)", "blurb": "Reyes's analogy for today's labs", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Oracle (ORCL)", "blurb": "Reyes's analogy for today's labs", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Amazon (AMZN)", "blurb": "Possible place value accrues via cloud", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "org-design", "tags": ["career", "dev-workflow"], "color": "green",
        "badge": "Framework", "status": "OUTCOME-BASED ORGS",
        "title": "Organize around outcomes, not agents dressed as employees",
        "lead": "Humans hold accountability and ambition while agents fill the gap to the goal.",
        "bullets": [
            "Reyes: pitching agents as AI engineers or AI finance partners copies a structure built for human limits; assemble teams around a launch and allocate inference to outcomes. Large banks (GSIBs), telcos and healthcare firms see it coming without a first step",
            "Accountability stays human, citing an old IBM poster that a computer must never make a management decision; agents can be traced and priced far better than people, which unsettles the theory of the firm",
            "Farah's **ambition machines**: the skill is describing end states and asking good questions; Sutton's Bitter Lesson says over-restrictive harnesses underperform the vanilla model, so give staff near-limitless frontier access",
            "Sprawl is real: three people vibe-code the same VC intro tool, so Calacanis assigned a CTO to direct traffic; Farah's rule is no **slop grenades**, own outcomes end to end",
            "A Density junior accountant turned senior accountant now builds internal tools and will never be an accountant again",
            "Harris now hires for passion and chemistry over task skill; Calacanis says seniority no longer correlates with impact, straining venture carry tiers that double by rank",
            "Calacanis caught a mouse jiggler by feeding monitoring-software data to Grok, and let the person go",
        ],
        "quote": {"text": "I essentially believe that humans are becoming ambition machines", "cite": "— Andrew Farah"},
        "watch": "Reyes adds that domain vocabulary (design especially) still separates great output from median.",
        "names": [
            {"name": "Factory", "blurb": "Reyes's coding-agent company, run by outcomes", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Density", "blurb": "Farah's occupancy-sensor company", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "world-models", "tags": ["robotics", "ai-infra"], "color": "gray",
        "badge": "Speculative", "status": "THINGS ARE GETTING STRANGE",
        "title": "World models, driverless rollout and the simulation question",
        "lead": "Real-time generated worlds are becoming buildable by small teams, and the panel takes it to the edge of philosophy.",
        "bullets": [
            "A weird fantasy AI video passed **15 million views**; Farah believes its artist filmed their own facial performances and fed them in, a solo feat that was out of reach a few years ago",
            "Korean students built an open-source world model of Seoul; Tesla and Waymo spent 20 years on what people now build in the open",
            "Calacanis: Nuro, Avride, May Mobility, BYD and others now run driverless cars with no major accident heard; Calacanis still holds some Uber stake plus other self-driving investments and Zipline",
            "Farah expects a new gaming medium with the player as protagonist, immersive and possibly very dystopian (Ready Player One, entertainment to death), though Farah doesn't expect that end",
            "Math results now arrive too big to read (the panel mentions about 250,000 pages), which Calacanis and Reyes link to AI-era religion, as in Asimov's The Last Question",
            "Calacanis puts simulation odds at **50/50**; Farah's P doom is negative 100 because humans are asking who made us; Reyes wonders whether physics or immersive simulation arrives first (a Fermi paradox answer)",
        ],
        "quote": {"text": "Like it's getting strange", "cite": "— Jason Calacanis"},
        "watch": "Calacanis holds stakes in Uber and self-driving companies.",
        "names": [
            {"name": "Tesla (TSLA)", "blurb": "Builds a real-time world model from its cameras", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Uber (UBER)", "blurb": "Calacanis still holds some stake", "stance": "OWNS", "conviction": "None", "horizon": None},
            {"name": "Zipline", "blurb": "Calacanis is invested", "stance": "OWNS", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F501", "tag": "AI tooling", "title": "Keep your stack model-independent and your context in plain files you own"},
    {"icon": "\U0001F9EA", "tag": "Models", "title": "Test each frontier model on real work instead of trusting auto routing"},
    {"icon": "\U0001F4B8", "tag": "Costs", "title": "Plan for flat-fee subsidies to shrink before building budgets on them"},
    {"icon": "\U0001F3AF", "tag": "Management", "title": "Name a human owner for each outcome and point agents at it"},
    {"icon": "\U0001F6A6", "tag": "Engineering", "title": "Assign one person to coordinate vibe-coded tools before they multiply"},
    {"icon": "\U0001F4C8", "tag": "Markets", "title": "Watch whether value accrues to labs, clouds or app-layer aggregators"},
]

HOT_TAKES = [
    {"take": "OpenAI and Anthropic in my mind are IBM and Oracle.", "cite": "— Eno Reyes", "why": "Says today's leaders are not the eventual winners"},
    {"take": "I think they are trying to be the last company of all time.", "cite": "— Jason Calacanis", "why": "Sweeping claim about Anthropic's ambition"},
    {"take": "Those secret models that they have are probably only a couple of weeks beyond", "cite": "— Eno Reyes", "why": "Dismisses the runaway-lead thesis"},
    {"take": "it's no longer correlated with productivity", "cite": "— Jason Calacanis (on seniority)", "why": "Cuts against career ladders"},
    {"take": "I literally put it at 50/50 right now that we live in some sort of a simulation", "cite": "— Jason Calacanis", "why": "Puts a number on it"},
    {"take": "my P doom is negative 100", "cite": "— Andrew Farah", "why": "Extreme optimism against AI-risk consensus"},
]

CLAIMS = [
    {"who": "Jason Calacanis", "claim": "Anthropic could reach $300-400B revenue and be worth about $3 trillion at 30x earnings", "metric": "revenue", "target": "$300-400B", "by": None, "condition": "20-30% margin", "entity": "Anthropic (ANT)"},
    {"who": "Andrew Farah", "claim": "A major lab will ship a model that tops Neon", "metric": "model quality", "target": "tops Neon", "by": "2026-12", "condition": None, "entity": "Google (GOOGL)"},
    {"who": "Jason Calacanis", "claim": "Anthropic will launch Claude-branded laptops along with email, Slack and OS rivals", "metric": "product launch", "target": "Claude laptops", "by": "2028", "condition": None, "entity": "Anthropic (ANT)"},
    {"who": "Eno Reyes", "claim": "The defining AI-era companies will emerge as aggregators", "metric": "market structure", "target": "aggregators", "by": "next couple years", "condition": None, "entity": None},
    {"who": "Eno Reyes", "claim": "Model prices will be pushed down to the nearest comparable model", "metric": "model margin", "target": "compressed", "by": None, "condition": "aggregators and auto routing mature", "entity": None},
    {"who": "Eno Reyes", "claim": "Research and scientific discovery become the labs' most profitable work", "metric": "profit mix", "target": "research first", "by": None, "condition": "labs find GLP-1-scale discoveries", "entity": "Anthropic (ANT)"},
    {"who": "Andrew Farah", "claim": "Games where you are materially the protagonist become a new medium", "metric": "new medium", "target": "player-as-protagonist games", "by": None, "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "Stripe", "rel": "acquires", "to": "OpenRouter", "note": "Stated by the panel"},
    {"from": "OpenAI", "rel": "partners_with", "to": "Microsoft (MSFT)", "note": "Joint standards letter"},
    {"from": "OpenAI", "rel": "partners_with", "to": "Nvidia (NVDA)", "note": "Joint standards letter"},
    {"from": "OpenAI", "rel": "partners_with", "to": "Notion", "note": "Joint standards letter"},
]

OTHER_NEWS = [
    {"icon": "\U0001F310", "title": "Elon Musk could open-source Grok if xAI stays around fourth place, Calacanis speculates", "tag": "Models"},
    {"icon": "\U0001F9E9", "title": "DoorDash and Uber have built their own orchestration layers, Calacanis says, a possible threat to frontier model companies", "tag": "Enterprise"},
    {"icon": "\U0001F3AC", "title": "Calacanis made a Blade Runner clip of himself from a headshot in under a minute, likely with Omni and Nano Banana", "tag": "Media"},
    {"icon": "\U0001F4DA", "title": "Referenced: Richard Sutton's Bitter Lesson, Dwarkesh, FX's Devs, Star Trek, and Reyes's note that Factory began three and a half years ago after watching people copy code out of ChatGPT", "tag": "Sources"},
    {"icon": "\U0000231B", "title": "Calacanis: going from pre-internet to post-AI happens only once; Gen X and Millennials lived it", "tag": "Culture"},
    {"icon": "\U00002702", "title": "The captured recording ends mid-sentence", "tag": "Note"},
]

GLOSSARY = [
    {"term": "Harness", "def": "The software around a model that runs tools, manages context and drives agent loops."},
    {"term": "Orchestrator", "def": "A lead agent or service that assigns work across other agents or models."},
    {"term": "Auto routing", "def": "The app picks which model handles each request."},
    {"term": "World model", "def": "A model that generates or predicts an interactive 3D environment."},
    {"term": "Slop grenade", "def": "Unchecked AI output tossed to someone else to clean up."},
    {"term": "P doom", "def": "A person's estimated probability of catastrophic outcomes from AI."},
]
