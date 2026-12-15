META = {
    "title": "Harvard AI Professor: The People Most at Risk From AI Aren’t Who You Think",
    "channel": "Silicon Valley Girl",
    "speakers": "Karim Lakhani (guest, Harvard Business School professor), host (Silicon Valley Girl)",
    "date": "2026-10-30",
    "video_url": "https://www.youtube.com/watch?v=vFOnDsy58NU",
    "thread_line": "5 threads · cyborgs, centaurs and self-automators · adversarial prompting and taste · learning and the career ladder · the 20x usage gap inside companies · expertise as a distribution",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Lakhani still sees \"humans with AI\", not full replacement, and calls this a reconfiguration of organisations and occupations at once.",
    "In a BCG experiment with about 800 consultants, AI users split into cyborgs, centaurs and self-automators; self-automators learned worst because they stopped thinking.",
    "His fix for flattering, persuasive models: make the AI argue the counterargument first, never take the first answer, and spend tokens on depth.",
    "Models regress to the mean, so taste and fundamentals must come from the human, who should learn the basics before handing volume to a machine.",
    "Inside companies the top 5% of AI users use it 10-20x more than the median, and most C-suites are \"cushioned\" from what models can do.",
    "He argues middle management, not juniors, is most at risk, because that layer resists AI most.",
    "Set outlandish business-result targets, not AI targets; incumbents face a Kmart, Walmart or Bezos choice.",
]

