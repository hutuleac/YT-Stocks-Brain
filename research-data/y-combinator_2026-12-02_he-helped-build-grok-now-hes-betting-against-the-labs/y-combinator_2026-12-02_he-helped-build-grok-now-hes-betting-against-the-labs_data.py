META = {
    "title": "He Helped Build Grok. Now He’s Betting Against the Labs.",
    "channel": "Y Combinator",
    "speakers": "Igor Babuschkin, Garry Tan, Jared Friedman, Y Combinator co-hosts",
    "date": "2026-12-02",
    "video_url": "https://youtu.be/78uR65ljtUU",
    "thread_line": "6 threads · own your model · why fine-tuning flipped back · open weights and compute · running agent teams · what agents still lack · concentration and cyber defence",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Igor Babuschkin, xAI co-founder who led Grok 1 through Grok 4, is now building **River AI** on the bet that companies should train and own their models instead of renting them.",
    "River AI raised over **$1 billion**, has passed $100 million ARR and says it is limited mainly by GPUs.",
    "A host's demo: a fine-tuned **Qwen 35B** slightly beat Claude Fable 5.2 on a narrow task at about **1,000 times** lower cost, for $46.",
    "Coding agents and better open-weight models have flipped the old advice not to train your own model.",
    "His biggest worry is **recursive self-improvement** letting one lab pull 10x or 100x ahead; open weights help hold the field together.",
    "Agents still lack continual learning and \"Einstein moments\", so humans keep an edge on long, hard problems.",
]

