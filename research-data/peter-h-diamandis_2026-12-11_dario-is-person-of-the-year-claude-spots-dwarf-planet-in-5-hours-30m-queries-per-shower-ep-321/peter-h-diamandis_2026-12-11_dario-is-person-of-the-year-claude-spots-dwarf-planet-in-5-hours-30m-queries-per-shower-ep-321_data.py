META = {
    "title": "Dario Is Person of the Year, Claude Spots Dwarf Planet in 5 Hours, 30M Queries per Shower | EP #321",
    "channel": "Peter H. Diamandis",
    "speakers": "Peter H. Diamandis, Alex Wissner-Gross, Dave Blundin, Salim Ismail",
    "date": "2026-12-11",
    "video_url": "https://youtu.be/uOB3NkwkiCE",
    "thread_line": "7 threads · Dario and governance · Chinese open weights · CIA and privacy · control vs merging · brain models · energy and water · AI discovery",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Time named Dario Amodei its 2026 person of the year; he floated merging AI labs as one of 20 ideas worth considering.",
    "Open-weight models went from **28%** to 78% of OpenRouter traffic, yet closed US models still take 75% of the dollars.",
    "Washington Post: the CIA now shares intelligence with OpenAI, Anthropic, Google, Meta and xAI.",
    "Meta's open-source brain model got **71%** of typed characters right from brain activity; Alex calls it the start of human uploading.",
    "OpenAI reports **0.33 Wh** and 0.002 ml of onsite water per average ChatGPT or Codex query.",
    "Claude Fable 5.2 found a dwarf-planet candidate in five hours from public telescope data.",
]

