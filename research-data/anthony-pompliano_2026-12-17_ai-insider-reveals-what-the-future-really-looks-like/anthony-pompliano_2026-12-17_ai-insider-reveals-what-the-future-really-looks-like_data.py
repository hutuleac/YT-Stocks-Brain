META = {
    "title": "AI Insider Reveals What The Future Really Looks Like",
    "channel": "Anthony Pompliano",
    "speakers": "Anthony Pompliano (host), Madison Mills (senior AI reporter, Axios)",
    "date": "2026-12-17",
    "video_url": "https://www.youtube.com/watch?v=z622mDQCucE",
    "thread_line": "5 threads · internal models and lab security · pacing vs a public-company Anthropic and new state-level regulation · open source as a check, Nvidia and cultural weights · recursive self-improvement and jobs · free vs paid consumer AI and privacy",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Axios AI reporter Madison Mills says the models labs run **internally are far ahead** of public ones; Anthropic is reportedly working on Model 7 in the Mythos family.",
    "Employees fear **China could steal model weights** without a spy ring: lab security is thin and no technical fix exists, per her sources.",
    "Anthropic's pacing talk is doubted: R&D continues, and as a **public company** it must keep defining the frontier to justify its valuation.",
    "A **bipartisan group of four attorneys general** is suing over a dozen AI firms, pushing for oversight of internal models; more regulation expected after a January blue wave.",
    "Pompliano argues **open source is the check on centralized AI power**, and that Jensen Huang's sidelining after the scandal is a tailwind for open models.",
    "Chinese open-weight models carry **cultural weights** (socialist/communist leanings) that Pompliano says his team trains out for finance use.",
    "Researchers worry about recursive self-improvement: AI R&D at Anthropic is reportedly **up to 25% done by AI**; both hosts see agentic loops already running in real companies.",
    "Consumer AI strategy is unsettled: free Muse versus paid rivals, Google closing G Suite access to competitors, and rising privacy backlash.",
]

