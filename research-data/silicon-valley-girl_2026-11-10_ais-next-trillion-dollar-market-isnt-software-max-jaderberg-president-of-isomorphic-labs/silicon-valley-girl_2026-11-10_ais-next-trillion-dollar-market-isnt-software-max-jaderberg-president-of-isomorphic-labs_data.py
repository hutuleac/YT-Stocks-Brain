META = {
    "title": "AI’s Next Trillion-Dollar Market Isn’t Software | Max Jaderberg, President of Isomorphic Labs",
    "channel": "Silicon Valley Girl",
    "speakers": "Max Jaderberg (guest, president of Isomorphic Labs), host (Silicon Valley Girl)",
    "date": "2026-11-10",
    "video_url": "https://www.youtube.com/watch?v=yIFhTVMOH98",
    "thread_line": "4 threads · designing medicines with AI · world models replace lab screens · ambition turned into leaderboards · hiring across disciplines and the FDA bottleneck",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Jaderberg says AlphaFold proved AI can generalise in biology, but a medicine needs half a dozen or more AlphaFold-sized breakthroughs combined into one drug design engine.",
    "Drug development takes about 10 years and about 90% of medicines fail; Isomorphic now tests 20-50 designs instead of screening hundreds of thousands.",
    "Models that simulate the lab (\"virtual lab\" or world models) filter AI-generated designs before anyone makes a molecule.",
    "Business model: internal programs it fully funds and owns, plus pharma partnerships that bring \"the industry's hardest problems\".",
    "Ambition is made tangible through a mission tree and quantitative leaderboards, such as 80% accuracy on a task where the world is 10% good.",
    "He is a \"deep learning maximalist\": algorithms and compute exist, so the bottleneck for applied AI is data.",
    "Regulation stays slow because animal models are only about 30% predictive of human toxicity; he expects a big shift in available medicines over the next 10 years.",
]

