META = {
    "title": "How Anthropic builds software in 2026 with Katelyn Lesse",
    "channel": "The Pragmatic Engineer",
    "speakers": "Katelyn Lesse, Gergely Orosz",
    "date": "2026-11-25",
    "video_url": "https://www.youtube.com/watch?v=9oNvKMd7xJo",
    "thread_line": "6 threads · Rust rewrite, verification over review, Managed Agents, agents in production, hiring and teams, career advice",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Katelyn Lesse, head of platform engineering at Anthropic: the API layer behind every Claude token was rebuilt from Python to Rust in **5-6 months** by a small core team",
    "Rule of thumb: if output can be made verifiable, humans don't need to read every line; roughly 80% of agent-opened pull requests in the rewrite weren't read deeply",
    "A Claude classifier now decides which changes need a human reviewer, and how many",
    "Cloud Managed Agents was redesigned from first principles mid-beta and runs on about a third of the CPU",
    "A Claude shadows the API on-call rotation to filter noise; agents also fix red CI and hunt for bugs",
    "The coding interview has been **phased out**, replaced by experiments with coding-agent interviews; teams skew more senior",
    "Lesse's answer to the identity crisis: raise the ambition level, and go deep in security, auth and infrastructure",
]

THEMES = [
    {
        "id": "rust-rewrite", "tags": ["dev-workflow", "ai-infra"], "color": "green",
        "badge": "Shipped migration", "status": "PYTHON TO RUST · 5-6 MONTHS",
        "title": "The whole Claude API layer was rewritten in Rust in months",
        "lead": "A CPU crunch forced the move, and models writing the code made Rust a practical choice for a team without Rust experience.",
        "bullets": [
            "The layer covers auth, tokenization, billing and safety checks on a multi-region, multi-cloud CPU cluster; requests can stay open for **up to an hour**",
            "It began as a single-threaded Python monolith in one GCP region, chosen about three years ago so a tiny team could work easily with research; a Super Bowl commercial and surging volume left the company wanting more CPU than clouds would easily give",
            "Go was picked for new services last year for developer experience; Rust won here for efficiency and memory safety, with compile-time checks acting as extra verification for agents. Lesse had never written Rust, and puts syntax at about 75% the model's job, 25% the engineer's curiosity",
            "A senior engineer proposed going all at once: a thin **Python front door** ran each request through Python and shadowed it through Rust, with Python as fallback until the door was removed",
            "Customer prompts and completions can't be inspected, so the team matched everything up to the inference layer plus output token counts, then drove the difference down day by day",
            "When a beta went GA on the Python side unannounced, shadow errors spiked; linting and static analysis then forced other teams to ship the Rust version too",
            "At Stripe a comparable Ruby-or-Java choice stalled on people learning the language; Betterment spent hours on Hartl's Rails tutorials. That up-front investment now largely disappears",
        ],
        "quote": {"text": "as long as you can really boil something down to like make it verifiable in some way, then you don't have to look at every single line of Rust code that's getting written", "cite": "— Katelyn Lesse"},
        "watch": "Lesse is describing Anthropic's own systems built with Anthropic's own models.",
        "names": [
            {"name": "Anthropic", "blurb": "Rebuilt its API layer in Rust", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Stripe", "blurb": "Lesse's earlier employer; V2 APIs stayed in Ruby", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "review-classifier", "tags": ["dev-workflow"], "color": "amber",
        "badge": "Practice shift", "status": "HUMAN REVIEW BY EXCEPTION",
        "title": "A classifier, not a rule, decides who reviews a change",
        "lead": "Mandatory human review is giving way to verification plus a Claude that routes only risky changes to people.",
        "bullets": [
            "The classifier runs on every change and decides whether it needs a human, how many and from which teams, or can merge directly",
            "Mechanical work such as **SDK version bumps** goes end to end: one Claude opens the pull request, another reviews it against the intended outcome, then it merges and deploys",
            "Only a small number of change types merge with no human today, with strong goals to ratchet that up; risky changes and uncomfortable systems still get human eyes",
            "In the Rust rewrite the team would probably say about 80% of agent pull requests weren't read deeply; around 20% needed digging into the details",
            "Unit of work has moved up: engineers plan a whole project with Claude, and agents spawn their own tasks and report back in Slack, asking before pinging other teams",
        ],
        "quote": {"text": "there's just more aspects of the process that are totally like human out of the loop now", "cite": "— Katelyn Lesse"},
        "watch": "Lesse calls the 80% a likely team estimate, not a measured figure.",
        "names": None,
    },
    {
        "id": "managed-agents", "tags": ["ai-infra", "dev-workflow"], "color": "green",
        "badge": "Design lesson", "status": "GREENFIELD REDESIGN",
        "title": "Managed Agents: take the harness out of the sandbox",
        "lead": "The easy design of booting Claude Code inside a sandbox failed on four counts, so the team threw it out and rebuilt it.",
        "bullets": [
            "The first version spawned a sandbox and booted Claude Code inside it for both API customers and Claude Code on web and mobile; it shipped in early beta",
            "Problems: a dead sandbox killed the agent, users waited for two boots before the first token, credentials sat next to the model, and every agent burned a CPU or more",
            "Redesign: the harness runs on a **durable server**, session storage is separate, and sandboxes are spawned only to execute work",
            "A side proxy holds credentials in a vault and injects them at egress, so they never enter the sandbox",
            "The new system averages about **a third of the CPU**; idea to rollout took roughly 5-6 months and was built in Go with most effort on API abstractions and architecture, not code",
        ],
        "quote": {"text": "we ended up going back to the drawing board a bit", "cite": "— Katelyn Lesse"},
        "watch": "Claude Managed Agents is a product Lesse's team sells.",
        "names": None,
    },
    {
        "id": "agents-in-ops", "tags": ["dev-workflow", "ai-infra"], "color": "amber",
        "badge": "In progress", "status": "A SOFTWARE FACTORY IN ALL BUT NAME",
        "title": "Agents now take the first page, fix red CI and hammer for bugs",
        "lead": "Agents are spreading from writing code into review, deploy, QA and on-call.",
        "bullets": [
            "A Claude has shadowed the API on-call rotation for months: it first decides noise or real, and on real pages often has a diagnosis and proposed fix before the human reaches a laptop",
            "Ambient agents fix flaky tests when CI goes red; QA agents built by the platform acceleration team hammer systems against a human-written spec and open pull requests",
            "A central infra developer acceleration team built Scion, the new source control for the surge in changes; platform acceleration builds on top, and any engineer can build tools",
            "Human hours spent on tooling have gone **up** as work turned agentic, as engineers chase fewer humans in the loop; one side experiment, a Slack channel running a multi-agent team, morphed into standing jobs like vulnerability scanning",
            "Daily work is mostly Slack with one Claude across DMs and channels (the model behind Claude Tag), plus Claude Code and Cowork for hands-on ideation",
            "Onboarding is largely asking Claude: MCP servers connect internal systems, and new joiners get interactive diagrams, prose or podcast-style explainers from the codebase, which had no full documentation",
        ],
        "quote": {"text": "what we have had happening over the past like many months is we've had a Claude shadowing our on-call", "cite": "— Katelyn Lesse"},
        "watch": "Letting Claude resolve real incidents without waking anyone is the goal, not yet the practice.",
        "names": None,
    },
    {
        "id": "teams-hiring", "tags": ["career", "dev-workflow"], "color": "amber",
        "badge": "Org change", "status": "CODING INTERVIEW PHASED OUT",
        "title": "Coding interviews are gone, teams skew senior, ownership stays",
        "lead": "Hiring and leveling changed; two-pizza teams accountable for their systems did not.",
        "bullets": [
            "Candidates who failed the coding round were crushing every other interview; it was phased out across product and platform teams, with trials of reviewing agent-written code or designs and building with a coding agent",
            "A replacement must be gradeable and resist bias, the things that made algorithm interviews convenient; design and past-project interviews are unchanged",
            "Teams are still 5-10 people but skew more senior: anyone designs and coordinates, then orchestrates Claudes instead of handing specs to mid-level engineers",
            "Levels, promotions and reviews remain (everyone is member of technical staff with numeric levels); project duration no longer proxies complexity, so **impact** decides",
            "A technical product manager built and shipped a prompt-cache diagnostics dashboard in the developer console with Claude in Slack, with engineers available to review; core API changes aren't there yet",
            "The owning team still gets paged, whether the change came from another team, a PM or an ambient agent",
            "Feedback norms are unchanged: no surprises at review time, and mostly transparent to the person",
        ],
        "quote": {"text": "someone might not pass that coding interview, but they would like crush all the rest of the interviews", "cite": "— Katelyn Lesse"},
        "watch": "No settled replacement yet; host Gergely Orosz expects interview loops to get more subjective and is skeptical PMs shipping code will become common elsewhere.",
        "names": None,
    },
    {
        "id": "identity-crisis", "tags": ["career", "dev-workflow"], "color": "gray",
        "badge": "Career view", "status": "ADVICE TO ENGINEERS",
        "title": "Engineers' identity crisis: raise the ambition level",
        "lead": "Lesse argues agent teams won't solve big problems until humans solve the security, identity and infrastructure problems underneath.",
        "bullets": [
            "Engineers who love solving hard problems are thriving; those whose identity was typing code are struggling",
            "Customers are starting to run persistent agents across the Gantt-chart-like stages of an FDA drug submission; a legal AI customer wants whole diligence runs, not just contract review",
            "Become deep in security, auth or infrastructure, not to fix today's single bug (an agent can) but to see where harder problems are heading",
            "Open frontiers include better tool access via MCP, which engineers on Lesse's team created, and **MHS**, a model hardware standard for lab equipment and robotics",
            "Coordination stays the core of the job: aligning teams and agents; less fun maintenance is what Lesse hopes agents absorb",
            "Orosz's skyscraper analogy: finishing the first one created more civil engineering work, not less; bad apps like British Airways' can now be rewritten in months",
        ],
        "quote": {"text": "all you need to really do is raise your ambition level", "cite": "— Katelyn Lesse"},
        "watch": "Anthropic sells the agent platform these ambitious workflows run on.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F9EA", "tag": "Verification", "title": "Make output checkable (shadow traffic, compile checks, token counts) before letting agents write at scale"},
    {"icon": "\U0001F6A6", "tag": "Code review", "title": "Classify changes by risk and automate only the mechanical ones first"},
    {"icon": "\U0001F511", "tag": "Agent security", "title": "Keep credentials and the harness outside the sandbox that runs agent work"},
    {"icon": "\U0001F4DF", "tag": "On-call", "title": "Give an agent the noise-or-real triage before it gets to act on incidents"},
    {"icon": "\U0001F465", "tag": "Hiring", "title": "Test how candidates direct and review agents, not hand-written algorithms"},
    {"icon": "\U0001F680", "tag": "Careers", "title": "Take on a more ambitious problem and build depth in security or infrastructure"},
]

HOT_TAKES = [
    {"take": "It's really starting to not matter.", "cite": "— Katelyn Lesse (on knowing specific languages)", "why": "Dismisses a core piece of engineering identity"},
    {"take": "the implementation details, the like nitty-gritty syntax of how exactly the code gets written just doesn't matter nearly as much anymore", "cite": "— Katelyn Lesse", "why": "Contrarian to craft culture"},
    {"take": "the model will write the code better than you probably would have yourself", "cite": "— Katelyn Lesse", "why": "Ranks model above the engineer"},
    {"take": "My take is that most companies will drop the coding interview eventually", "cite": "— Gergely Orosz", "why": "Industry-wide prediction"},
    {"take": "it wouldn't be a great job if all he did was like sit there and watch a Slack thread", "cite": "— Katelyn Lesse", "why": "Says babysitting agents isn't the role"},
]

CLAIMS = [
    {"who": "Gergely Orosz", "claim": "Most companies will eventually drop the coding interview, and hiring will get more subjective", "metric": "coding interview", "target": "dropped at most companies", "by": None, "condition": None, "entity": None},
    {"who": "Katelyn Lesse", "claim": "Anthropic aims for far more changes to merge with no human review", "metric": "human-free merges", "target": "rising from a small number", "by": None, "condition": None, "entity": "Anthropic"},
    {"who": "Katelyn Lesse", "claim": "Claude should eventually handle more real incidents without waking a human", "metric": "pages reaching humans", "target": "fewer", "by": None, "condition": "once it can be trusted", "entity": "Anthropic"},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F464", "title": "Lesse switched from chemical engineering to computer science, spent almost seven years at Betterment (starting on its 401k line, managing early), then joined Stripe Capital, Stripe's lending business", "tag": "Background"},
    {"icon": "\U0001F50C", "title": "A lot of Claude API traffic comes from companies' own internal agent platforms, not just products like Cursor", "tag": "Platform"},
    {"icon": "\U0001F3ED", "title": "Anthropic doesn't call it a **software factory** internally, though Lesse says that is how it works", "tag": "Culture"},
    {"icon": "\U0001F4AC", "title": "Orosz quotes Thariq: technical people are sad their skills seem useless while others wish they were more technical to use agents better", "tag": "Careers"},
    {"icon": "\U0001F4B3", "title": "Lesse notes Max plans now come with API credits, enough to start building persistent agents on Managed Agents", "tag": "Product"},
    {"icon": "\U0001F6D2", "title": "Orosz cites Shopify rewriting as an example of ambition now open to smaller teams", "tag": "Industry"},
    {"icon": "\U0001F4DA", "title": "Book pick: Project Hail Mary, for a human and an alien learning to communicate, relatable to working with AI", "tag": "Recommendation"},
]

GLOSSARY = [
    {"term": "Messages API", "def": "Anthropic's core stateless API that serves every Claude token, for customers and its own apps."},
    {"term": "Shadow traffic", "def": "Running live requests through a new system alongside the old one and comparing results."},
    {"term": "Harness", "def": "The program that drives an agent's loop: calling the model, running tools, keeping state."},
    {"term": "Ambient agent", "def": "An agent that runs persistently and acts on events without a person starting it."},
    {"term": "Two-pizza team", "def": "A team of roughly five to ten people, small enough to understand and own its system."},
]