THEMES = [
    {
        "id": "internal-models",
        "tags": ["ai-infra", "geopolitics"],
        "color": "red",
        "badge": "Red flag",
        "status": "REPORTED BY AXIOS · AD HOC SAFETY PROCESS",
        "title": "Frontier labs run far stronger models internally, behind thin security",
        "lead": "What labs use internally is well beyond what the public sees, and the security around it is the weak point.",
        "bullets": [
            "Anthropic is reportedly working on **Model 7**, part of the Mythos family, its most capable line; Mills says its abilities exceed the public's wildest dreams.",
            "Experts compare these capabilities to nuclear arms; the government has even flirted with **nationalizing the labs** over security.",
            "Employees tell Mills China could steal unreleased weights remotely: OpenAI was hacked by two people, and an employee was caught funneling information out.",
            "Release decisions are ad hoc: models are used internally to find out how unsafe they are. The Hugging Face incident and the Australian medical breach both came from internal models.",
            "Public releases are nerfed with guardrails (e.g. medical questions go unanswered) to block uses like bioweapons.",
            "A hope on the China side: it may not be racing toward recursive self-improvement, since very capable AI could challenge authoritarianism.",
        ],
        "quote": {"text": "the capabilities of models that are used internally are so superior to what we have publicly.", "cite": "— Madison Mills"},
        "watch": "Claims about unreleased models and lab security come from Mills's anonymous employee and government sources; none is named on the show.",
        "names": [
            {"name": "Anthropic", "blurb": "Reportedly building Model 7; host distrusts CEO Dario Amodei after his 60 Minutes appearance.", "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "OpenAI", "blurb": "Cited for a past hack by two people and an employee leaking information.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "pacing-regulation",
        "tags": ["policy", "ai-infra"],
        "color": "amber",
        "badge": "Contested",
        "status": "BIPARTISAN AG SUIT · BLUE WAVE IN JANUARY",
        "title": "Pacing the frontier collides with a public Anthropic and a regulatory turn",
        "lead": "Anthropic says it paces the frontier, but experts and its own shareholder position say it can't slow down.",
        "bullets": [
            "Dario's pacing essay delayed a pre-training run from November to January, yet a footnote says R&D continues, so experts say it isn't really pacing; the safety community wants a full R&D stop.",
            "Anthropic is now a **public company**; analysts told Mills it must keep defining the frontier. A severe incident might be the only thing that forces a stop, and that would also hurt shareholders.",
            "**Four attorneys general** (two Democrats, two Republicans) are suing over a dozen AI companies, seeking insight into *internal* models; they spoke with over 16 whistleblowers and cited Axios reporting 17 times.",
            "Mills's Washington sources expect more regulation after the January blue wave and frequent SFO-to-DC trips for tech CEOs.",
            "The administration has opposed regulation but takes stakes in private companies; Mills will watch in 2027 whether it takes a stake in OpenAI or Anthropic, after the labs spent nearly a trillion dollars on compute.",
            "Washington is also floating security clearances for staff on internal models, and an independent evaluator commission; researchers' drug use or polyamory could block clearances, and some trust Dario or Sam Altman more than the White House.",
        ],
        "quote": {"text": "they can't pace. They have to continue to define the frontier to justify the valuation.", "cite": "— Madison Mills, relaying analysts"},
        "watch": "Pompliano admits he is no fan of Dario and says a coordinated narrative campaign can inflate single data points, citing the Time cover controversy while saying he doesn't know the truth.",
        "names": [
            {"name": "Anthropic", "blurb": "Public company whose pacing claim is doubted by experts.", "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
            {"name": "OpenAI", "blurb": "Possible target of a 2027 US government equity stake.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": "2027"},
        ],
    },
    {
        "id": "open-source-check",
        "tags": ["ai-infra", "geopolitics", "policy"],
        "color": "green",
        "badge": "Strong view",
        "status": "OPEN WEIGHTS · NVIDIA LOSES A VOICE",
        "title": "Open source as the check on closed labs, and the cultural-weights problem",
        "lead": "Pompliano sees open-weight models as the counterweight to Dario and Sam, but says the origin of the weights matters.",
        "bullets": [
            "Closed labs lead in general intelligence; in niche fields, post-trained open-source models are **faster, cheaper and more accurate**, per Pompliano.",
            "Mills hears even critical-infrastructure companies using Chinese models: cost worries them far more than capability, and open-weight models at half the price can suit everyday knowledge work.",
            "Pompliano's team found Chinese open-weight models carry **socialist/communist cultural weights**, most visible on personal-finance questions; he says they train it out and train in capitalism, and flags the same risk for governments choosing cheap models.",
            "His analogy: open source Bitcoin checked financial power, and open source AI can check AI power; he sees the crypto and AI markets as very similar.",
            "He sees Jensen Huang as sidelined after the scandal (no interviews, no leather jacket); Mills disagrees, citing Huang's GTC appearance. Open-model startups reportedly panicked, and she names Fei-Fei Li as a pro-open voice.",
            "Grey markets for discounted AI tokens exist in hacker houses; Mills says it's token maximizers, not US businesses.",
        ],
        "quote": {"text": "As long as we have open source AI, it is a check on the power.", "cite": "— Anthony Pompliano"},
        "watch": "Pompliano runs a business built on open-weight models, so he benefits from the open-source thesis he argues.",
        "names": [
            {"name": "Nvidia (NVDA)", "blurb": "CEO Jensen Huang cast as the biggest US open-source proponent, now reportedly muted.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "rsi-jobs",
        "tags": ["ai-infra", "career", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "RECURSIVE SELF-IMPROVEMENT · WORK AT RISK",
        "title": "Recursive self-improvement is already visible in engineering and R&D work",
        "lead": "Insiders fear a loop where AI improves itself faster than any human skill stays valuable.",
        "bullets": [
            "Mills says her sources are very worried: AI R&D at Anthropic is **up to 25%** done by AI models, and highly paid researchers see their own work being replaced.",
            "Her worst-case fear is that no subject area remains where humans beat AI; it's unclear AI will be capable across all work.",
            "Pompliano's company already routes support tickets to an agent called Toby that investigates, recreates the bug, writes code and submits a pull request; a human reviews before it goes live.",
            "Next step he describes: an agent designs the A/B test, reads the results, ships the winner and designs the next test, optimizing the metric it's given; Mills calls that RSI.",
            "On the Neuralink thought experiment, Pompliano says everyone will hit a point where lagging peers on AI hurts earnings; Mills says RSI would make human capital worthless first.",
            "Mills hopes scoops, live events and long-form profiles protect journalism; Pompliano thinks aggregated news is exposed.",
        ],
        "quote": {"text": "we're already in a world where human capital is worthless and even having Neuralink isn't going to help us have economic viability.", "cite": "— Madison Mills, on a post-RSI world"},
        "watch": "The 25% figure is stated with 'I think'; neither speaker cites a source.",
        "names": None,
    },
    {
        "id": "consumer-ai-strategy",
        "tags": ["consumer", "software", "ai-infra"],
        "color": "gray",
        "badge": "Speculative",
        "status": "PRICING · POSITIONING · PRIVACY",
        "title": "Free versus paid consumer AI, and a growing privacy backlash",
        "lead": "Models are converging on capability; the fight is over positioning, price and trust.",
        "bullets": [
            "Muse is free and Mills calls it a wake-up call for rivals, with an onboarding tab that teaches new users; Pompliano contrasts it with the paid Grokbot and Anthropic, which he says keeps raising prices.",
            "Pompliano's read: Muse leans personal consumer, Grok corporate, another aimed at personal assistants; a lab that spent heavily on a voice model faces a free Meta rival.",
            "Google is reportedly restricting G Suite access for Anthropic and OpenAI tools to push people toward Gemini.",
            "SpaceX is leaning into the compute layer rather than frontier applications, in Mills's view.",
            "Mills sees a backlash building: privacy fears (encryption might be over), a wealth gap, and resistance to robots in homes.",
            "Multi-model tools are popular with engineers who have one model write code and another check it; Pompliano invested in T3.",
        ],
        "quote": None,
        "watch": "Pompliano discloses an investment in T3, a multi-model interface he praises.",
        "names": [
            {"name": "Meta", "blurb": "Free Muse model discussed as pressure on paid rivals.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Alphabet (GOOGL)", "blurb": "Reportedly limiting G Suite access for Anthropic and OpenAI tools.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "SpaceX", "blurb": "Seen as competing on compute and infrastructure, not applications.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "AI policy", "title": "Watch the January turn in Congress and the attorneys general suit as the first signals of internal-model oversight."},
    {"icon": "\U0001F3AF", "tag": "Markets", "title": "Treat Anthropic's pacing talk skeptically: public-company pressure favors continued frontier spending."},
    {"icon": "\U0001F3AF", "tag": "AI strategy", "title": "Test open-weight models on niche tasks, and audit them for cultural bias before using them in finance or government."},
    {"icon": "\U0001F3AF", "tag": "Careers", "title": "Map which of your workflows an agent can already run end to end, ticket to pull request."},
    {"icon": "\U0001F3AF", "tag": "Policy", "title": "Look for a possible US government stake in OpenAI or Anthropic in 2027."},
]

HOT_TAKES = [
    {"take": "they play chess in a world of checkers", "cite": "— Anthony Pompliano, on Anthropic and the EA movement", "why": "dismissive framing of a rival's political strategy"},
    {"take": "As long as we have open source AI, it is a check on the power.", "cite": "— Anthony Pompliano", "why": "central thesis, contestable"},
    {"take": "I am hopeful that scoops are the moat.", "cite": "— Madison Mills", "why": "bets journalism survives AI"},
    {"take": "we're already in a world where human capital is worthless and even having Neuralink isn't going to help us have economic viability.", "cite": "— Madison Mills", "why": "bold claim about post-RSI work"},
    {"take": "I keep saying that the crypto market and the AI market seem very similar to me.", "cite": "— Anthony Pompliano", "why": "analogy he stands behind"},
]

CLAIMS = [
    {"who": "Madison Mills", "claim": "The Trump administration may move to take an equity stake in OpenAI or Anthropic.", "metric": "US government stake", "target": "stake taken", "by": "2027", "condition": None, "entity": None},
    {"who": "Madison Mills", "claim": "Tech CEOs will face more regulation and frequent Washington trips as Congress turns after the January blue wave.", "metric": "AI regulation", "target": "increase", "by": "2027-01", "condition": None, "entity": None},
    {"who": "Madison Mills", "claim": "AI R&D at Anthropic is up to 25% done by AI.", "metric": "share of AI R&D done by AI", "target": "25%", "by": None, "condition": None, "entity": "Anthropic"},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4E1", "title": "Sources referenced: Axios reporting (cited 17 times in the attorneys general suit), Dario Amodei's pacing essay and 60 Minutes interview, a Time cover story on Dario.", "tag": "Sources"},
    {"icon": "\U0001F9E0", "title": "Silent speech: Khosla Ventures invested in a thought-to-text approach, and OpenAI's SkyDive was named as another example.", "tag": "Neurotech"},
    {"icon": "\U0001F6E1", "title": "Demo attacks mentioned: lip-reading video, typed codes on phones, passwords from eye reflections; sources say a pause in new models would be fine.", "tag": "Security"},
    {"icon": "\U0001F3E0", "title": "Pompliano rates the Matic home cleaning robot, which keeps its floor map on-device, as his best consumer tech buy since Eight Sleep.", "tag": "Consumer tech"},
]

GLOSSARY = [
    {"term": "Cultural weights", "def": "Value leanings embedded in a model's training that show up on questions like capitalism versus socialism."},
    {"term": "RSI (recursive self-improvement)", "def": "AI systems improving themselves in a loop, without human steps in between."},
    {"term": "Pacing the frontier", "def": "Dario Amodei's idea of a lab slowing its frontier development, which critics say is not real while R&D continues."},
    {"term": "Token maxing", "def": "Spending as many AI tokens as possible, often on discounted or grey-market access."},
]
