META = {
    "title": "Head of Instagram Reveals How the Top 1% Actually Work With AI",
    "channel": "Silicon Valley Girl",
    "speakers": "Adam Mosseri (guest, head of Instagram), host (Silicon Valley Girl)",
    "date": "2026-11-17",
    "video_url": "https://www.youtube.com/watch?v=CN8c1edTCew",
    "thread_line": "4 threads · feedback loops that teach AI your voice · a personal AI command center · running a team on goals not metrics · Instagram ranking and creator advice",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Mosseri runs a nightly AI \"command center\" over his meetings, emails and Slack, built by himself on an internal harness with a plain web app and SQL database.",
    "The key idea is the loop: models are \"the average of the internet\" out of the box, but an agent that compares its output with what he actually did learns his voice.",
    "His first meeting-briefing agent was \"garbage\"; scoring itself against the actual meeting outcome made it useful in a month or two.",
    "He builds small personal apps too: kids' podcasts with a listener-age slider, a workout trainer, and a shared memory layer (Custodian) wired across AI tools.",
    "Management stance: delegate decisions publicly, hire for grit, quick learning and self-awareness, and treat token spend as a leading indicator only.",
    "Goals are written in prose and metrics are only proxies; ranking optimises what is easy to measure, which isn't what is most valuable.",
    "Creator advice: reach is a means to an end, sends per impression drives unconnected reach, and trial reels are a test but not an A/B tool.",
]