THEMES = [
    {
        "id": "dario-governance",
        "tags": ["policy", "geopolitics", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "DARIO NAMED PERSON OF THE YEAR",
        "title": "Dario Amodei's big year, and how AI labs should be controlled",
        "lead": "Amodei puts a lab merger on the table; the panel rejects nationalization",
        "bullets": [
            "Time's editor in chief Sam Jacobs: Amodei pioneered a new form of intelligence and leads an epic defining race; earlier picks include Trump, Taylor Swift, Zelensky and, in 2021, Elon Musk. Salim: one hero no longer fits a distributed technology, though AI dominated a year with the **biggest IPO** in history.",
            "Asked about Sam Altman's October idea of merging the AI companies, Amodei listed government coalitions and a merger as options, one of maybe 20 ideas worth considering as capabilities rise next year.",
            "Alex: Amodei's safety remarks to Time single out Nvidia and Meta and cast shade on American **open-weight** models, which is anti-competitive while Anthropic hands wet-lab experiments to AI.",
            "Alex: Anthropic asks for regulation, then dislikes it when it arrives, citing the Department of War incident and the Mythos moment.",
            "Dave: the US and China being the only two AI superpowers makes coordination possible, but a new world government overnight is a non-starter and time is short before the next summit.",
            "One panelist thinks Amodei and Altman are largely **out of their depth**; another notes strong talk that 2027 is the hard-takeoff year.",
        ],
        "quote": {"text": "Nationalizing it sounds like about the worst.", "cite": "— Dave Blundin"},
        "watch": "Dave likes that Amodei says what is on his mind, as Musk does; Alex reads the same remarks as competitive positioning.",
        "names": [
            {"name": "Anthropic", "blurb": "Its CEO is Time's person of the year; accused of anti-competitive safety framing", "stance": "UNCERTAIN", "conviction": "None", "horizon": None},
            {"name": "Nvidia (NVDA)", "blurb": "Funds open-weight labs; singled out in Amodei's remarks", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Meta (META)", "blurb": "By one count has the strongest US open-weight model", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "open-weights-china",
        "tags": ["software", "geopolitics", "finance"],
        "color": "amber",
        "badge": "Contested",
        "status": "OPEN WEIGHTS TAKING TRAFFIC",
        "title": "Cheap Chinese models take the tokens, closed US labs keep the money",
        "lead": "The panel sees free good-enough models as the pressure on OpenAI and Anthropic",
        "bullets": [
            "WSJ, with a Semafor graph: open-weight share of OpenRouter traffic rose from **28%** in November 2024 to 78%; 78% of open-weight use is Chinese and DeepSeek alone is 65%.",
            "DeepSeek's latest Flash model is **30x** cheaper than Claude Opus 5.5, which has about 3% of token traffic but ranks first on spend; closed US models take 75% of dollars.",
            "Chinese labs said this week they are well behind, with none in the top 10 on Artificial Analysis; Senator Tom Cotton introduced a bill to promote American open models.",
            "Dave: Chinese models are only a couple of months behind, so charging 30x is precarious; Amazon has a new model out to catch up and US open weights will improve very fast.",
            "Dave: frontier products are restricted for AI research, biotech and chemistry, so Anthropic is moving into wet labs and an AI financial advisor to use its best internal models itself.",
            "US optimizes for maximum intelligence and China for intelligence per dollar, a Christensen innovator's dilemma; one panelist expects **US** open-source models to win in the end.",
            "Cheap Chinese copies have often collapsed US makers, but Dave expects a cyber or other incident to force a Washington-Beijing negotiation, with logging or limits needed after at most one more leap.",
        ],
        "quote": {"text": "The cheaper technology doesn't have to be better.", "cite": "— Moonshots panelist"},
        "watch": None,
        "names": [
            {"name": "DeepSeek", "blurb": "Majority of open-weight traffic on price", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "OpenAI", "blurb": "Pricing exposed to good-enough free models", "stance": "UNCERTAIN", "conviction": "None", "horizon": None},
            {"name": "Anthropic", "blurb": "Leads on spend; moving into its own products", "stance": "UNCERTAIN", "conviction": "None", "horizon": None},
            {"name": "OpenRouter", "blurb": "Source of the traffic and spend shares", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Amazon (AMZN)", "blurb": "New model in a hurry to catch up", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "cia-privacy",
        "tags": ["geopolitics", "policy", "software"],
        "color": "amber",
        "badge": "Confirmed event",
        "status": "CIA SHARING INTELLIGENCE",
        "title": "The CIA starts briefing US AI labs, and privacy gets written off",
        "lead": "Frontier labs are being treated like defense contractors",
        "bullets": [
            "Washington Post: the CIA shares top secret intelligence and analysis with OpenAI, Anthropic, Google, Meta and xAI, covering where Beijing is advancing or stuck and which US technology its spy agencies target.",
            "China's spokeswoman Mao Ning said the US is blurring security and competition; Peter compared the labs to Lockheed in the Cold War and Alex said it mirrors China's long record of state-private fusion.",
            "Dave: any Chinese citizen can be forced to spy or face jail, apartment thermostats have cameras, and his firm DataSage once refused an indirect request to analyze China's internet data and answer queries on any citizen.",
            "Panel on Google: Eric Schmidt said it could make money once by trading futures on what people search; one panelist says the Fourth Amendment is essentially gone and cites microphones in **GM** cars.",
            "Dave disagrees on US government spying: it leaks far more than Google, so it could not go undiscovered.",
            "Peter: skin cells can be sequenced, sewage shows which building has more **APOE4** risk, and AI can read lips from 100 meters.",
        ],
        "quote": {"text": "Privacy is long since dead.", "cite": "— Peter H. Diamandis"},
        "watch": None,
        "names": [
            {"name": "Google (GOOGL)", "blurb": "Briefed by the CIA; sees what people search", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "xAI", "blurb": "Among the labs receiving CIA intelligence", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "control-merge",
        "tags": ["policy", "software", "mindset"],
        "color": "amber",
        "badge": "Contested",
        "status": "CONTAINMENT DEBATE",
        "title": "Contain AI, make it resilient, or merge with it",
        "lead": "Mustafa Suleyman says do not build what cannot be controlled; the panel splits",
        "bullets": [
            "Suleyman's clip: technology must stay subordinate to humanity and containable, against a growing group building it for its own sake.",
            "Alex: Microsoft is nowhere near the frontier, so the safety message also sells its enterprise management layer; Peter says Suleyman is sincere.",
            "Dave: both are true, since Microsoft would shut the message down if it hurt business; the let-it-loose chorus is a Silicon Valley one, while surveys side with Suleyman.",
            "Alex expects humans to **merge** with superintelligence by choice, as with smartphones; opting out, as some religious communities do, costs some economic agency.",
            "Salim: the internet, capitalism and scientific discovery are not controlled either; make AI resilient and access democratic, because central control raises the question of who controls the controllers.",
        ],
        "quote": {"text": "We should not create something that we can't control.", "cite": "— Mustafa Suleyman (clip)"},
        "watch": None,
        "names": [
            {"name": "Microsoft (MSFT)", "blurb": "Alex says it lost the frontier model race and sells the management layer", "stance": "NEGATIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
    {
        "id": "brain-models",
        "tags": ["biotech", "health", "software"],
        "color": "green",
        "badge": "Early signal",
        "status": "META MODEL OPEN SOURCE",
        "title": "A foundation model for brain activity points to uploading",
        "lead": "Scaling laws now appear in brain data",
        "bullets": [
            "Meta's Universal Brain Model trained on **113,000 hours** from over 35,000 people across 500 studies, about 13 years of recordings, and reads five kinds of brain scans from EEG to fMRI.",
            "It got **71%** of typed characters right but picks the right image only 16% of the time; text decoding is early and it is open source.",
            "Alex separates behavioral, functional (EEG, fMRI, fNIRS; about a cubic millimeter and one second) and structural uploading (Neuralink or fatal preservation); he credits early work by Meta-affiliated Jean-Rémi King from about 2022.",
            "Dave: complexity is irrelevant; whatever can be validated fast gets cracked, as math and coding show, which is why Anthropic has a wet lab and Lila Sciences exists.",
            "Over **100** brain-computer interface companies, resolution at single neurons with synapses harder; ultrasound and near-infrared firms such as Mary Lou Jepsen's Openwater and one backed by Sam Altman work from outside the head.",
            "Peter: headsets could let users pick calm, awake or sleep, and the data helps with stroke and cognitive decline; Kurzweil expected nanotech mapping, which Alex says this route may not need.",
        ],
        "quote": {"text": "we're finally on the scaling ramp to human uploading", "cite": "— Alex Wissner-Gross"},
        "watch": "Peter called this a very weak form of uploading without the connectome. A panelist said they are invested in six BCI companies.",
        "names": [
            {"name": "Meta (META)", "blurb": "Released the open-source brain model", "stance": "POSITIVE VIEW", "conviction": "None", "horizon": None},
            {"name": "Neuralink", "blurb": "Invasive route to neuron-level resolution", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Lila Sciences", "blurb": "Automated lab for fast validation", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Openwater", "blurb": "Outside-the-head neurotech", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "energy-water",
        "tags": ["energy", "ai-infra"],
        "color": "green",
        "badge": "Company figures",
        "status": "OPENAI REPORT, DATA AS OF JULY 2026",
        "title": "OpenAI puts numbers on energy and water per query",
        "lead": "Per query the footprint is tiny",
        "bullets": [
            "Average ChatGPT or Codex query: **0.33 Wh**, about 15 seconds of TV, and 0.002 ml of onsite water, about a sesame seed.",
            "A McDonald's hamburger takes **2,400 liters** of water, about 1.2 billion times a query; Dave liked the framing of 30 million queries per shower.",
            "Salim: add the water used to make the electricity; golf courses still use about **50x** the water of data centers.",
            "Salim: measure value per unit of energy and what AI replaces; ChatGPT diagnosed a failed diode in his Sony TV from seven buzzes, a $50 board fix.",
            "Dave expects photonics to cut energy at least **100x**, at the upper bound a million x, and says data centers could run on zero water with dehumidifiers.",
            "Alex: data-center footprint mattered 15 to 20 years ago, and labs are now judged unfairly; he would not want humans judged by their water use.",
        ],
        "quote": {"text": "I think the more interesting metric is not kind of like energy per query, it would be value created per unit of energy.", "cite": "— Salim Ismail"},
        "watch": "The figures are OpenAI's own and the water figure is onsite only.",
        "names": [
            {"name": "OpenAI", "blurb": "Published per-query energy and water figures", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "ai-discovery",
        "tags": ["space", "software"],
        "color": "green",
        "badge": "Confirmed event",
        "status": "DWARF PLANET CANDIDATE",
        "title": "Claude finds a dwarf-planet candidate, and old data becomes a target",
        "lead": "One person with one prompt can now make a discovery",
        "bullets": [
            "Nolan, a University of Toronto PhD student, asked Claude Fable 5.2 to find Planet Nine; it wrote its own software, tested it on fake objects planted in real images and searched public TESS telescope databases.",
            "In **five hours** it found a bright candidate 700 to 900 km across, about a third of Pluto's diameter and near Ceres in size, twice as far from the Sun as Pluto.",
            "An MIT team found it independently, named it TESS TNO2 and invited Nolan to co-author; the paper asks how many discoveries sit in unexplored archives.",
            "Alex: given enough superintelligence, anything surprising in the solar system gets found, including UAPs, from data overhangs such as sky plates back to the 1950s; math results are already flooding in.",
            "Salim: decades of experiments looked for one thing; AI can find what was missed.",
            "Dave: the unexplored databases in physics, biology, EEG and especially **corporate** data are a one-time window.",
        ],
        "quote": {"text": "we only have this moment once in human history", "cite": "— Dave Blundin"},
        "watch": "It is a candidate, not Planet Nine.",
        "names": [
            {"name": "Anthropic", "blurb": "Its Claude model made the find", "stance": "POSITIVE VIEW", "conviction": "None", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "🎯", "tag": "Markets", "title": "Track token share against dollar share: the gap is what closed labs are selling."},
    {"icon": "💸", "tag": "Models", "title": "Route routine work to cheap open models and keep frontier spend for tasks that earn it."},
    {"icon": "🏛️", "tag": "Policy", "title": "Watch the next US-China summit for any logging or limits on frontier models."},
    {"icon": "🔒", "tag": "Privacy", "title": "Treat devices and public data as observable and decide what you share."},
    {"icon": "🗄️", "tag": "Research", "title": "Point an AI agent at an archive you own and ask what was missed."},
]

CLAIMS = [
    {"who": "Dave Blundin", "claim": "OpenAI, Anthropic and probably Google release another wave of frontier models before Christmas, as the current theory goes.", "metric": "model releases", "target": "new frontier wave", "by": "2026-12-25", "condition": None, "entity": "OpenAI"},
    {"who": "Dave Blundin", "claim": "A real Washington-Beijing negotiation on AI follows a cyber or other incident within the next few months.", "metric": "US-China AI negotiation", "target": "talks happen", "by": "next few months", "condition": "a damaging incident", "entity": "China"},
    {"who": "Dave Blundin", "claim": "Photonics cuts AI energy use by at least 100x.", "metric": "energy per computation", "target": "100x-1,000,000x lower", "by": None, "condition": "photonics come online", "entity": None},
    {"who": "Dario Amodei", "claim": "As capabilities rise next year, unusual oversight ideas will have to be considered.", "metric": "oversight ideas", "target": "out-of-the-box options considered", "by": "2027", "condition": None, "entity": None},
    {"who": "Alex Wissner-Gross", "claim": "Models of brain activity amount to early human mind uploading over the next few years.", "metric": "functional uploading", "target": "achieved", "by": "next few years", "condition": "more data, compute and larger models", "entity": None},
]

RELATIONS = [
    {"from": "DeepSeek", "rel": "competes_with", "to": "Anthropic", "note": "far cheaper per token"},
]

HOT_TAKES = [
    {"take": "Biology is ring fenced by its purported complexity. No, wrong.", "cite": "— Alex Wissner-Gross", "why": "dismisses biology exceptionalism"},
    {"take": "I think we'll merge with it.", "cite": "— Alex Wissner-Gross", "why": "rejects containment framing"},
    {"take": "I think Mustafa is talking his own book.", "cite": "— Alex Wissner-Gross", "why": "questions a lab leader's motive"},
    {"take": "Nationalizing it sounds like about the worst.", "cite": "— Dave Blundin", "why": "against lab nationalization"},
    {"take": "Privacy is long since dead.", "cite": "— Peter H. Diamandis", "why": "contrarian dismissal"},
    {"take": "I think astronomy is cooked", "cite": "— Alex Wissner-Gross", "why": "a whole field"},
]

OTHER_NEWS = [
    {"icon": "📰", "title": "Sources referenced: Time, 60 Minutes, the Wall Street Journal, Semafor, Washington Post and Linus Torvalds' line that enough eyeballs make every bug shallow.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Open-weight model", "def": "A model whose weights anyone can download and run."},
    {"term": "Functional uploading", "def": "A model of a brain built from recordings of its activity, as opposed to mapping its structure."},
    {"term": "Connectome", "def": "The map of every neural connection in a brain."},
    {"term": "Data overhang", "def": "Data already collected that nobody has had the capacity to analyze."},
]
