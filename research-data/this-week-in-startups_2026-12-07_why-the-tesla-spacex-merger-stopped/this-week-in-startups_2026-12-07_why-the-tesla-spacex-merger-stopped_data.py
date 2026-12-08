META = {
    "title": "Why The Tesla & SpaceX Merger Stopped",
    "channel": "This Week in Startups",
    "speakers": "Jason Calacanis, Lon Harris",
    "date": "2026-12-07",
    "video_url": "https://www.youtube.com/watch?v=WmdGqK3kRnY",
    "thread_line": "5 threads · Tesla–SpaceX · vibe-coding shakeout · AI detection · media · Anthropic and open source",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Tesla ended merger talks with SpaceX; committees could not agree, including on valuation, and Tesla shares fell more than 10%.",
    "Jason Calacanis, a shareholder in both, expects it to happen anyway in Q2 2027.",
    "Anything is shutting down its app builder; Calacanis reads vibe coding as commoditising fast, with Lovable at 600 million in revenue.",
    "Pangram raised $50M at a reported $250M valuation; Calacanis says he would not have invested.",
    "The New York Times bought Letterboxd for $330M.",
    "Calacanis says Anthropic and OpenAI are losing credibility, and sees something to the theory that open-source opponents went after Jensen Huang.",
]


def n(name, blurb, stance="CASUAL MENTION", conviction="None", horizon=None):
    return {"name": name, "blurb": blurb, "stance": stance, "conviction": conviction, "horizon": horizon}


