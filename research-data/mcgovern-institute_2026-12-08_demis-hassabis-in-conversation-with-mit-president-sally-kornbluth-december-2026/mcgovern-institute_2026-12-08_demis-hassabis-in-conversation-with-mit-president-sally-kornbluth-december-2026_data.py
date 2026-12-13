META = {
    "title": "Demis Hassabis in Conversation with MIT President Sally Kornbluth (December, 2026)",
    "channel": "McGovern Institute",
    "speakers": "Demis Hassabis, Sally Kornbluth",
    "date": "2026-12-08",
    "video_url": "https://youtu.be/G7MF3xXwti8",
    "thread_line": "5 threads · AGI timeline and pace · safety and the race · AI for drug discovery · limits of today's models · human connection",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Demis Hassabis puts AI's impact at **at least 10 times** the Industrial Revolution, arriving about 10 times faster, over a decade instead of a century.",
    "He says AGI may be **just a few years out**, and that we are in the foothills of the singularity.",
    "Today's systems are not AGI yet: uneven on elementary tasks and unable to properly invent truly novel hypotheses.",
    "The two risks that matter are **misuse** and **misalignment**; the commercial and US-China race leaves less time to get them right.",
    "Isomorphic Labs expects its first drug candidates to reach clinical trials soon; in-silico search could give a 10x speed-up.",
    "He moved from running Google DeepMind to chair to get back to research and work on strategy and governance.",
    "Human connection, community and the humanities matter more in the AI era, not less.",
]