THEMES = [
    {
        "id": "drug-design-engine",
        "tags": ["biotech", "ai-infra"],
        "color": "green",
        "badge": "Confirmed approach",
        "status": "ISOMORPHIC LABS",
        "title": "From AlphaFold to a full drug design engine, tested in 20-50 molecules",
        "lead": "AlphaFold showed AI can generalise in biology, and Isomorphic is building the other half-dozen breakthroughs around it.",
        "bullets": [
            "Background: computer vision, then DeepMind (AlphaGo, AlphaStar); AlphaFold's results gave \"a real conviction\" that models can generalise in biology and chemistry.",
            "Medicines take about **10 years** to reach patients and about **90% fail** in development, which needs a dozen hard problems solved together.",
            "The plan is **half a dozen plus** AlphaFold-like breakthroughs, worked through over about five years, covering cell and disease biology, molecule design and human toxicity.",
            "Two fronts: foundation models that explain how proteins, DNA and RNA form pathways in healthy and diseased cells, and models that design small molecules, antibodies and peptides.",
            "Design agents propose designs, virtual-lab models filter them, and only the best go to the lab; instead of screening hundreds of thousands, they now make **20 or 50** with a high experimental hit rate.",
            "Design agents can run two to four days; a drug designer now defines the design space and goals and the agents do the individual designs, much as AI researchers now run \"auto research\".",
            "Programs he named: oncology and immunology/inflammation; he would not say which reaches the clinic first (\"touch wood\").",
        ],
        "quote": None,
        "watch": "Jaderberg is president of Isomorphic Labs; pipeline and hit-rate claims are the company's own and no figures beyond \"20 or 50\" were given.",
        "names": None,
    },
    {
        "id": "business-model",
        "tags": ["biotech", "finance"],
        "color": "amber",
        "badge": "Framework",
        "status": "COMMERCIAL MODEL",
        "title": "Commercialise from day one, with evals tied to real programs",
        "lead": "Isomorphic avoided a decade in a cave by taking pharma's hardest problems early and validating benchmarks on live programs.",
        "bullets": [
            "From day one it signed partnerships with top pharma, so it could not \"mark your own homework\".",
            "Two models side by side: internal programs it funds and owns all IP on, and partnered programs.",
            "Readiness: unlike self-driving, drug discovery was poor at prediction before AI, so accuracy only needs a significant delta over the industry to create value.",
            "Benchmarks are proxies; when progress on a benchmark doesn't translate to live programs, redesign the leaderboard and evals.",
            "The huge market potential for patients is what underwrites large investment in core modelling.",
            "Agent rollout is eval-driven: easy to fool yourself, so benchmark each part against a human for quality and speed; biology is much less verifiable on a computer than code.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "ambition-people",
        "tags": ["career", "mindset"],
        "color": "green",
        "badge": "Recommendation",
        "status": "MISSION AND HIRING",
        "title": "Make a giant mission tangible, and hire across disciplines for learners",
        "lead": "He ties \"solve all diseases\" to individual missions and leaderboards, and hires smart learners rather than drug-AI experts.",
        "bullets": [
            "\"Solve all diseases\" is said with a straight face; shrinking it changes how you build the company and the goals you set.",
            "A **mission tree** cascades the top mission to every person; milestones act as a litmus test.",
            "Leaderboard example: a target of 80% accuracy on a task where the world is only about 10% good, where daily 1-2-3% gains keep a team moving.",
            "No world expert in AI drug design exists, and anyone claiming to be one is probably using outdated methods; hire the best AI scientists, chemists, biologists and clinicians and have them learn each other's language.",
            "Newcomers naive to biology bring first-principles thinking; interview by asking about a time in a new field and where technical work failed.",
            "Advice for aspiring AI-for-science people: don't neglect science itself; research taste, built through hands-on experience, filters which questions to ask, and generalists carry crossover ideas.",
        ],
        "quote": {"text": "I believe you need that big ambition and that big like the biggest mission possible", "cite": "— Max Jaderberg"},
        "watch": None,
        "names": None,
    },
    {
        "id": "data-and-regulation",
        "tags": ["biotech", "policy"],
        "color": "gray",
        "badge": "Perspective",
        "status": "WHAT LIMITS PROGRESS",
        "title": "Data, human attention and the FDA are the bottlenecks, not algorithms",
        "lead": "He argues AlphaFold-style simulators are the next unlock where reasoning models are stuck on real experiments.",
        "bullets": [
            "Reasoning models may match humans at forming hypotheses from data but cannot yet predict real experimental outcomes; physical domains such as materials and engineering also need AlphaFold-like simulators.",
            "A task needs data with signal; where data are small or noisy, a new way to collect or generate data is an opportunity, which the host sees as a business idea.",
            "He calls himself a \"deep learning maximalist\": the algorithms, compute and people exist; data limits many applied domains.",
            "Even at AGI the scarce resources would be human attention, time and physical space; managing people is the part of his job he would not automate.",
            "Regulation: phase 1 trials test toxicity and start small, about **90% of drugs** still fail in the clinic, and animal models are only about 30% predictive of human toxicity.",
            "Better prediction could, over time, speed regulatory timelines; he expects medicines to move toward personalised therapy and prevention, with a big shift in available medicines over the next 10 years.",
        ],
        "quote": None,
        "watch": "Sam Altman is cited by the host as saying the FDA would be the bottleneck for AI-found cancer treatments; Jaderberg defends the process and says it is slow because prediction is poor.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Strategy", "title": "Turn a huge mission into a quantitative leaderboard each team can move daily, even if the target is partly artificial."},
    {"icon": "\U0001F9EA", "tag": "AI research", "title": "Validate benchmark gains on live programs, and redesign the eval when they don't transfer."},
    {"icon": "\U0001F4C8", "tag": "Business", "title": "Look for domains where data, not algorithms, is the blocker, and think about what new data could unlock them."},
    {"icon": "\U0001F465", "tag": "Hiring", "title": "Ask candidates about a time they worked in an unfamiliar field and where their technical work failed."},
    {"icon": "\U0001F52C", "tag": "Careers", "title": "If you move into AI for science, keep learning the underlying science to build research taste."},
]

HOT_TAKES = [
    {"take": "I'm a deep learning maximalist. I think we have the algorithms that can solve almost any problem.", "cite": "— Max Jaderberg", "why": "Strong claim about algorithms"},
    {"take": "For better, for worse, there exists no world expert at solving disease or making drugs with AI because this field hasn't existed long enough.", "cite": "— Max Jaderberg", "why": "Dismisses claims of AI drug-design expertise"},
    {"take": "these animal models, they're only like 30% predictive of human toxicity because a rat isn't a human.", "cite": "— Max Jaderberg", "why": "Specific criticism of animal testing"},
    {"take": "you don't need to have perfect predictive power before you can create real value, scientific value on your on your drug discovery programs.", "cite": "— Max Jaderberg", "why": "Sets the bar for deployment"},
]

CLAIMS = [
    {"who": "Max Jaderberg", "claim": "Over this decade there will be a big shift in the types of medicines available to patients.",
     "metric": "types of medicines available", "target": "big shift", "by": "2036", "condition": None, "entity": None},
    {"who": "Max Jaderberg", "claim": "New waves of AI-influenced medicines entering the clinic should change how diseases are tackled over the next couple of years.",
     "metric": "AI-designed medicines in the clinic", "target": "new ways of tackling disease", "by": "2028", "condition": None, "entity": None},
    {"who": "Max Jaderberg", "claim": "Medicine will move toward personalised treatment, down to cohorts and eventually individuals.",
     "metric": "personalised medicine", "target": "cohort to individual", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: Greg Brockman (the host's recent guest, on ambition), Sam Altman (FDA as bottleneck, from a creator Q&A), Ray Kurzweil (live to 2030), Demis Hassabis (founded Isomorphic Labs).", "tag": "Sources"},
    {"icon": "\U0001F9F0", "title": "His stack: many agents plugged into company data for analysis and visuals; heavy Gemini use plus other models including open source.", "tag": "AI tools"},
]

GLOSSARY = [
    {"term": "AlphaFold", "def": "DeepMind's model that predicts protein structure; the proof that AI can generalise in biology."},
    {"term": "Virtual lab / world model", "def": "A model that simulates how a molecule would behave in the lab, used to filter designs before making them."},
    {"term": "Mission tree", "def": "A cascade from the top mission down to each person's own mission."},
    {"term": "Research taste", "def": "The ability to filter quickly which questions to ask and how to tackle them, built from experience."},
    {"term": "Phase 1 trial", "def": "The first human trial stage, testing toxicity and tolerable dose, started small and raised gradually."},
]