THEMES = [
    {
        "id": "tesla-spacex", "color": "amber", "badge": "Contested", "status": "TALKS ENDED Dec 7, 2026",
        "tags": ["space", "finance", "robotics"],
        "title": "Tesla–SpaceX is off for now; Calacanis thinks it is a pause",
        "lead": "The deal stalled on price, and Calacanis expects it back in Q2 2027.",
        "bullets": [
            "Tesla said in an SEC filing it ended talks; its special committee was dissolved. Musk had stepped back because he is the largest owner of both.",
            "CNBC sources: a possible **10 to 30% premium** on Tesla stock was discussed, with no agreement inside that range. It would have been the biggest corporate merger ever.",
            "Calacanis's read on the gap: Tesla holders (no gains in four or five years) want about $800 a share, while SpaceX is depressed because the AI trade is off.",
            "His trigger: SpaceX near **$200** (52-week high 225), roughly a $2.5 trillion value, and the deal would already be done.",
            "Case for combining: shared talent, shared bets on super intelligence, chips and Optimus, and resilience across timelines. X, xAI and Cursor already sit inside SpaceX.",
            "Counterpoint he raises himself: spun-out parts earn higher valuations; a conglomerate is more forgiving for management but does not optimise valuation.",
            "Political clock: a Democratic win in 2028 could mean 8-12 anti-M&A years.",
        ],
        "quote": {"text": "I think they're just going to take a pause for Christmas. Everybody will come back to their senses in the new year", "cite": "— Jason Calacanis"},
        "watch": "Calacanis holds shares in both companies and says he has no inside information.",
        "names": [
            n("Tesla (TSLA)", "Ended merger talks; shares fell more than 10%", "OWNS", "Medium"),
            n("SpaceX (SPCX)", "Valuation below what Tesla holders expect", "OWNS", "Medium", "Q2 2027"),
        ],
    },
    {
        "id": "vibe-coding", "color": "red", "badge": "Red flag", "status": "Shutdowns under way",
        "tags": ["software", "dev-workflow", "finance"],
        "title": "Vibe coding shakeout: app building is becoming a commodity",
        "lead": "Without a moat, an early revenue spike does not justify the entry price.",
        "bullets": [
            "Anything raised $11M at a $100M valuation in 2025 and reported a $2M revenue run rate two weeks after launch; it spent $2M on anything.com.",
            "Its editor goes dark **December 11**, hosted apps and its Skydive platform on **January 4**; users are pointed to Replit. The company says it is taking a new direction.",
            "Rocket, an Indian vibe-coding startup, announced a shutdown after a funding round fell through.",
            "Calacanis's math: a 10x on that entry needs a couple of billion in value, roughly $100M in EBITDA at 20x.",
            "Google, Claude, OpenAI and Grok can now make apps directly; Lovable at **600 million** in revenue has run away with the purpose-built end.",
            "What still defends a builder: an ecosystem like Shopify's or a deep feature set like Squarespace's.",
        ],
        "quote": {"text": "entry price does matter", "cite": "— Jason Calacanis"},
        "watch": None,
        "names": [
            n("Anything", "San Francisco startup closing its app builder"),
            n("Lovable", "600 million in revenue; seen as having run away with the category", "POSITIVE VIEW", "Medium"),
            n("Replit", "Where Anything is sending users"),
        ],
    },
    {
        "id": "pangram", "color": "amber", "badge": "Contested", "status": "$50M Series A",
        "tags": ["software", "finance"],
        "title": "Pangram: becoming the AI-writing test, but is it a company?",
        "lead": "Calacanis calls it a feature rather than a platform, with no obvious moat.",
        "bullets": [
            "$50M Series A led by Andreessen Horowitz, reportedly at **$250M**, 5x its July value. Substack has it built in.",
            "Programmer Eric S. Raymond, flagged on LessWrong, denies using AI and calls it useless garbage.",
            "CEO Max Spero said bullet points may have triggered it and that mixed human/AI text has a lot of room to improve; a cited error rate is one in 10,000.",
            "Calacanis thinks most people caught this way are lying; the likely revenue is an enterprise API, e.g. for Reddit to flag AI slop.",
            "Frontier labs may skip detection to avoid showing how many people pass off model writing as their own (his speculation).",
            "New York Times rules as read on air: staff get limited use of approved tools but AI cannot write articles; freelancers face a total ban on generative AI in writing.",
        ],
        "quote": {"text": "It's a feature, not uh like a full-on platform or product.", "cite": "— Jason Calacanis"},
        "watch": None,
        "names": [
            n("Pangram", "AI-writing detector; Calacanis would not have invested", "NEGATIVE VIEW", "Medium"),
            n("Andreessen Horowitz", "Led the Series A"),
        ],
    },
    {
        "id": "media", "color": "amber", "badge": "Mixed", "status": "Letterboxd bought for $330M",
        "tags": ["consumer"],
        "title": "Media: the Times buys habits while newsrooms shrink",
        "lead": "The New York Times is assembling products that make a subscription hard to cancel.",
        "bullets": [
            "Letterboxd bought for **$330M**; it has 35 million monthly users, and Calacanis guesses only about 10% are logged-in members.",
            "The sequence: Wirecutter, the Athletic, Wordle, now Letterboxd, on the way to a goal of 15 million paid subscribers.",
            "Lon Harris recalls Business Insider and TechCrunch laying off about a third of staff last week, and blames falling appetite for reading.",
            "AI voices replaced voice actors on read-aloud articles: day-one availability against 3-4 days and $10,000 for a long piece.",
            "Calacanis's model for old media brands: one newsletter, one person, one voice, a thousand connected readers.",
        ],
        "quote": {"text": "they are starting to figure something out that's sustainable", "cite": "— Jason Calacanis"},
        "watch": None,
        "names": [n("New York Times (NYT)", "Bought Letterboxd; bundle seen as a reasonable deal", "POSITIVE VIEW", "Medium")],
    },
    {
        "id": "anthropic-open-source", "color": "red", "badge": "Contested", "status": "Open dispute",
        "tags": ["ai-infra", "policy", "semis"],
        "title": "Anthropic's pause talk, and the open-source fight around Jensen Huang",
        "lead": "Calacanis says fix risks quietly; he also thinks open source's opponents may have worked against Huang.",
        "bullets": [
            "Charlie Bullock (Institute for Law and AI) said Anthropic's lobbying points to racing with as little oversight as possible; Dario Amodei answered that only a global, verifiable pause including China would work, and that its chances are very low.",
            "Calacanis: safety testing before release is normal; the public alarm around it has cost Anthropic and OpenAI credibility.",
            "Harris: few staff are quitting in protest, which he takes as evidence against the doom stories.",
            "Eric S. Raymond claims Huang's ouster from Nvidia was about his open-source support, not spies or chip exports. Calacanis sees something to it, as parallel efforts rather than one plot.",
            "His mechanism: holders of Anthropic or OpenAI stakes leaking or lobbying, e.g. pointing Congress and journalists at **MegaSpeed**.",
            "Open source is the main headwind for both labs, he argues; a guest on the show that day had moved 90% of token usage to open-source models.",
        ],
        "quote": {"text": "I think we're getting to the boy who cried wolf moment for these folks, which is they've lost credibility.", "cite": "— Jason Calacanis"},
        "watch": "The Huang theory is speculation; neither speaker claims to know who did what or why.",
        "names": [
            n("Anthropic (ANT)", "Criticised for performative safety messaging", "NEGATIVE VIEW", "Medium"),
            n("OpenAI", "Same criticism", "NEGATIVE VIEW", "Medium"),
            n("Nvidia (NVDA)", "Huang described as the leading open-source proponent"),
        ],
    },
]

