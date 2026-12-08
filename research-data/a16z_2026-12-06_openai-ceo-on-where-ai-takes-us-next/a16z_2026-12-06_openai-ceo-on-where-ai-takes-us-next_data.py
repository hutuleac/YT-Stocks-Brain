META = {
    "title": "OpenAI CEO on Where AI Takes Us Next",
    "channel": "a16z",
    "speakers": "Sam Altman, a16z hosts",
    "date": "2026-12-06",
    "video_url": "https://youtu.be/oXqDllZfe5g",
    "thread_line": "6 threads · encryption · capability limits · science and swarms · prediction and investing · abundance · public sentiment",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "OpenAI joined seven other companies calling for a faster move to post-quantum encryption; Altman knows of no immediate crisis but expects models to find serious flaws.",
    "Altman, a self-described natural born accelerationist, now wants common limits on how far automated AI research can go.",
    "He calls large agent swarms a new scaling vector: 10,000 coordinated agents on one math problem.",
    "He expects token spend to rise for everyone and probably stay power-law shaped.",
    "He cannot make a confident prediction about 2029; and says that, if still investing, he would not want capital locked up for 10 years.",
    "He expects AI to be massively deflationary and says the industry's pitch to Americans has been wrong.",
]


def n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


THEMES = [
    {
        "id": "encryption", "color": "amber", "badge": "Urgent", "status": "Joint statement issued",
        "tags": ["policy", "software"],
        "title": "Encryption: start the post-quantum move now",
        "lead": "Altman expects math-capable models to break parts of current cryptography, and wants the government to run the response.",
        "bullets": [
            "OpenAI joined **seven other companies**; Altman expects many models worldwide to get very good at math.",
            "Labs with advanced math models should work with the government on more robust encryption.",
            "Government will decide where the work happens, how algorithms are verified and who sees what when.",
            "A host: today's encryption is unproven, only uncracked; the danger is wrecking it before a replacement is in place.",
            "Altman: securing and attacking overlap, though new classes of algorithm may sidestep some of it. He is now agnostic on whether a model could prove something uncrackable.",
        ],
        "quote": {"text": "I don't know of an impending immediate crisis.", "cite": "— Sam Altman"},
        "watch": None,
        "names": [n("OpenAI", "One of eight companies backing a faster post-quantum shift")],
    },
    {
        "id": "limits", "color": "amber", "badge": "Contested", "status": "Proposal being drafted",
        "tags": ["policy", "ai-infra"],
        "title": "A cap on model capability and on self-improvement",
        "lead": "Altman wants common limits, tied to safety and to the gap between human and model intelligence.",
        "bullets": [
            "OpenAI published its models' perplexity numbers, then proposed a **perplexity cap** gated on safety concerns; it is not yet discussing this with other labs.",
            "Not a permanent ceiling: people may get smarter through better explanations, biology or neural interfaces.",
            "Two principles: people stay in control of the future, and power does not concentrate in one model, company or person. That means several frontier companies, with open source as part.",
            "He is open-minded but unconvinced by a proposal to release models publicly before using them for automated AI research.",
            "He relays Demis saying there is so much to get without going down the self-improvement path.",
            "Altman: public discourse has been too sci-fi; boring misuse can do serious damage now.",
        ],
        "quote": {"text": "my confidence interval on we pushed the button on full RSI and nothing goes wrong for people is not super high", "cite": "— Sam Altman"},
        "watch": "The proposal comes from a lab that would be bound by, and help shape, the limit.",
        "names": None,
    },
    {
        "id": "science-swarms", "color": "green", "badge": "High conviction", "status": "Swarms in use on math",
        "tags": ["ai-infra", "biotech", "robotics"],
        "title": "Discovery: swarms, math now, other sciences next",
        "lead": "Coordinated agent teams let far more compute go productively into one problem.",
        "bullets": [
            "Altman calls swarms a new, additional scaling-law vector, possibly with good alignment properties: **10,000 agents**, no leader, no ego, quick to drop weak ideas.",
            "He says experts did not expect this year's math results; he cites 10-million-plus lines of Lean verification produced in hours.",
            "He expects big progress in biology and medicine, but has no strong view on how much physical data loops slow it.",
            "The next models' trait, he says: heavy compute plus a data loop to invent things, from chips and kernels to sci-fi ideas.",
            "Astra's robotics ability surprised both sides; a host said it gave a16z real pause. World Labs ended up selling to AMD.",
            "Robotics gets its ChatGPT moment when people can give a robot a task and watch it happen, even over a live stream.",
        ],
        "quote": {"text": "we are on the eve of the singularity", "cite": "— Sam Altman"},
        "watch": None,
        "names": [
            n("AMD (AMD)", "Bought World Labs, per the a16z host"),
            n("World Labs", "a16z robotics-related investment that ended up selling"),
        ],
    },
    {
        "id": "economy", "color": "amber", "badge": "Mixed", "status": "Wide spread of outcomes",
        "tags": ["ai-infra", "finance"],
        "title": "Spend, forecasts and investing when the horizon shrinks",
        "lead": "Usage should rise everywhere, but long-range pricing is getting harder.",
        "bullets": [
            "A host's figures: Stripe spends about 1% on tokens, the average company 0.1%, labs double digits.",
            "Altman: light users will use much more, frontier users far more still; science at 100 or 1,000 years per year needs huge compute, so it stays power-law-ish.",
            "On Wall Street bubble fear versus lab-commodity or labs-take-all views, he sees some truth in each; even existing chips could end up worth more or less.",
            "He thinks data-center capacity constraints will ease.",
            "A host: M&A is way up as exposed companies merge to survive, the so-called SaaSpocalypse has a longer runway than perceived, and returns and exits have been better.",
            "Altman points to three-founder startups running large agent fleets as a preview of company shape.",
        ],
        "quote": {"text": "I feel very uncomfortable by having my capital locked up for 10 years because I can't make these long-term predictions anymore.", "cite": "— Sam Altman"},
        "watch": "Altman sells the models and compute demand he is forecasting.",
        "names": [n("Stripe", "About 1% spend on tokens, per a host")],
    },
    {
        "id": "abundance", "color": "green", "badge": "Positive", "status": "Long-range view",
        "tags": ["biotech", "career"],
        "title": "Deflation, health and work",
        "lead": "Altman expects people to get far richer even if GDP stops measuring it.",
        "bullets": [
            "AI is **massively deflationary**; GDP may fall while quality of life rises a lot.",
            "He expects colds and flu to be over, and pointless toil such as 90-minute commutes to look absurd.",
            "He likens it to the Renaissance more than the Industrial Revolution, if things go well.",
            "Anyone from a child to an 85-year-old can get value quickly with voice mode, easier than any earlier technology.",
            "People will still want people; he does not think the world wants AI influencers, but hopes human work keeps utility beyond care and entertainment.",
        ],
        "quote": {"text": "I don't think life is meant to be easy.", "cite": "— Sam Altman"},
        "watch": None,
        "names": None,
    },
    {
        "id": "sentiment", "color": "red", "badge": "Red flag", "status": "US sentiment low",
        "tags": ["policy", "mindset"],
        "title": "Why Americans are cold on AI, and staying sane",
        "lead": "The pitch of wealth in exchange for agency is the wrong direction, not just bad messaging.",
        "bullets": [
            "A chart he saw and has not checked: richer, more individualist countries like AI less; people with little to lose see more to gain.",
            "A host: Mexico spends 2.5% of GDP on healthcare on a quarter of US GDP and is working on an AI doctor.",
            "His fix: show a positive-sum world where people use AI and still push things in big directions with their own work.",
            "Operating advice: stay pragmatic and centrist, avoid extremes and wild swings, and say how plans change at each capability level.",
        ],
        "quote": {"text": "The thing you need to succeed is you just need to not go crazy.", "cite": "— Sam Altman, quoting someone close to him"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"title": "Inventory what depends on current encryption and plan the post-quantum move.", "tag": "Security"},
    {"title": "Watch for OpenAI's specific capability-cap proposal and whether other labs sign on.", "tag": "Policy"},
    {"title": "Stress-test 10-year theses against fast obsolescence.", "tag": "Investing"},
    {"title": "Scope problems that were too hard before agent swarms.", "tag": "AI"},
    {"title": "Judge robotics demos by whether you can set the task yourself.", "tag": "Robotics"},
]

CLAIMS = [
    {"who": "Sam Altman", "claim": "Math-capable models will find serious flaws in current cryptographic systems.", "metric": "cryptographic flaws", "target": "serious flaws found", "by": None, "condition": None, "entity": None},
    {"who": "Sam Altman", "claim": "AI will make big progress in biology, medicine and science next year.", "metric": "scientific progress", "target": "big", "by": "2027", "condition": None, "entity": None},
    {"who": "Sam Altman", "claim": "Data-center capacity constraints will ease.", "metric": "data-center capacity", "target": "eases", "by": None, "condition": None, "entity": None},
    {"who": "Sam Altman", "claim": "AI will be massively deflationary and GDP may go down while quality of life rises.", "metric": "GDP / prices", "target": "deflation", "by": None, "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "AMD (AMD)", "rel": "acquires", "to": "World Labs", "note": None},
]

HOT_TAKES = [
    {"take": "I think the SF crowd is right that we are on the eve of the singularity.", "cite": "— Sam Altman", "why": "Dated-in-spirit call."},
    {"take": "the public discourse has mostly been too sci-fi and not enough boring.", "cite": "— Sam Altman", "why": "Contrarian on risk framing."},
    {"take": "I don't think the world wants to watch AI influencers", "cite": "— Sam Altman", "why": "Falsifiable consumer call."},
    {"take": "I think we are going to need common limits about how fast and how far that is allowed to go.", "cite": "— Sam Altman", "why": "Accelerationist asking for limits."},
    {"take": "I don't feel like I can make a super confident prediction about 2029.", "cite": "— Sam Altman", "why": "Admits the horizon."},
]

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Post-quantum encryption", "def": "Cryptography designed to resist attacks by quantum computers."},
    {"term": "RSI", "def": "Recursive self-improvement: AI doing the research that produces better AI."},
    {"term": "Agent swarm", "def": "Many AI agents coordinating on one problem in a fairly decentralised way."},
    {"term": "Lean", "def": "A language for machine-checked mathematical proofs."},
]