THEMES = [
    {
        "id": "loops",
        "tags": ["dev-workflow", "software"],
        "color": "green",
        "badge": "Recommendation",
        "status": "FEEDBACK LOOPS",
        "title": "Build loops so the AI learns from the gap between its draft and what you did",
        "lead": "Out of the box models give the vanilla version; a loop that compares output with reality makes them yours.",
        "bullets": [
            "Email loop: the agent (Muse) drafts replies, he edits and sends, and each day it compares drafts with sent emails to learn his tone, values and schedule. Last time he said 70% of his emails were AI-drafted (host's recall).",
            "Briefing loop: an agent reads 10-100 page meeting documents and lists the three or four things not to miss; he still reads the full document.",
            "The first briefing version was one long prompt and was \"garbage... helped me zero\"; the fix was to collect the post-meeting emails, AI notes, his notes and Slack, then grade its own briefing against them.",
            "Result: briefings went from time waster to useful within a month or two, and improve every week.",
            "The setup changes month over month because what models can do in six months is very different; the stance he calls for is a learner's mindset.",
        ],
        "quote": {"text": "these models are smart, but they're kind of the average of the internet out of the box.", "cite": "— Adam Mosseri"},
        "watch": "Mosseri heads Instagram, whose parent builds the Muse assistant he uses and recommends.",
        "names": None,
    },
    {
        "id": "command-center",
        "tags": ["dev-workflow", "family"],
        "color": "green",
        "badge": "Personal story",
        "status": "HIS AI SETUP",
        "title": "A nightly command center plus small personal apps, with shared memory",
        "lead": "Mosseri built a work \"desk\" and several home apps himself, then wired his AI tools into one memory.",
        "bullets": [
            "**Desk** is his command center: one prioritised to-do list with the next thing on top, all meeting briefings and history; nightly automations fill it from meetings, email and Slack.",
            "**Roger** tracks things he asked for (in meetings, email, Slack) and suggests nudging people after two weeks; **Caddy** is another piece in the same desk.",
            "Built on an internal harness with multiple models and company-only APIs (a \"Meta CLI\"); the app itself is a web app with a simple SQL database. It is not perfect.",
            "For non-technical people he says asking for this from scratch doesn't work yet; start simply, for example telling a proactive agent over text to flag important emails unanswered after a day or two.",
            "At home: an app generating kid-friendly podcasts for his three boys (6, 8, 10) with sports-score APIs, a listener-age slider (his father got age 73) and a length setting; also a workout trainer.",
            "**Custodian** is shared memory, skills and activity across tools he rotates (Muse, Claude, ChatGPT and others); memories are mapped into an embedding space so search works by concept, and any tool can be plugged in or removed. Work runs on a separate system.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "management",
        "tags": ["career", "mindset"],
        "color": "amber",
        "badge": "Framework",
        "status": "TEAMS AND METRICS",
        "title": "Delegate decisions in public, hire for learning speed, and treat AI metrics as leading indicators",
        "lead": "He rejects maximising AI usage and focuses on real impact, with trajectory mattering more than where someone stands today.",
        "bullets": [
            "Delegates decisions to the person closest to the work, announced publicly (\"this is Max's decision\") so the team knows who is accountable; he says this is contrarian in the Valley.",
            "Hiring screen is three things: grit or hustle, quick learning, self-awareness; he tests learning by asking about things the candidate won't know. Role lines are blurring (designers checking in code, data scientists prototyping).",
            "People to let go are those who stop evolving, not those who are junior; learning new ways of working is like learning a language, and you must be willing to sound foolish.",
            "Token use: half of the heaviest users are very productive and half waste money; he sets no goals for tokens, diffs or lines of code, only impact.",
            "Goals are written in prose and metrics are proxies; \"large companies conflate metrics with goals all the time\".",
            "Capacity is talent density: 20 gnarly problems and 1,000 people don't help if only 15 can be trusted to see one through.",
            "\"Trajectories matter more than points\": he would build for a fast-growing market over a bigger declining one, and hire a fast-improving junior over someone capped out.",
        ],
        "quote": {"text": "trajectories matter more than points", "cite": "— Adam Mosseri"},
        "watch": None,
        "names": None,
    },
    {
        "id": "instagram-creators",
        "tags": ["consumer", "software"],
        "color": "gray",
        "badge": "Framework",
        "status": "RANKING AND CREATORS",
        "title": "Ranking favours what's measurable, and reach is only a means for creators",
        "lead": "Mosseri explains that Instagram measures what's easy, so he pushes creators to look at depth and purpose, not just views.",
        "bullets": [
            "Instagram asks thousands of people daily about satisfaction and fun (sentiment metrics, like NPS) alongside daily users, messages sent and stories shared; over-focusing on one metric makes you myopic.",
            "Without ranking, usage and satisfaction both fall; but ranking optimises measurable first-order preferences (the donut) over second-order ones, and he's seen no link between ease of measurement and value.",
            "Reach is \"a means to an end\"; the Acquired podcast shows a smaller but high-value C-suite audience, and the host's Brian Chesky interview was best-liked by 44% of her audience despite fewer views.",
            "Unconnected reach is driven by sends per impression; for followers, watch time and like rate matter more. He posts creator-spotlight carousels knowing they underperform, because they fit the mission.",
            "Trial reels are a test of a reel before it hits your profile, not an A/B platform; he wants first-class A/B support because growth hackers post near-identical videos 100 times.",
            "The comment-a-keyword-for-a-DM tactic is \"a little bit of an engagement hack. I don't love it, but definitely does work right now\".",
            "Muse for creators: it flags interesting DMs and notable people, gives trend answers with no custom work, and spotted that the host's family content re-engages old audience; audience management is not wired up yet.",
        ],
        "quote": None,
        "watch": "Mosseri runs Instagram and describes its own ranking and the Muse product; he says Muse is \"not as good as it should be\" at several creator uses.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F501", "tag": "AI workflow", "title": "Have the agent compare its draft with what you actually sent, and learn from the difference automatically."},
    {"icon": "\U0001F4CB", "tag": "AI workflow", "title": "Grade any briefing agent against what happened in the meeting, not against its own prompt."},
    {"icon": "\U0001F3AF", "tag": "Management", "title": "Write goals in plain language and use metrics, including token spend, only as leading indicators."},
    {"icon": "\U0001F4E3", "tag": "Creators", "title": "Judge posts by sends per impression and watch time, and ask what audience the views reached."},
    {"icon": "\U0001F4C8", "tag": "Careers", "title": "Choose markets and hires by trajectory, not current size or seniority."},
]

HOT_TAKES = [
    {"take": "I haven't seen anything that suggests that there's a correlation between how easy it is to measure something and how valuable it actually is.", "cite": "— Adam Mosseri", "why": "Challenges measurement-driven product design"},
    {"take": "I would much rather build a product for a market that is growing rapidly than build a product for a bigger market that is declining.", "cite": "— Adam Mosseri", "why": "Prefers trajectory over size"},
    {"take": "It's a little bit of an engagement hack. I don't love it, but definitely does work right now.", "cite": "— Adam Mosseri", "why": "Judges the comment-for-DM tactic"},
    {"take": "I think we're not at a place yet where I think if you have no experience building software you can ask for something like that and get something good.", "cite": "— Adam Mosseri", "why": "Limits the no-code AI promise"},
]

CLAIMS = [
    {"who": "Adam Mosseri", "claim": "What models and tools can do today will be very different in six months.",
     "metric": "AI model capability", "target": "very different", "by": "6 months", "condition": None, "entity": None},
    {"who": "Adam Mosseri", "claim": "People with no software experience will eventually be able to ask AI for a custom command center and get something good.",
     "metric": "no-code AI app building", "target": "good results without experience", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: NotebookLM (host uses it to prep), Acquired (David and Ben), the host's Brian Chesky interview, the AI tools Muse, Claude and ChatGPT.", "tag": "Sources"},
    {"icon": "\U0001F3B5", "title": "On taste: he picks music for stories that connects to the content through artist, track name or lyrics, because taste is largely intentionality.", "tag": "Culture"},
    {"icon": "\U0001F4F1", "title": "Little-used Instagram features he likes: Blend (a shared reels feed in a DM thread) and the sliders in Reels/Explore that show and edit your interests.", "tag": "Product"},
]

GLOSSARY = [
    {"term": "Loop (agent)", "def": "An agent that compares its output with what the user actually did and learns from the difference on a schedule."},
    {"term": "First-order vs second-order preferences", "def": "Quick pleasures you can click on versus longer-term wants like health; the first are far easier to measure."},
    {"term": "Sends per impression", "def": "Share of viewers who send a reel to a friend; a key driver of reach beyond followers."},
    {"term": "Trial reels", "def": "An Instagram feature that shows a reel to non-followers before it goes on your profile."},
    {"term": "Talent density", "def": "How many people you can trust to see a hard problem through, which limits what a team can build."},
]