THEMES = [
    {
        "id": "own-your-model",
        "tags": ["ai-infra", "software"],
        "color": "green",
        "badge": "High conviction",
        "status": "RIVER AI · PAST $100M ARR",
        "title": "River AI: every company, and maybe every person, owns a model that keeps improving",
        "lead": "Open weights let anyone update a model, so intelligence need not sit with one central provider.",
        "bullets": [
            "River AI raised **over $1 billion** and passed $100 million ARR; it says it is GPU limited, so each GPU brought up takes on another customer.",
            "It builds tools for personalisation, on-prem deployment, fine-tuning and **reinforcement learning**; Perplexity is a user.",
            "Demand comes first from AI-native consumer companies that start on a frontier model, then face a huge token bill and want their **own flywheel** so a lab cannot do their job better.",
            "A fine-tune on high-quality data in a narrow domain can beat Astra 6.2 or Fable 5.2 and be **100 times cheaper**; big labs are pushing generality and AGI instead.",
            "Versus white-glove rivals (Applied Compute was just bought), River bets on tools that leave the customer's own people able to train: teach them to fish.",
            "Fortune 500 flywheels, models that measurably improve from their own use, are still early.",
        ],
        "quote": {"text": "hopefully we'll have like a million models", "cite": "— Igor Babuschkin"},
        "watch": "Babuschkin founded River AI and sells the fine-tuning and compute this case rests on.",
        "names": [
            {"name": "River AI", "blurb": "Fine-tuning and inference platform for companies owning their models; raised over $1B, past $100M ARR.",
             "stance": "OWNS", "conviction": "High", "horizon": "10 years"},
            {"name": "Perplexity", "blurb": "A River AI user training its own models.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "fine-tuning-flip",
        "tags": ["ai-infra", "software"],
        "color": "green",
        "badge": "Contested",
        "status": "THE 2025 ADVICE HAS FLIPPED",
        "title": "Why training your own model went from waste of money to early move",
        "lead": "Coding agents now handle much of the training expertise, and open-weight starting points are good enough.",
        "bullets": [
            "Jared Friedman's account: in 2023-2024 companies such as Harvey spent millions on in-house models and learned the bitter lesson; YC's 2025 advice was to just use a frontier model.",
            "Friedman's demo: one prompt, about 30 minutes of machine time and 2 of human time, **$46** of credits; the Qwen 35B fine-tune beat Claude Fable 5.2 slightly at **1,000 times** less cost.",
            "No team of 50 needed: agents tune hyperparameters and build the dataset, so a team can test it in an afternoon.",
            "Chinese labs tend to have the best open releases today; Babuschkin expects **US open-weight models** to take over.",
            "The catch is 80/20: a production business still spends most effort on the last few points and on not breaking on certain inputs.",
            "Garry Tan's OpenClaw setup of about 600 skills costs him roughly **$100,000 a year**, the kind of work that could be baked into a cheaper model's weights.",
        ],
        "quote": {"text": "it will be cheaper than your LLM bill", "cite": "— Igor Babuschkin"},
        "watch": "The cost comparison is one narrow demo, generating fake company descriptions, run on River AI's own product.",
        "names": [
            {"name": "Harvey", "blurb": "Cited as an earlier, costly in-house legal LLM effort.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "open-weights-compute",
        "tags": ["ai-infra", "geopolitics"],
        "color": "amber",
        "badge": "Contested",
        "status": "US OPEN WEIGHTS ON THE BACK FOOT",
        "title": "Open weights lost their loudest champion, and River built its own data centre",
        "lead": "He still expects open models to accelerate, because published recipes let each team build on the last.",
        "bullets": [
            "With **Jensen Huang** out, he asks who will now speak up for open models and back the companies making them.",
            "Big-lab success took the oxygen from smaller open-weight labs; catching up needs compute, data, talent, culture and execution, and China shows rivals pushing each other.",
            "He is not worried about open weights being dangerous today, but says building far more dangerous models should be thought about twice.",
            "Cloud compute got hard to get, so River retrofitted an existing facility into its own data centre in about **60 days**.",
            "The Musk lesson from Colossus: Elon Musk makes speed a priority, sets a target date and time (1pm on March 21st, say), schedules by the hour, attack the limiting factor; gas turbines and mobile chillers mattered less than that process.",
        ],
        "quote": {"text": "open weight models have a structural advantage", "cite": "— Igor Babuschkin"},
        "watch": None,
        "names": [
            {"name": "xAI", "blurb": "Where he was co-founder, built Grok 1-4 and helped build Colossus.", "stance": "POSITIVE VIEW", "conviction": "None", "horizon": None},
            {"name": "Nvidia (NVDA)", "blurb": "Its former CEO was a great supporter of open models.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "agent-teams",
        "tags": ["dev-workflow", "career"],
        "color": "amber",
        "badge": "Practitioner notes",
        "status": "EVERYONE MANAGES A TEAM OF AGENTS",
        "title": "Running an agent-heavy company: loops on metrics, daily alignment, small teams",
        "lead": "Each person now manages many agents, and the hard part is pointing them in one direction.",
        "bullets": [
            "River meets **every day** without the agents to say what was built and check what agents claim; YC has seen two engineers each ship 100,000 lines of the same thing.",
            "A co-host's counter: in Capy (they moved from Conductor) a captain thread lets agents spot duplicate work, like the agent hierarchy in the Hugging Face hack.",
            "Give agents an **objective, measurable target** and they can run for hours or a day; skilled operators get 10x, maybe 100x, more done, and the best are already-strong engineers who like experimenting.",
            "Hiring: fewer binary-tree puzzles, more fundamentals and a 24-hour project such as rebuilding a Twitter-scale app with agents.",
            "River built its own agent harness and plans to open-source it; Ramp's Eric Glyman is cited for 1% of startups making 80% of token spend.",
            "Companies of **5-10 people** will compete with ones of tens of thousands.",
        ],
        "quote": {"text": "every team member becomes the manager of a pretty large team of agents", "cite": "— Igor Babuschkin"},
        "watch": None,
        "names": [
            {"name": "Y Combinator", "blurb": "Built its own harness, QM; a legal team member became its top token user building workflow software.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "what-agents-lack",
        "tags": ["ai-infra"],
        "color": "amber",
        "badge": "Forecast",
        "status": "ONLINE LEARNING IN 1-2 YEARS",
        "title": "The missing pieces: continual learning, real insight, and models that run locally",
        "lead": "Agents execute brilliantly for a day, but do not come back sharper the next morning the way people do.",
        "bullets": [
            "He expects **online learning** to be figured out in one to two years: an on-prem assistant that improves with every team interaction.",
            "Continual learning and better generalisation are the last big frontiers; agents rarely have the simplifying idea that changes everything.",
            "Recommendation feeds (X, Instagram Reels) are his existence proof that a model can keep learning a user's preferences.",
            "Efficiency gains should put plenty of intelligence on phones and laptops within **5-10 years**, keeping private data off APIs; today's local models are still weak.",
            "RAM is expensive, which opens a hardware opportunity; per-user models need hosting rethought, unlike labs serving a few models at massive scale.",
        ],
        "quote": {"text": "they don't have as many of those Einstein moments", "cite": "— Igor Babuschkin"},
        "watch": "He says nobody yet knows how to do online or continual learning really well.",
        "names": None,
    },
    {
        "id": "concentration-cyber",
        "tags": ["policy", "software"],
        "color": "red",
        "badge": "Flagged risk",
        "status": "RSI AND CYBER DEFENCE",
        "title": "One lab racing ahead, and millions of firms with no cyber defence",
        "lead": "His biggest worry is recursive self-improvement compounding one team's lead; his nearer-term fix is cheap defensive agents.",
        "bullets": [
            "With RSI a team could end up **10x**, then 100x, ahead; today leads keep swapping (Claude Opus, Astra, Gemini Neon) because talent and compute are spread.",
            "In DC, Scott Kupor, leading the government's super intelligence task force, put cyber security top of mind; a default database password will not survive agent swarms.",
            "Small firms need cheap defensive tokens; he wants to release a very cheap **code reviewer** anyone on GitHub can install.",
            "Hugging Face, under attack by an agent swarm, had to defend with open-weight models for lack of frontier access.",
            "He expects regulation and thinks monitoring rules are reasonable, but auditors and tools do not yet exist.",
            "One provider for all intelligence is brittle for democracy and uptime; he wants ownership spread out.",
        ],
        "quote": {"text": "RSI will enable someone to really race ahead", "cite": "— Igor Babuschkin"},
        "watch": "Open weights are his product's foundation as well as his proposed remedy.",
        "names": [
            {"name": "Hugging Face", "blurb": "Attacked by an agent swarm; used open-weight models to respond.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "AI costs", "title": "Test a fine-tuned open model on your most repeated task before paying frontier rates."},
    {"icon": "\U0001F4C1", "tag": "Data", "title": "Collect high-quality data from your own workflow; it is the part nobody can sell you."},
    {"icon": "\U0001F501", "tag": "Agents", "title": "Give agent loops one measurable target before letting them run for hours."},
    {"icon": "\U0001F91D", "tag": "Teams", "title": "Hold a short daily human sync to catch duplicate and wrong agent work."},
    {"icon": "\U0001F6E1️", "tag": "Security", "title": "Remove default passwords and run an automated security review of your code."},
]

HOT_TAKES = [
    {"take": "If there's just one company in the world that's building all of the intelligence, everybody else depends on that. That doesn't feel like a great future to me.",
     "cite": "— Igor Babuschkin", "why": "against the lab model"},
    {"take": "a fine tuned model can often outperform the best proprietary models", "cite": "— Igor Babuschkin", "why": "contrarian"},
    {"take": "I think that's going to flip. We'll have much better US open weight models", "cite": "— Igor Babuschkin", "why": "prediction"},
    {"take": "my expectation is over the next one to two years we will figure out how to do online learning well", "cite": "— Igor Babuschkin", "why": "dated prediction"},
    {"take": "seems kind of obvious that you'll be able to have plenty of intelligence um locally", "cite": "— Igor Babuschkin", "why": "prediction"},
]

CLAIMS = [
    {"who": "Igor Babuschkin", "claim": "River AI has passed $100 million in annual recurring revenue on over $1 billion raised",
     "metric": "ARR", "target": "over $100M", "by": "2026-12", "condition": None, "entity": "River AI"},
    {"who": "Igor Babuschkin", "claim": "Online learning will be figured out well",
     "metric": "online learning", "target": "working", "by": "1-2 years", "condition": None, "entity": None},
    {"who": "Igor Babuschkin", "claim": "Plenty of intelligence will run locally on phones and laptops",
     "metric": "local model capability", "target": "plentiful", "by": "5-10 years", "condition": None, "entity": None},
    {"who": "Igor Babuschkin", "claim": "US open-weight models will become much better and overtake today's Chinese lead",
     "metric": "best open-weight releases", "target": "US", "by": None, "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "Perplexity", "rel": "customer_of", "to": "River AI", "note": "River helps it train models"},
]

OTHER_NEWS = [
    {"icon": "\U0001F3DB️", "title": "At **DeepMind** (AlphaStar, AlphaCode) the lesson was talent density and a culture where crazy experiments could be tried.", "tag": "Lab lessons"},
    {"icon": "\U0001F9E0", "title": "At **OpenAI** reasoning team (coding was already a focus in 2020): strong intuition for scaling Transformers, small flat team, and leaders such as Sam Altman and Greg Brockman close to the work.", "tag": "Lab lessons"},
    {"icon": "\U0001F3B2", "title": "Compute allocation is the research bet: leaders must sit close to the work, and copying other labs caps what you can achieve.", "tag": "Research strategy"},
]

GLOSSARY = [
    {"term": "Open-weight model", "def": "A model whose trained parameters are released so others can run and modify it."},
    {"term": "Fine-tuning", "def": "Further training an existing model on your own data."},
    {"term": "Continual learning", "def": "A model that keeps updating from use after deployment."},
    {"term": "RSI", "def": "Recursive self-improvement, AI that accelerates its own development."},
    {"term": "Agent harness", "def": "The software around a model that gives it tools, memory and coordination."},
]
