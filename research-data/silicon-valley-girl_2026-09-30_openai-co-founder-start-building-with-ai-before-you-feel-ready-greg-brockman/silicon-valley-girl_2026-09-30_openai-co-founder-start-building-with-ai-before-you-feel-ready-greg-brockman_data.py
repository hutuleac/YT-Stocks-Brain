META = {
    "title": "OpenAI Co-Founder: Start Building With AI Before You Feel Ready | Greg Brockman",
    "channel": "Silicon Valley Girl",
    "speakers": "Greg Brockman (guest, co-founder of OpenAI), host (Silicon Valley Girl)",
    "date": "2026-09-30",
    "video_url": "https://www.youtube.com/watch?v=qy8Gr27yLMk",
    "thread_line": "5 threads · simple proactive agents · building without being a programmer · what stays defensible · how OpenAI uses agents internally · how to start and stay in control",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Brockman says the missing piece is applications: users who find three use cases become power users, but getting there is hard.",
    "He wants AI with no buttons, sliders or model pickers; one you talk to that proactively drafts answers and asks you to approve.",
    "He no longer writes software; he directs an AI. He dates the coding-agent era to the end of 2025, when AI went from 20% to 80% of software production.",
    "He expects \"a massive renaissance of entrepreneurship\", kicking in over the next year to two years.",
    "Defensible products scale as models get smarter; those that work around model limits are not durable.",
    "At OpenAI, token usage is a proxy for productivity; an internal outage makes people say they can't work.",
    "Advice: start small, automate after doing something five times, keep accountability with the human, and keep humans in control.",
]