TAKEAWAYS = [
    {"title": "Watch the SpaceX share price as the merger signal; Calacanis's level is about $200.", "tag": "Markets"},
    {"title": "Price entry valuations against the profit needed for a 10x, not the launch spike.", "tag": "Investing"},
    {"title": "Move before December 11 if you build on Anything.", "tag": "Software"},
    {"title": "Do not treat an AI detector's score on mixed text as proof.", "tag": "AI"},
    {"title": "Compare model prices per million tokens before heavy builds.", "tag": "AI costs"},
]

CLAIMS = [
    {"who": "Jason Calacanis", "claim": "The Tesla–SpaceX merger will probably happen in the second quarter of 2027.", "metric": "Tesla-SpaceX merger", "target": "happens", "by": "2027-06", "condition": None, "entity": "Tesla (TSLA)"},
    {"who": "Jason Calacanis", "claim": "With SpaceX at $200 a share the merger gets done.", "metric": "SpaceX share price", "target": "$200", "by": None, "condition": "SpaceX trades at $200", "entity": "SpaceX (SPCX)"},
    {"who": "Lon Harris", "claim": "Anything's editor goes dark.", "metric": "editor shutdown", "target": "offline", "by": "2026-12-11", "condition": None, "entity": "Anything"},
    {"who": "Lon Harris", "claim": "Anything's hosted apps and Skydive go offline.", "metric": "hosted apps shutdown", "target": "offline", "by": "2027-01-04", "condition": None, "entity": "Anything"},
]

RELATIONS = [
    {"from": "New York Times (NYT)", "rel": "acquires", "to": "Letterboxd", "note": "$330M"},
    {"from": "Andreessen Horowitz", "rel": "invests_in", "to": "Pangram", "note": "led $50M Series A"},
]

HOT_TAKES = [
    {"take": "shareholders should have gotten this done.", "cite": "— Jason Calacanis", "why": "Takes a side as a holder of both."},
    {"take": "So the valuations in this era are disconnected from reality once again.", "cite": "— Jason Calacanis", "why": "Broad valuation call."},
    {"take": "if you're asking me if I would have invested in this company I wouldn't have", "cite": "— Jason Calacanis", "why": "Passes on a hot round."},
    {"take": "can you guys just stop talking?", "cite": "— Jason Calacanis", "why": "On lab safety messaging."},
]

OTHER_NEWS = [
    {"icon": "💸", "title": "DHH says a $200/month Google Gemini Ultra plan gives about a million dollars of value; Calacanis says $40,000 a year of AI tools returns $1-2M for his team.", "tag": "AI"},
    {"icon": "🏷️", "title": "Google doubled its top model Carbon to $4 in / $20 out per million tokens on December 1, pushing builders to Neon at $3 / $15.", "tag": "AI costs"},
    {"icon": "🤖", "title": "Daily agent uses: a news digest that scans X for what is buzzing, and triage of email and Slack with multiple-choice replies. Calacanis wants to choose the model inside Grokbot.", "tag": "Workflows"},
    {"icon": "🏛️", "title": "Calacanis says Elizabeth Warren talked of breaking up Nvidia, which he considers unworkable for a chip-only business.", "tag": "Policy"},
]

GLOSSARY = [
    {"term": "Vibe coding", "def": "Describing an app in plain language and having AI build it."},
    {"term": "Special committee", "def": "Independent directors who negotiate a deal where an insider has a conflict."},
    {"term": "Recursive self-improvement (RSI)", "def": "AI systems improving their own successors."},
]
