META = {
    "title": "Google's Head of Research: The AI Shift Most People Are Missing",
    "channel": "Silicon Valley Girl",
    "speakers": "Yossi Matias (guest, head of Google Research), host (Silicon Valley Girl)",
    "date": "2026-12-08",
    "video_url": "https://www.youtube.com/watch?v=W4TATlqBD0A",
    "thread_line": "4 threads · friction disappears and judgment matters · AI co-scientist and Deep Review · flood forecasting built across disciplines · building on open models",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Matias refuses to date predictions, but says any friction in adopting AI (setup, connecting tools) will shrink and likely disappear.",
    "The human edge he names: asking the right question and judging whether the answer is good.",
    "Google's AI co-scientist matched in three days a hypothesis an Imperial College team took years to reach; Deep Review gave feedback on 16,000 papers.",
    "Junior tasks are being taken by agents, so engineers and researchers move up to architect and advisor roles.",
    "Flood forecasting went from \"impossible\" to 7-day warnings in 150 countries covering two billion people, built by mixing hydrology and machine learning.",
    "Flash floods were unlocked by having Gemini read 20 years of news into a database of 2.6 million flood events.",
    "Advice for a 25-year-old: be both a researcher (ask) and a builder (make), and build the habit of adapting.",
]

THEMES = [
    {
        "id": "friction-judgment",
        "tags": ["dev-workflow", "career"],
        "color": "green",
        "badge": "Recommendation",
        "status": "WHAT HUMANS STILL OWN",
        "title": "Adoption friction fades; asking and judging remain the human work",
        "lead": "Matias expects setup and interface hurdles to disappear, leaving question-asking and evaluation as the scarce skills.",
        "bullets": [
            "He won't put a date on predictions: some things go slower than expected, many faster; but friction in using technology \"is going to diminish and at some point perhaps disappear\".",
            "Today's power-user friction (connecting a computer to tools, libraries) is something AI itself is already easing.",
            "Two roles for people: **ask the right question** (what's important to solve) and evaluate whether answers are good.",
            "He cites Duke Ellington, \"if it sounds good, it is good\", as the same judgment science needs.",
            "The host raised a blog post on a study of 133 patent lawyers with an MIT economist: judgment improved with AI, but once AI was removed only senior people kept the sharper judgment.",
            "Curiosity and the ability to learn and adapt matter most; he can get the gist of a new system in about 15 seconds with AI.",
            "Sending AI agents off to do research on your behalf is called extremely powerful.",
        ],
        "quote": {"text": "if it sounds good, it is good.", "cite": "— Yossi Matias, quoting Duke Ellington"},
        "watch": None,
        "names": None,
    },
    {
        "id": "co-scientist",
        "tags": ["biotech", "dev-workflow"],
        "color": "green",
        "badge": "Confirmed result",
        "status": "AI CO-SCIENTIST · DEEP REVIEW",
        "title": "A virtual lab for every researcher: co-scientist and Deep Review",
        "lead": "Google's agent systems now do junior-researcher work, moving people toward advisor and architect roles.",
        "bullets": [
            "AI co-scientist, introduced last year, is a multi-agent system that reads the published literature across fields, generates hypotheses and ranks them.",
            "Imperial College partners, studying an antibiotic-resistant bug for years, saw it reach the same hypothesis in **three days**.",
            "Matias pictures a future where every researcher has their own virtual lab, and thinks that creates *more* scientists because \"science is infinite\".",
            "The open gap: students learn on junior tasks that agents now do; the same shift makes engineers act as architects and tech leads.",
            "Deep Review gave feedback to authors before submission at multiple conferences, for **16,000 papers**; authors said it exposed a proof gap and an experiment they needed.",
            "It is now publicly available and works on any technical or legal document, checking whether a claim follows from what came before.",
        ],
        "quote": None,
        "watch": "Results come from Google's own teams and partners; the host also uses it for cross-checking her podcast prep.",
        "names": None,
    },
    {
        "id": "floods",
        "tags": ["ai-infra", "policy"],
        "color": "green",
        "badge": "Personal story",
        "status": "FLOOD FORECASTING",
        "title": "From \"no way we can predict floods\" to seven-day warnings for two billion people",
        "lead": "Mixing disciplines and iterating between research and deployment turned an impossible problem into a deployed system.",
        "bullets": [
            "Experts told him floods were too hard to predict; Google started anyway, running an annual workshop called *Flood Forecasting Meets Machine Learning* that paired hydrology with ML.",
            "A 2018 paper hypothesised it could one day scale; the Nature-published global hydrologic model, a \"frontier model for hydrology\", now forecasts up to **7 days ahead in 150 countries**, covering about 2 billion people.",
            "Seeing a flooded village in India firsthand shaped what to solve for.",
            "Flash floods had no data, so Gemini read 20 years of news reports to build a database of **2.6 million flood events**, enabling up to 24 hours of warning for urban flash floods.",
            "That led to wildfire detection, extreme weather prediction and the North Star that no one is ever surprised by a natural disaster, plus Google Earth AI as a planetary-intelligence layer.",
            "Milestone method: set an audacious goal, take small measured steps, and re-ask whether the goal is still the right, ambitious one.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "building-on-models",
        "tags": ["health", "software"],
        "color": "amber",
        "badge": "Framework",
        "status": "OPEN MODELS AND STARTUP VALUE",
        "title": "Open medical models, and the one question for any startup: what value do you add?",
        "lead": "Matias argues innovation isn't zero-sum, and the test for any project is what it adds on top of what exists.",
        "bullets": [
            "Google put its medical models into Gemma as Medgemma (transcribed \"Megemma\"); it passed **10 million downloads** in under a year and a half.",
            "He expects health to be one of AI's biggest impacts and asks whether prediction, detection and cure for all diseases is possible.",
            "On what makes a good startup: no rule except what value you add; not too easy, or the added value is limited.",
            "He started what is now Google for Startups Accelerator 15 years ago, mentoring startups that could become competitors.",
            "A non-technical business-development person told him he now builds feature demos himself, with no coding background.",
            "He is a \"very strong optimist\", but because responsibility to do it right is required, and AI in education could lift every person.",
        ],
        "quote": {"text": "science is infinite. So is innovation.", "cite": "— Yossi Matias"},
        "watch": "Matias runs Google Research, which builds the models and platforms he describes.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "❓", "tag": "AI skills", "title": "Practise framing the question and judging the answer; those stay human."},
    {"icon": "\U0001F4C4", "tag": "Research", "title": "Run a draft, proof or legal document through Deep Review to find gaps before others do."},
    {"icon": "\U0001F9ED", "tag": "Careers", "title": "Pair research skill with building skill; learn to ask and to make."},
    {"icon": "\U0001F30A", "tag": "Strategy", "title": "When experts say a problem can't be solved, check whether new data (such as AI-read reports) removes the blocker."},
    {"icon": "\U0001FA9C", "tag": "Goals", "title": "Break an ambitious goal into small measured milestones and re-evaluate the goal itself on the way."},
]

HOT_TAKES = [
    {"take": "Anything that has to do with friction of how to use technology, we should assume is going to diminish and at some point perhaps disappear.", "cite": "— Yossi Matias", "why": "Predicts adoption friction vanishes"},
    {"take": "Think about a future where every researcher is going to have their own virtual lab. Every researcher.", "cite": "— Yossi Matias", "why": "Strong claim about research access"},
    {"take": "Whatever was good enough and big last year, perhaps is not big enough this week.", "cite": "— Yossi Matias", "why": "Pace-of-ambition claim"},
]

CLAIMS = [
    {"who": "Yossi Matias", "claim": "Google's flood forecasting provides up to seven days of warning in 150 countries covering about two billion people.",
     "metric": "flood forecast coverage", "target": "7 days, 150 countries, 2 billion people", "by": None, "condition": None, "entity": None},
    {"who": "Yossi Matias", "claim": "Every researcher will have their own AI virtual lab.",
     "metric": "researcher access to virtual labs", "target": "every researcher", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: Duke Ellington (quote), Alan Turing (researcher and builder), a blog post on an MIT economist's study of 133 patent lawyers.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "AI co-scientist", "def": "A Google multi-agent system that reads the literature, proposes hypotheses and ranks them for a researcher."},
    {"term": "Deep Review", "def": "A Google tool that gives feedback on a document, such as a gap in a proof, rather than just praise."},
    {"term": "Google Earth AI", "def": "Google's \"planetary intelligence\" layer for asking questions about the planet and its people."},
    {"term": "Global hydrologic model", "def": "A frontier-style model for water that learns from data-rich places and infers floods where data is thin."},
]