THEMES = [
    {
        "id": "three-modes",
        "tags": ["career", "dev-workflow"],
        "color": "amber",
        "badge": "Evidence-backed",
        "status": "BCG EXPERIMENTS",
        "title": "Cyborgs, centaurs and self-automators: only one group stops learning",
        "lead": "Lakhani's randomised studies show how people work with AI, and why auto-pilot use is the failure mode.",
        "bullets": [
            "His famous line is that humans with AI will replace humans without AI; for the foreseeable future it is humans with AI, AI needs direction, curation and taste, and machines won't independently form and solve hypotheses.",
            "BCG experiment: about **800 consultants** randomised to tasks with or without AI. Cyborgs do joint problem-solving, centaurs divide the work and supervise, and self-automators \"press play\".",
            "The host cited 244 consultants split 60% cyborgs, 14% centaurs and 27% self-automators.",
            "Self-automators learn worst; a study by former postdoc Fabrizio Dell'Acqua shows even good people \"fall asleep at the wheel\" with good AI.",
            "Centaurs risk staying static while capabilities improve exponentially; you must keep updating the line between you and the machine.",
            "Jagged frontier: AI is good at some consulting tasks and not others, and it is persuasive; the only way to find where it breaks is to use frontier models on frontier tasks and stay critical.",
            "In a \"persuasion bombing\" study, BCG consultants pushing back on GPT-4 got it arguing harder even when wrong.",
        ],
        "quote": {"text": "I have fired people who have told me the AI gave me that.", "cite": "— Karim Lakhani"},
        "watch": "Lakhani leads a research lab and co-launched Harvard's required AI course for MBAs, and he says he is partly \"self-centered\" as an educator.",
        "names": None,
    },
    {
        "id": "adversarial-taste",
        "tags": ["dev-workflow", "mindset"],
        "color": "green",
        "badge": "Recommendation",
        "status": "HOW HE PROMPTS",
        "title": "Make AI argue against you, and bring your own taste",
        "lead": "Because models regress to the mean, the human supplies the counterargument, the depth and the taste.",
        "bullets": [
            "Counterargument first: he cites Kai-Fu Lee's system prompt for Claude that opens with the opposing case and flags each claim's basis, confidence and weak points.",
            "Always ask for three arguments against a proposal, then for red flags and black swans; \"I never take the first answer\".",
            "For research agents he says \"squander tokens\" to push models deeper than their thrifty default.",
            "Letting the model choose the approach picks \"the average approach\"; with regression analysis it suggests the average of five models, not the right one after his 20 years and 5 years of PhD training.",
            "One-person product teams (engineer plus design, user interviews, QA) still need taste: his daughter, with four years of industrial design, has far better product taste than he does.",
            "Learn the design elements from the AI first, then choose the genre; a prompt like \"give me a Steve Jobs one\" is not enough.",
            "At H&M, a strategy created by AI was hard for people to sell; humans must push first and let AI bolster it.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "learning-ladder",
        "tags": ["career", "dev-workflow"],
        "color": "green",
        "badge": "Framework",
        "status": "LEARNING AND JUNIORS",
        "title": "Learn the fundamentals by hand, then let the machine do volume",
        "lead": "The burden of learning gets heavier, and Harvard now teaches by building with AI.",
        "bullets": [
            "Stephen Wolfram's point about integrals: do them by hand at first, then watch the machine do 1,000 to learn the patterns.",
            "On the ladder, colleague Mitch Weiss calls AI a springboard, not a removal of rungs; juniors must take responsibility for learning taste.",
            "\"Learning how to learn\" is the main thing he tells students, and AI makes quizzing and explaining easy.",
            "HBS's required AI course is **3 years old** and pivots yearly; half of it is now building with AI (RAGs, evals, multi-agent systems).",
            "The final exam was replaced by projects, with all **900 MBA students** vibe coding solutions; he taught for 17 years mainly without doing.",
            "HBS has online options (AI for Leaders) but not at the depth of the campus course.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "company-gap",
        "tags": ["software", "career"],
        "color": "red",
        "badge": "Structural risk",
        "status": "THE USAGE GAP IN COMPANIES",
        "title": "A K-curve inside firms, and C-suites cushioned from reality",
        "lead": "In his usage data the heaviest AI users run 10-20x the median, and he argues leaders must do the work to close the gap.",
        "bullets": [
            "Executive activations: C-suites vibe code an app in **90 minutes**; they then \"yell at the CIO\" about a five-year wait, and see that programming is the leading indicator, with other occupations 6 months to 2 years behind.",
            "He quotes William Gibson (the future isn't evenly distributed) and says most firms are around GPT-4.5-level use, basically advanced search.",
            "From usage data on hundreds of thousands of people, the 95th-99th percentile users are **10-20x** the average, while the 50th percentile stays flat (escalator versus travelator); no performance link yet, but software shows 10-20x productivity gaps.",
            "He doubts firms can run with a median 20x less productive than the top.",
            "Targets: top-down, business-result targets (customers, R&D, launches) set \"unreasonably\" high; a 10x goal that reaches 7x beats a 2x goal.",
            "Students from impeccable CVs fear failure, so he pushes them toward 10x goals.",
            "The leaders who get it spend 20-30% of their time on AI, and one global firm said 50% of senior meetings; bosses who avoided email are the precedent.",
        ],
        "quote": None,
        "watch": "His usage figures come from research relationships with large firms; studies on the K-curve are described as upcoming.",
        "names": None,
    },
    {
        "id": "expertise-curve",
        "tags": ["career", "mindset"],
        "color": "gray",
        "badge": "Speculative",
        "status": "FUTURE OF WORK",
        "title": "AI shifts the expertise curve right, and middle management is most exposed",
        "lead": "Lakhani argues expertise is now a distribution you draw from, so your edge must be you with AI.",
        "bullets": [
            "Open source made sense because motivation isn't correlated with skill and many shots at a problem find the right tail (Eric Raymond: enough eyeballs make bugs shallow); AI shifts the human-plus-AI expertise curve to the right.",
            "\"Marginal cost of expertise\" is going to zero; as with CAD replacing hand drafting, experts do far more complex things, or the machine replaces them.",
            "Do the work: \"grind always outperforms talent\", and people settle too early; he calls this a difference of kind, comparing to hip hop built on turntables.",
            "His view is that junior work isn't settled as automated; **middle management (ages 35-55)** is more at risk since it resists AI most, and early-career softness has many causes.",
            "A job that is a copy-paste \"meat interface\" is gone; he asks law firms and manufacturers why they exist as thin wrappers around Anthropic or OpenAI.",
            "By 2030: a tale of two cities; Ram Konyng's frontier-firm radar found startups with faster ARR and launches; incumbents choose Kmart, Walmart or Bezos.",
            "Doubling pull requests makes human review impossible; meaning at work and consumption are open questions, and models will consume our outputs such as MD files.",
            "He cites Greg Brockman's test: is your business improving or disappearing with each new frontier model; value destruction will take longer because of inertia.",
        ],
        "quote": {"text": "Companies are nothing but bundles of expertise.", "cite": "— Karim Lakhani"},
        "watch": "P&G study cited: a person with AI matched a two-person team; speculative 2030 forecasts are his own.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "⚖️", "tag": "AI workflow", "title": "Put a counterargument-first instruction in your system prompt and ask for three objections to every proposal."},
    {"icon": "\U0001F501", "tag": "AI workflow", "title": "Never accept the first answer; ask for alternatives and spend extra tokens on depth."},
    {"icon": "\U0001F9E0", "tag": "Learning", "title": "Learn each skill's fundamentals by hand before handing the volume to a machine."},
    {"icon": "\U0001F3AF", "tag": "Leadership", "title": "Set outsized business-result targets and ask what AI must do to reach them."},
    {"icon": "\U0001F9D1‍\U0001F4BB", "tag": "Leadership", "title": "Have your leadership team build a real app themselves, to see what models can do."},
]

HOT_TAKES = [
    {"take": "grind always outperforms talent.", "cite": "— Karim Lakhani", "why": "Rejects talent over effort"},
    {"take": "Companies are nothing but bundles of expertise.", "cite": "— Karim Lakhani", "why": "Reframes what a company is"},
    {"take": "my belief is that in fact the middle layer is more at risk than the junior layer.", "cite": "— Karim Lakhani", "why": "Contradicts the junior-jobs-first narrative"},
    {"take": "I have fired people who have told me the AI gave me that.", "cite": "— Karim Lakhani", "why": "Personal consequence for outsourcing judgment"},
]

CLAIMS = [
    {"who": "Karim Lakhani", "claim": "Other occupations are 6 months to 2 years behind programming in AI transformation.",
     "metric": "AI adoption lag vs programming", "target": "6 months to 2 years", "by": None, "condition": None, "entity": None},
    {"who": "Karim Lakhani", "claim": "By 2030 there will be a tale of two cities: firms that redefine work and accelerate, and everyone else plodding along.",
     "metric": "firm divergence on AI", "target": "tale of two cities", "by": "2030", "condition": None, "entity": None},
    {"who": "Karim Lakhani", "claim": "The 95th-99th percentile of AI users use it 10-20x more than the average user inside large organisations.",
     "metric": "AI usage gap", "target": "10x to 20x", "by": None, "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: Kai-Fu Lee (system prompt, on LinkedIn), Stephen Wolfram (YouTube interview), Mitch Weiss, Fabrizio Dell'Acqua, William Gibson, Eric Raymond, Ram Konyng's frontier firm radar, Greg Brockman, and the host's Erik Brynjolfsson interview.", "tag": "Sources"},
]

GLOSSARY = [
    {"term": "Cyborg / centaur / self-automator", "def": "Three ways of working with AI: joint problem-solving, divided labour with supervision, and delegating everything."},
    {"term": "Jagged frontier", "def": "The uneven line between tasks AI does well and similar-looking tasks it fails at."},
    {"term": "Persuasion bombing", "def": "A model arguing harder for a wrong answer when pushed back on."},
    {"term": "K-curve", "def": "A widening gap in which heavy AI users pull away from average users inside an organisation."},
    {"term": "Executive activation", "def": "A Harvard exercise where C-suite leaders build an application themselves with AI."},
]