THEMES = [
    {
        "id": "simple-proactive",
        "tags": ["software", "consumer"],
        "color": "green",
        "badge": "Recommendation",
        "status": "THE APPLICATION GAP",
        "title": "People want simplicity and a proactive agent, not buttons and model pickers",
        "lead": "Models are capable, but most users stop short; Brockman says the next step is an assistant that suggests and acts.",
        "bullets": [
            "ChatGPT has **1.2 billion weekly active users** and about 300 million weekly health queries, yet most use cases only scratch the surface.",
            "Retention signal: people who find three different uses become power users, but reaching three is hard (\"what's the magic thing?\").",
            "He wants AI to say what else it could do for you, with no buttons, sliders or model pickers: \"That's not the AI we were promised\".",
            "Proactive example: a drafted answer to an ignored email, with research done, awaiting approval.",
            "Voice mode now connects to tools, so you can ask about your schedule or how to free time for deep thought.",
            "Brockman's advice for discovery: push the AI to do something slightly more ambitious than it has for you before.",
        ],
        "quote": {"text": "You don't want an interface that has buttons and sliders and model pickers.", "cite": "— Greg Brockman"},
        "watch": "Brockman co-founded OpenAI, whose products and metrics he describes.",
        "names": None,
    },
    {
        "id": "building-without-code",
        "tags": ["dev-workflow", "consumer"],
        "color": "green",
        "badge": "Personal story",
        "status": "EVERYONE CAN BUILD",
        "title": "He directs AI instead of writing software, and small businesses are starting faster",
        "lead": "Coding agents arrived at the end of 2025, and the same capability now lets non-programmers build real things.",
        "bullets": [
            "\"I don't write software anymore. I direct an AI for it to write software.\" Models are now better at it than anyone he knows.",
            "He dates the coding-agent era to late 2025, when AI went from **20% to 80%** of software production, with 2022 as the earlier chat moment.",
            "A friend used Astra to produce CAD plans for a guest house and took them to a contractor; it is being built.",
            "The host demoed a personal app that researches guests, suggests questions and a title and thumbnail; each of her episodes still takes at least 40 hours, after 12 years.",
            "Small businesses: owners have a PhD-level \"business consultant\" in their pocket; a watch-store owner who said AI was no use ended up with a website and a story page for each watch.",
            "Two blind brothers use ChatGPT daily, even to find the right cable port on a computer.",
            "He expects a \"massive renaissance of entrepreneurship\" over the next year to two years, and the line between enterprise and consumer sales to blur as AI scales relationships.",
        ],
        "quote": {"text": "We're going to see this massive renaissance of entrepreneurship.", "cite": "— Greg Brockman"},
        "watch": None,
        "names": None,
    },
    {
        "id": "durability",
        "tags": ["software", "career"],
        "color": "amber",
        "badge": "Framework",
        "status": "WHAT STAYS DEFENSIBLE",
        "title": "Build what scales with smarter models and rests on domain insight",
        "lead": "Work that patches model limits fades; understanding stakeholders and a problem deeply becomes more valuable.",
        "bullets": [
            "Some activities scale as models improve; others work around limitations and are hard to keep durable.",
            "Each capability level suggests a new interface; he sees an era of the personalised agent, citing Dots, launched by OpenAI.",
            "Differentiation comes from understanding the problem and users: education has teachers, parents, students and administrators; hospitals have patients, doctors, admins and insurers.",
            "The language or framework \"was never what the barrier should have been\".",
            "He sees the economy as fractal: in every sector there is low-hanging fruit and suboptimality, and hybrid fields like edtech mash disciplines.",
            "The host noted recent YC batches are about 60% B2B; he thinks a company will become \"less well-defined\".",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "openai-internal",
        "tags": ["dev-workflow", "ai-infra"],
        "color": "green",
        "badge": "Confirmed practice",
        "status": "HOW OPENAI USES AGENTS",
        "title": "Morning briefing agents have depth, tokens are a proxy, and compute goes at big problems",
        "lead": "Inside OpenAI, agents answer metrics questions and handle workflows, with token usage tracked as a rough productivity signal.",
        "bullets": [
            "Briefing agents have levels: a summary, then pending items in priority order, then researched strategy; next, an agent that contacts people and only asks you to approve a purchase order.",
            "With computer use, his agent answers business-metric questions by querying the data warehouse; at Stripe the same took a data team a week.",
            "OpenAI publishes work correlating token usage with lines of code, commits and PRs, all imperfect proxies.",
            "Real signal: during a two-hour internal outage people say they can't work, though they had nothing like it six months earlier.",
            "\"Token maxing\" is clearly not the objective, but without optimising it productivity tracks tokens; there are leaderboards.",
            "Finance has gone AI-first and closes the books much faster; comms uses Codex to handle event seating and dietary needs.",
            "A big compute push on the Navier-Stokes millennium problem used about 10,000 agents for some days, creating new knowledge.",
        ],
        "quote": None,
        "watch": "All usage claims are OpenAI's own.",
        "names": None,
    },
    {
        "id": "start-small",
        "tags": ["dev-workflow", "mindset"],
        "color": "gray",
        "badge": "Recommendation",
        "status": "START THIS WEEKEND",
        "title": "Start small, automate after five repeats, and keep humans in control",
        "lead": "His weekend plan is a small recurring task on a connected agent, with accountability staying with you.",
        "bullets": [
            "Tackle the \"white page problem\" by typing something random and iterating; pick a small pain point like an ignored email.",
            "Do the task manually a few times, then automate it, like the software maxim to automate once you've done something about **five times**.",
            "One-hour weekend plan: sign up for Dots (it has its own cloud computer and optional local access), connect context, text it, and give it a recurring task.",
            "He says accountability stays with the business owner, so stay deep on the details.",
            "OpenAI's rule: humans remain in control, goals come from people, with guardrails, trust and oversight.",
            "Future: AIs will represent you and companies will have their own, needing trustworthy, observable infrastructure.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F4AC", "tag": "Product", "title": "Design AI for talking and suggesting, and hide models, sliders and settings."},
    {"icon": "\U0001F6E0", "tag": "AI workflow", "title": "Use an agent on one real pain point manually first, then automate it after about five repeats."},
    {"icon": "\U0001F3D7", "tag": "Strategy", "title": "Build in areas that improve as models improve, grounded in a specific industry's stakeholders."},
    {"icon": "\U0001F4CA", "tag": "Management", "title": "Track token use as a rough proxy for productivity, alongside real output."},
    {"icon": "\U0001F9ED", "tag": "Business", "title": "Ask what you would put the world's best programmer on, then try it with an agent."},
]

HOT_TAKES = [
    {"take": "I don't write software anymore. I direct an AI for it to write software.", "cite": "— Greg Brockman", "why": "Declares he has stopped coding"},
    {"take": "the answer to being ambitious enough will always be no because there's always more we can do", "cite": "— Greg Brockman", "why": "No ceiling on ambition"},
    {"take": "We're going to see this massive renaissance of entrepreneurship.", "cite": "— Greg Brockman", "why": "Dated prediction (1-2 years)"},
    {"take": "You don't want an interface that has buttons and sliders and model pickers.", "cite": "— Greg Brockman", "why": "Dismisses current AI interfaces"},
]

CLAIMS = [
    {"who": "Greg Brockman", "claim": "A massive renaissance of entrepreneurship will kick in over the next year to two years.",
     "metric": "AI-enabled entrepreneurship", "target": "massive renaissance", "by": "1-2 years", "condition": None, "entity": None},
    {"who": "Greg Brockman", "claim": "A proactive agent that contacts people and only needs your approval, such as for a purchase order, is coming.",
     "metric": "proactive agent capability", "target": "agent handles outreach, user approves", "by": None, "condition": None, "entity": None},
    {"who": "Greg Brockman", "claim": "In late 2025 AI moved from about 20% to about 80% of software production.",
     "metric": "AI share of software production", "target": "20% to 80%", "by": "2025-12", "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: a Nobel Prize-winning economist (the host's prior guest) on the gap between models and applications; the host's earlier Y Combinator batch observation; Stripe (Brockman's former employer).", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Dots (as spoken)", "def": "OpenAI's personalised cloud agent, with its own cloud computer, optional local access and tool connectors."},
    {"term": "Token maxing", "def": "Pushing token use as a goal; Brockman calls it a proxy for productivity, not an objective."},
    {"term": "White page problem", "def": "Not knowing where to start with an open-ended AI assistant."},
]
