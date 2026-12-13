META = {
    "title": "Linear CEO on Why Software Factories Miss the Point | Karri Saarinen",
    "channel": "Peter Yang",
    "speakers": "Karri Saarinen (Linear co-founder and CEO), Peter Yang (host)",
    "date": "2026-12-13",
    "video_url": "https://youtu.be/i2dEwBIu6-E",
    "thread_line": "5 threads · automation vs software factories, product bloat, human attention, Linear's workbench, build vs buy",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Karri Saarinen reframes the **software factory** as plain automation: a trigger, work comes in, something happens to it.",
    "Start with annoying recurring maintenance, such as bug fixing and removing unused feature flags, not with building the whole product.",
    "A modern company should look like a **foundry**: some machinery and pipelines, with people still shaping the hard pieces.",
    "Additive changes are easy; every feature adds complexity cost, and changing what already exists is where the responsibility sits.",
    "Speed means organisations are being **DDoSed internally**: leaders struggle to steer work that now ships before they see it.",
    "Linear announced a **workbench**, an agent orchestration environment that ties agent work to projects, issues and customer feedback.",
    "He expects a pendulum swing away from building all your own tooling.",
]

THEMES = [
    {
        "id": "factory-vs-foundry",
        "tags": ["dev-workflow", "software"],
        "color": "green",
        "badge": "Framework",
        "status": "AUTOMATE THE CHORES FIRST",
        "title": "Software factory is just automation; a foundry is the better picture",
        "lead": "Automate frequent, painful tasks and keep people shaping the rest.",
        "bullets": [
            "Linear runs a **bug-fixing factory**: automation that investigates, fixes and verifies.",
            "A code-maintenance job scans for unused feature flags, checks Datadog, opens a PR and asks the owner before removing.",
            "One factory building a whole product: he is not sure it is feasible or a good idea right now.",
            "Software is never the same thing twice, so the conveyor-belt image rubs people the wrong way.",
            "His analogy: a glass company with tooling still **hand-blows** the designs too complicated to automate.",
            "Some work is so specific that a manual prompt beats building a pipeline.",
        ],
        "quote": {"text": "I think software is a lot of times like that. Yeah. You could technically automate anything, but is it actually worthwhile?", "cite": "— Karri Saarinen"},
        "watch": "He runs a company selling tools for this workflow and was speaking at its first conference, Orbit.",
        "names": [{"name": "Linear", "blurb": "Product development tool; runs its own bug-fix and maintenance automations", "stance": "OWNS", "conviction": "High", "horizon": None}],
    },
    {
        "id": "product-bloat",
        "tags": ["software", "dev-workflow"],
        "color": "amber",
        "badge": "Structural critique",
        "status": "EASY TO ADD, HARD TO CHANGE",
        "title": "Cheap features make bloat the real cost",
        "lead": "A great product is a curated, cohesive whole, not a collection of features.",
        "bullets": [
            "Peter Yang: don't ship new features without a human in the loop; bug reports and performance work can be automated.",
            "Saarinen built a comment tool in a personal email client that files feedback into Linear triage, where automation picks it up.",
            "The most common complaint about long-lived products is **too complex**; people say it about Linear too.",
            "Adding feels fun because the responsibility arrives later; changing existing behaviour can break workflows.",
            "Risk scales with reach: a navigation change hits 100% of users, a tweak in a small menu maybe 1%.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "internal-ddos",
        "tags": ["career", "dev-workflow"],
        "color": "amber",
        "badge": "Cautionary tale",
        "status": "ATTENTION IS THE CONSTRAINT",
        "title": "Agent speed is DDoSing organisations from inside",
        "lead": "Leaders now have to set direction before the work, because reviewing afterwards is too late.",
        "bullets": [
            "Big companies used to be slow enough for leadership to steer; work now moves too fast for that.",
            "Leadership emphasis should shift to values, guidance and what comes next month or next week.",
            "He has agents watch projects he cares about and send short daily updates in a format he picks.",
            "People running many agents end the day unsure what they accomplished; checked-off lists restore that sense.",
        ],
        "quote": {"text": "the organizations are being DDoSed internally because there's so much activity", "cite": "— Karri Saarinen"},
        "watch": None,
        "names": None,
    },
    {
        "id": "linear-workbench",
        "tags": ["software", "dev-workflow"],
        "color": "gray",
        "badge": "Product announcement",
        "status": "ANNOUNCED AT ORBIT",
        "title": "Linear's workbench puts tracking and doing in one place",
        "lead": "His bet: context matters only when it arrives with the work, for the right person at the right time.",
        "bullets": [
            "The **workbench** is an agent orchestration environment built to make the most of human attention.",
            "Project context and user feedback feed the workbench; issues, updates and projects update from the work.",
            "Issue tracking as a heavy process is dead: some customers run bugs through 40 states when the fix takes five minutes.",
            "The code review agent checks beyond the code: earlier reverted attempts and other projects a change would derail.",
            "Guide agents writing into Linear: a short human-readable description first, their extra notes in a hidden section.",
            "Linear stays opinionated because flexible shared tools grow messier with company size; some company-specific flexibility may come.",
        ],
        "quote": {"text": "I hate the word context because it's so vague", "cite": "— Karri Saarinen"},
        "watch": "Vendor's own description of a product announced the same day; no usage results given.",
        "names": [{"name": "Linear", "blurb": "Announced the workbench and runs a code review agent", "stance": "OWNS", "conviction": "High", "horizon": None}],
    },
    {
        "id": "build-vs-buy",
        "tags": ["software"],
        "color": "gray",
        "badge": "Opinion",
        "status": "VALUE OF PAID SOFTWARE",
        "title": "Building all your own tools is a distraction",
        "lead": "Buy the tooling and spend your mental energy on your own product.",
        "bullets": [
            "Self-built stacks carry maintenance and constant second-guessing about what to change.",
            "As a shareholder he questions it: a shoe business likely gains no revenue from building its own Slack.",
            "He expects a pendulum swing back to just buying something and forgetting about it.",
        ],
        "quote": {"text": "put your mental energy to the things that you actually do care about", "cite": "— Karri Saarinen"},
        "watch": "He sells software, so the buy side of this argument is also his business.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F527", "tag": "Automation", "title": "List the recurring maintenance chores and automate those before feature work."},
    {"icon": "\U0001F9D1", "tag": "Product", "title": "Keep a human deciding on new features and on changes that reach every user."},
    {"icon": "\U0001F4C5", "tag": "Leadership", "title": "Set direction ahead of the work and have agents send short daily progress notes."},
    {"icon": "\U0001F4DD", "tag": "Agents", "title": "Tell agents to lead every issue and PR with a short human-readable description."},
    {"icon": "\U0001F6D2", "tag": "Tooling", "title": "Buy commodity tools; build only what serves your own product."},
]

CLAIMS = [
    {"who": "Karri Saarinen", "claim": "There will be a pendulum swing back from building all your own tooling to buying it.", "metric": "Companies building vs buying internal tooling", "target": "swing back to buying", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

HOT_TAKES = [
    {"take": "I don't think you necessarily need to automate creative work unless you are making assets or something all the time.", "cite": "— Karri Saarinen", "why": "Limits the factory pitch"},
    {"take": "the way we understand this issue tracking is fully dead", "cite": "— Karri Saarinen", "why": "From the head of an issue tracker"},
    {"take": "I hate the word context because it's so vague", "cite": "— Karri Saarinen", "why": "Against the context-layer pitch"},
    {"take": "I feel like there will be some pendulum swing back that people realize no I don't want to be the builder and a designer of all my tooling", "cite": "— Karri Saarinen", "why": "Against build-everything"},
]

OTHER_NEWS = [
    "Linear was never built around **agile**; Saarinen sees sprints as a way to set focus and protect the team from leadership adding work.",
    "He started Linear because existing tools were too slow or complicated, and sees the same problem in today's agent tooling.",
    "Peter Yang uses Claude to check and summarise Linear tickets for video editing work.",
]

GLOSSARY = [
    ("Software factory", "Automated pipeline in which agents take incoming work and produce software changes."),
    ("Workbench", "Linear's new environment for running agents inside the context of a project."),
    ("Triage", "Linear's intake queue where new issues are sorted before work starts."),
    ("Feature flag", "Code switch that turns a feature on or off without redeploying."),
]

OTHER_NEWS = [{'icon': '📅', 'tag': 'Workflow', 'title': 'Linear was never built around **agile**; Saarinen sees sprints as a way to set focus and protect the team from leadership adding work.'}, {'icon': '🚀', 'tag': 'Founding story', 'title': "He started Linear because existing tools were too slow or complicated, and sees the same problem in today's agent tooling."}, {'icon': '🎬', 'tag': 'Recommendation', 'title': 'Peter Yang uses Claude to check and summarise Linear tickets for video editing work.'}]
GLOSSARY = [{'term': 'Software factory', 'def': 'Automated pipeline in which agents take incoming work and produce software changes.'}, {'term': 'Workbench', 'def': "Linear's new environment for running agents inside the context of a project."}, {'term': 'Triage', 'def': "Linear's intake queue where new issues are sorted before work starts."}, {'term': 'Feature flag', 'def': 'Code switch that turns a feature on or off without redeploying.'}]