THEMES = [
    {
        "id": "agi-pace",
        "tags": ["ai-infra", "policy"],
        "color": "amber",
        "badge": "High conviction",
        "status": "PREDICTION — AGI A FEW YEARS OUT",
        "title": "AI is closer to fire or electricity than to the internet, and it is moving 10x faster",
        "lead": "Hassabis expects at least 10 times the impact of the Industrial Revolution, compressed into about a decade.",
        "bullets": [
            "The Industrial Revolution gave a generation or two to build new institutions; this time society has to do it **almost in real time**.",
            "DeepMind was founded in 2010 as a roughly **20-year project** to reach AGI, pitched as \"step one solve intelligence, step two use it to solve everything else\".",
            "What he did not predict: chatbots and productivity tools arriving early, because **language turned out easier** than expected, helped by internet data, Transformers and reinforcement learning from human feedback.",
            "Maths breakthroughs and the latest cryptography news are, to him, just the beginning; the event came a day after a government warning, echoed by tech companies, to move to **post-quantum cryptography**.",
        ],
        "quote": {"text": "we're in the foothills of the singularity", "cite": "— Demis Hassabis"},
        "watch": "He is chair of Google DeepMind and chief scientist of Alphabet, so his timelines come from inside one of the labs in the race.",
        "names": [
            {"name": "Google DeepMind", "blurb": "\"Engine room\" of Google; builds Gemini, with Gemini 4 at the frontier and powering Search, Maps, YouTube and Gmail.",
             "stance": "POSITIVE VIEW", "conviction": "High", "horizon": None},
        ],
    },
    {
        "id": "safety-race",
        "tags": ["policy", "geopolitics"],
        "color": "red",
        "badge": "Flagged risk",
        "status": "MISUSE AND MISALIGNMENT",
        "title": "The biggest worry is that the race leaves too little time to build AI safely",
        "lead": "He would have preferred a CERN-style international effort; instead there is a race between companies, labs and countries.",
        "bullets": [
            "Two main risks: **misuse** by bad actors and **misalignment**, where systems drift off the goals and guard rails they were given.",
            "He rejects both alarmism and colleagues who call AI a normal technology; with enough time and the best minds, he thinks it can be built safely.",
            "His original plan: build the general technology carefully in a scientific setting, and release narrow wins like AlphaFold that carry upside without the same risks.",
            "The world is the most **geopolitically fragmented** in 20-30 years just as the technology matures, with institutions like the UN weaker.",
            "Academia should do **10-100x more** work on benchmarks, testing and formal verification, in a more neutral setting than the labs.",
            "He wrote an essay over the summer calling for a **standards body**, and wants economics and philosophy work on how gains get shared.",
        ],
        "quote": {"text": "But the key is give ourselves enough time.", "cite": "— Demis Hassabis"},
        "watch": "His own lab is one of the racers he describes.",
        "names": None,
    },
    {
        "id": "science-drugs",
        "tags": ["biotech", "ai-infra"],
        "color": "green",
        "badge": "High conviction",
        "status": "FIRST DRUG CANDIDATES HEADING TOWARD TRIALS",
        "title": "AlphaFold was the proof; Isomorphic Labs is the drug-discovery follow-through",
        "lead": "Human health is the number one thing he says AI should be applied to.",
        "bullets": [
            "AlphaFold is open-sourced and used by **4 million researchers**; one protein structure used to take a whole PhD.",
            "Isomorphic builds AlphaFold-like systems for chemistry: small molecules that bind the right spot on a protein and nothing else (to avoid toxicity).",
            "A **virtual cell** for in-silico experiments could give a 10x speed-up in search, still validated in the wet lab.",
            "Bottlenecks: too little data on ADMET properties and toxicity, then the length of **clinical trials**; AI can help with trials, the regulatory process is harder.",
            "He sees AI as the route on climate too (fusion, materials, batteries), and the one grand challenge that can also solve the others.",
        ],
        "quote": {"text": "what better way of showing what AI can do", "cite": "— Demis Hassabis, on curing disease for ordinary people's loved ones"},
        "watch": "He founded and runs Isomorphic Labs.",
        "names": [
            {"name": "Isomorphic Labs", "blurb": "DeepMind spin-out for AI drug design; hopes to reach clinical trials soon with first candidates.",
             "stance": "OWNS", "conviction": "High", "horizon": None},
        ],
    },
    {
        "id": "limits",
        "tags": ["ai-infra", "career"],
        "color": "amber",
        "badge": "Contested",
        "status": "NOT AGI YET",
        "title": "AI wins where answers can be checked; the sciences of messy systems are much harder",
        "lead": "Maths and code move first because they are verifiable; physics, chemistry and biology still need a lab in the loop.",
        "bullets": [
            "Verifiable domains allow search plus unlimited synthetic data: the **AlphaZero** self-play loop is a version of recursive self-improvement, amazing but potentially worrying.",
            "For emergent systems like biology, there is not enough data for accurate simulations for at least **5-10 years**; discovering something like superconductivity from scratch looks out of reach.",
            "Two gaps before AGI: **inconsistency** (brilliant in places, failing on elementary things) and no true invention.",
            "For now the scientist's job is choosing the question and the hypothesis; it is much harder to come up with the **Riemann hypothesis** than to solve it.",
            "If he were a mathematician now he would move to applied areas such as complexity and game theory, for systems mixing agents and humans.",
            "Natural language is now the programming language: Theme Park took about 15 people 18 months, and a designer with **taste** could attempt it alone.",
        ],
        "quote": {"text": "No one has the answers, right?", "cite": "— Demis Hassabis, on students and faculty figuring it out together"},
        "watch": None,
        "names": None,
    },
    {
        "id": "human-side",
        "tags": ["mindset", "relationships", "career"],
        "color": "green",
        "badge": "Personal conviction",
        "status": "OPPORTUNITY AMID ANXIETY",
        "title": "Human connection and the humanities get more valuable, not less",
        "lead": "To students he calls this one of the most exciting times: when the whole board changes, new opportunities open.",
        "bullets": [
            "MIT reports drops in study groups and office hours, and strain on trust between students and faculty (raised by Kornbluth).",
            "Musicians get known through streaming but earn and connect at **live events**; live sport is more popular than ever.",
            "Universities' community and lifelong friendships may matter as much as the skills, maybe more than ever.",
            "He expects a renaissance in philosophy; theology, arts and humanities should help choose **which future** we want.",
            "Small teams can now build startups on a good idea, in science, hard tech or entertainment.",
        ],
        "quote": {"text": "the human human connection is going to be more important than ever", "cite": "— Demis Hassabis"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "AI", "title": "Plan for AGI-class capability within a few years, not decades."},
    {"icon": "\U0001F6E1️", "tag": "Security", "title": "Put post-quantum cryptography migration on the roadmap now."},
    {"icon": "\U0001F9EA", "tag": "Biotech", "title": "Watch Isomorphic Labs' first trials as the real test of AI drug design."},
    {"icon": "\U0001F393", "tag": "Careers", "title": "Build taste and question-asking; execution is getting cheap."},
    {"icon": "\U0001F91D", "tag": "People", "title": "Protect study groups, office hours and in-person community on purpose."},
]

HOT_TAKES = [
    {"take": "I'd estimate this is going to be at least 10 times the impact of the Industrial Revolution and probably occurring 10 times faster.",
     "cite": "— Demis Hassabis", "why": "quantified forecast"},
    {"take": "some of my colleagues are like, oh, there's no, you know, there's nothing to worry about here. It's just a normal piece of technology. That's clearly, you know, not true.",
     "cite": "— Demis Hassabis", "why": "dismisses peers"},
    {"take": "we're in the foothills of the singularity", "cite": "— Demis Hassabis", "why": "strong timing claim"},
    {"take": "I don't think systems today are able to do that to to properly generalize to some, you know, new new area or new truly novel hypothesis.",
     "cite": "— Demis Hassabis", "why": "contrarian to AI-scientist hype"},
    {"take": "the human human connection is going to be more important than ever in the next uh, phase of humanity",
     "cite": "— Demis Hassabis", "why": "personal conviction"},
]

CLAIMS = [
    {"who": "Demis Hassabis", "claim": "AI's impact will be at least 10 times the Industrial Revolution and arrive about 10 times faster",
     "metric": "impact vs Industrial Revolution", "target": "10x, over about a decade", "by": "over the next decade", "condition": None, "entity": None},
    {"who": "Demis Hassabis", "claim": "AGI is maybe just a few years away",
     "metric": "AGI arrival", "target": "AGI", "by": "a few years", "condition": None, "entity": None},
    {"who": "Demis Hassabis", "claim": "Isomorphic Labs will soon enter clinical trials with its first drug candidates",
     "metric": "clinical trials", "target": "first candidates in trials", "by": "soon", "condition": "hopefully", "entity": "Isomorphic Labs"},
    {"who": "Demis Hassabis", "claim": "Moving more drug-discovery search in silico could give a 10x speed-up",
     "metric": "discovery search speed", "target": "10x", "by": None, "condition": "more search moves in silico", "entity": "Isomorphic Labs"},
    {"who": "Demis Hassabis", "claim": "There is not enough data to simulate complex emergent systems accurately enough to discover new physical properties for at least 5-10 years",
     "metric": "simulation capability", "target": "not achieved", "by": "5-10 years", "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F3AE", "title": "Path to AI: junior chess, chess computers, then Theme Park (about **10 million** copies) where he wrote the simulation and the little people's intelligence.", "tag": "Backstory"},
    {"icon": "\U0001F9E0", "title": "At MIT (2009-2010) he did computational neuroscience with Tommy Poggio, with a joint postdoc at Harvard under Daniel Schacter, and debated symbolic-AI advocates Patrick Winston and Rodney Brooks.", "tag": "Backstory"},
    {"icon": "\U0001F30C", "title": "If steered well: a new golden age of scientific discovery and eventually travel to the stars, \"waking up the universe\" in Carl Sagan's phrase.", "tag": "Outlook"},
]

GLOSSARY = [
    {"term": "AlphaFold", "def": "DeepMind's AI system that predicts protein structures; work behind Hassabis's shared 2024 Nobel Prize in Chemistry."},
    {"term": "AlphaZero", "def": "Successor to AlphaGo that learned two-player games by playing itself."},
    {"term": "In silico", "def": "Experiments run in computer simulation rather than a lab."},
    {"term": "ADMET", "def": "How a drug is absorbed, distributed, metabolised, excreted and how toxic it is."},
    {"term": "Recursive self-improvement", "def": "Systems that automatically improve themselves or help to."},
]
