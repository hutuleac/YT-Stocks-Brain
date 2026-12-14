META = {
    "title": "Extended Interview: Anthropic CEO Dario Amodei",
    "channel": "60 Minutes",
    "speakers": "Dario Amodei (CEO, Anthropic); 60 Minutes interviewer",
    "date": "2026-12-14",
    "video_url": "https://www.youtube.com/watch?v=drOg1MMECHI",
    "thread_line": "6 threads · origin story, AI for medicine, broken cryptography, China, an RSI speed limit, extinction risk and human agency",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "Dario Amodei wants a **speed limit on recursive self-improvement**, so AI advances at a pace humans can follow.",
    "AI research speed-up from AI itself went from about 5% two years ago to 10% a year ago and 20-30% six months ago.",
    "AI has exposed holes in cryptography math: Anthropic found them around September, told the US government, and pushed for public disclosure.",
    "He expects Chinese models, often released openly, to find the same flaws **6 to 12 months** later.",
    "Anthropic had planned more capable next-generation models and decided it was not ready to build them without more care.",
    "On medicine: models are now good enough for real biology, including new candidate mechanisms for gene editing and repair.",
    "He puts the chance AI kills all humans this decade **much lower** than the over-10% figure one of his own researchers gave, but rejects probability talk.",
]

THEMES = [
    {
        "id": "origin",
        "tags": ["ai-infra", "career"],
        "color": "gray",
        "badge": "Origin story",
        "status": "PHYSICS TO BIOLOGY TO AI, THEN ANTHROPIC IN 2020",
        "title": "A father's death pulled him into biology; scaling laws pulled him into AI",
        "lead": "He left OpenAI in 2020 because he thought powerful AI was close to inevitable, but the character of it was up for grabs.",
        "bullets": [
            "Physics major at Stanford after time at Caltech, then theoretical physics at Princeton; his father died in 2007, when hepatitis C treatments cured about 50% and were too toxic for him. Later drugs cured **95-98%**.",
            "He switched to biophysics and neuroscience, then cancer biomarkers at Stanford medical school; he did not work in AI until 2014, then went to Baidu under Andrew Ng, Google for a year, and OpenAI.",
            "**Scaling laws**: more compute, data and trial and error make models smarter across tasks. Like a chemical recipe with 10,000 gallons of common ingredients: hard to gather, but someone will mix it.",
            "Anthropic set up as a **public benefit corporation**; all seven co-founders pledged 80% of their equity to charity and have started honoring it, and the company set aside 5% of its stock to give away.",
            "Co-founders were long-time contacts: Chris Olah (met at 19, inventor of mechanistic interpretability) and Jared Kaplan (fellow physics grad student and Hertz fellow).",
            "Anthropic was the first to fund an interpretability team, at a few dozen people: training is more like **growing a plant** than designing a bridge.",
        ],
        "quote": {"text": "the care with which we make it, how it interacts with society, what we decide to do with it, how we as humans use it. that felt to me like it was fundamentally unknown", "cite": "— Dario Amodei"},
        "watch": None,
        "names": [
            {"name": "Anthropic", "blurb": "Amodei's company; a public benefit corporation whose co-founders pledged 80% of their equity to charity.", "stance": "OWNS", "conviction": "High", "horizon": None},
            {"name": "OpenAI", "blurb": "Where he worked before leaving to found Anthropic on a different technical and societal vision.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Baidu (BIDU)", "blurb": "His first AI job, in a group started by Andrew Ng.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Google (GOOGL)", "blurb": "Where he spent a year before OpenAI.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "medicine",
        "tags": ["biotech", "health"],
        "color": "green",
        "badge": "High conviction",
        "status": "MODELS NOW CAPABLE ENOUGH FOR BIOLOGY",
        "title": "The first layer of the upside is curing disease, including the ones nobody funds",
        "lead": "Chatbots and work agents came first only because they arrived earlier on the exponential; biology is now within reach.",
        "bullets": [
            "Answering Eliezer Yudkowsky's charge that no one can state a positive AI vision: start at the bottom of a Maslow-style hierarchy with disease and material abundance.",
            "A team of 50-100 has models reading human and ancestral genomes; in bacteria they found new **vault protein** findings and potential new mechanisms for gene editing and repair, with more to be published.",
            "Rare diseases: a mutation shared by a few hundred people rarely repays drug development across a genome of several billion base pairs, so Anthropic is testing whether **Claude** can supply the expertise cheaply and fast.",
            "No AI-created treatment named yet; closest is Claude cutting **clinical study reports** from months to a few days, which has sped drug approvals.",
            "**Drug repurposing** with partners: GLP-1 drugs like Ozempic help with diabetes and possibly some Alzheimer's risk, uses often found by accident that Claude can search the literature and patient experience for.",
            "The bigger prize is daily life: depression, schizophrenia, bipolar disorder and postpartum depression, so that people's 40s are simply better.",
        ],
        "quote": {"text": "the pace of medical progress like it really matters", "cite": "— Dario Amodei"},
        "watch": None,
        "names": None,
    },
    {
        "id": "cryptography",
        "tags": ["software", "geopolitics", "policy"],
        "color": "red",
        "badge": "Confirmed event",
        "status": "DISCOVERIES AROUND SEPTEMBER 2026",
        "title": "AI found holes in the math that protects the internet and banking",
        "lead": "The codes were never as secure as believed, and any frontier lab's finding will soon be everyone's.",
        "bullets": [
            "Other frontier labs found the same things about two months later; he expects Chinese labs in **6-12 months**, often releasing models openly.",
            "His two fear cases: everything becomes insecure at once, or the Chinese government keeps it, possibly sharing with Russia for its war on Ukraine.",
            "Anthropic went to the **NSA** and the US government and began collaborating with other AI companies that made the same discovery.",
            "It also pushed the government toward public disclosure that the weaknesses exist, without details: tell major companies and the public to switch codes quickly.",
            "His strong suspicion: making codes beats breaking them in the end, so a later model may write a code no AI can break, and software may become secure by design.",
        ],
        "quote": {"text": "our cryptography, our codes were never as secure as we thought they were. And AI models have discovered that fact.", "cite": "— Dario Amodei"},
        "watch": "He declines to give details of what was broken, and says no one knows for sure whether a stable, unbreakable point exists.",
        "names": None,
    },
    {
        "id": "china",
        "tags": ["geopolitics", "semis", "policy"],
        "color": "amber",
        "badge": "Contested",
        "status": "STAY AHEAD, THEN NEGOTIATE",
        "title": "Chip controls are meant to buy a position of strength to deal with China from",
        "lead": "Dictatorships should not lead in AI, and that is compatible with negotiating rules with China.",
        "bullets": [
            "Abuses he names: hacking into everything, domestic mass surveillance on a 1984 scale, and millions of drones used to subjugate the world.",
            "Cold War logic: the US did not trust the Soviet Union, yet did not disarm; it kept strength and then negotiated. **Export controls** serve the same purpose.",
            "China differs from the Soviet Union: a less revolutionary power, with stability-minded parts of its government that likely share some AI anxieties.",
            "Anthropic is starting to study **verification**: the AI equivalent of weapons inspectors, like UN weapons inspectors around the Iraq war, such as confirming from orbit that no data center above a set size is being built, or that AI is not making bioweapons.",
        ],
        "quote": {"text": "I don't think we should allow dictatorships to lead in the development of this technology.", "cite": "— Dario Amodei"},
        "watch": "Verification work is at an early stage, and the interviewer presses that the race has no stated end point.",
        "names": [
            {"name": "Nvidia (NVDA)", "blurb": "Raised by the interviewer in the Washington debate over selling chips to China; Amodei backs export controls.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "speed-limit",
        "tags": ["ai-infra", "policy"],
        "color": "amber",
        "badge": "High conviction",
        "status": "ESSAY PUBLISHED; TWO CALIFORNIA BILLS FOLLOWED",
        "title": "Put a speed limit on AI that builds AI",
        "lead": "Recursive self-improvement needs a circuit breaker that holds it to human speed, applied across the industry and not by one lab.",
        "bullets": [
            "AI sped Anthropic's own model work by about **5%** two years ago, 10% a year ago and 20-30% six months ago; unchecked, that could mean 10 generations of systems nobody understands.",
            "Banning it outright would ban coding with AI, as if going back to punch cards. A government body should set and adjust the speed; if slower progress still looks unsafe, stop altogether.",
            "He wrote the essay last week and limited Anthropic's own process; yesterday two California bills carried many of its elements, and he backs the idea while provisions are still to be worked out.",
            "AI is far less regulated than drugs, aircraft or cars. Anthropic funded efforts against super PACs trying to block all guardrails, after JD Vance's 2025 Paris speech set an anti-risk mood.",
            "At a White House dinner he argued AI is unlike chips or apps, where you find the bug and fix it (the Jensen Huang / Mark Zuckerberg view); it is closer to **drug design**, embedded across the economy and military.",
            "Trump remarked that super intelligence might be a little too super; Amodei reads that as grasping the core idea and hopes he would sign a safety bill, though some advisers disagree.",
        ],
        "quote": {"text": "We need a speed limit on it so that humans can see what's happening.", "cite": "— Dario Amodei"},
        "watch": "The interviewer says people report that Anthropic's lobbyists sometimes send Congress a different message from its public essays; Amodei answers with the California bills as a case where they align. He leads a frontier lab that the rules would cover.",
        "names": [
            {"name": "Meta (META)", "blurb": "Interviewer names Meta and Nvidia as those who may treat AI as more of a normal technology.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "risk-agency",
        "tags": ["policy", "mindset"],
        "color": "amber",
        "badge": "Contested",
        "status": "EXTINCTION RISK AND THE HANDOVER OF DECISIONS",
        "title": "Judge each step before building it, and keep the big decisions human",
        "lead": "He will not build a next generation he cannot keep under control or one that takes away human free will.",
        "bullets": [
            "A researcher named Jacob resigned in September saying no one should build strong AI; Anthropic's Evan Hubinger agreed publicly and put the odds AI kills all humans within a decade above **10%**.",
            "Amodei puts it much lower but rejects odds as a method: not cosmic dice, but each step held close to zero chance of catastrophe, tested in sandboxes, then more widely, with training data and interpretability checks.",
            "No existing model is too dangerous to release, he says; the cake isn't baked until misuse for bioweapons, cryptography, hacking and loss of control is ruled out. Gates cover building, internal use and public release.",
            "99% understanding is acceptable today; a higher bar could force a stop for 6 months, a year, 10 years or forever. Stopping everyone needs a plan that covers rogue states and dictatorships, and elected officials share that call.",
            "**Super persuasion** may be possible, much as someone could make Frankenstein, and should be trained out, not offered. A super intelligent firm would still not beat every industry: materials, experience, relationships and law matter too.",
            "Handover of agency is fine for files or drug design, not for democracy, whose point is people deciding together; OpenAI's Dean Ball wrote that many in AI see wider handover as probably inevitable.",
            "He asks Claude for pros and cons on company decisions but says it should not take away agency; an AI more moral than humans strikes him as a category error.",
        ],
        "quote": {"text": "our job is to make sure at each step that we take, we believe that step has very close to a 0% chance of causing any catastrophe like that.", "cite": "— Dario Amodei"},
        "watch": "The interviewer doubts that efficiency gains such as 10% versus 4% growth, or cures for cancer, will leave democracies willing to keep decisions for themselves; Amodei says he does not yet know where the stopping point is.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F510", "tag": "Security", "title": "Plan a move off current cryptography as public disclosures and replacement codes arrive."},
    {"icon": "\U0001F3DB", "tag": "Policy", "title": "Follow the two California bills and any federal speed limit on AI self-improvement."},
    {"icon": "\U0001F9EC", "tag": "Health", "title": "Watch Anthropic's genome findings and rare-disease work for the first real therapy candidates."},
    {"icon": "\U0001F30F", "tag": "Geopolitics", "title": "Treat chip export controls and verification talks as one linked China story."},
    {"icon": "\U0001F9ED", "tag": "Leadership", "title": "Use AI to surface your blind spots, and keep the decision yourself."},
]

HOT_TAKES = [
    {"take": "our cryptography, our codes were never as secure as we thought they were.", "cite": "— Dario Amodei", "why": "large claim about current security"},
    {"take": "AI is so much less regulated than pharmaceuticals, aircraft, uh automobiles.", "cite": "— Dario Amodei", "why": "lab CEO asking for more regulation"},
    {"take": "I I don't think they understand the nature of these systems that there's there's no one specific bug.", "cite": "— Dario Amodei", "why": "direct shot at chip and app industry leaders"},
    {"take": "I don't think probabilities are the right way to think about this.", "cite": "— Dario Amodei", "why": "rejects p(doom) framing"},
    {"take": "it doesn't quite sit right with me to say an AI is more moral.", "cite": "— Dario Amodei", "why": "contrasts with a line in Claude's constitution"},
    {"take": "We shouldn't make AIs that do that.", "cite": "— Dario Amodei, on super persuasion", "why": "names a capability no company or government should offer"},
]

CLAIMS = [
    {"who": "Dario Amodei", "claim": "Chinese models will find the same cryptography flaws", "metric": "rediscovery of the flaws by Chinese labs", "target": "found", "by": "6-12 months", "condition": None, "entity": "China"},
    {"who": "Dario Amodei", "claim": "A future AI model will write a code no present or future AI can break", "metric": "code strength", "target": "unbreakable by AI", "by": None, "condition": "he calls it a strong suspicion", "entity": None},
    {"who": "Dario Amodei", "claim": "Pharmaceutical companies will keep a much better grasp of FDA compliance than Anthropic", "metric": "regulatory expertise", "target": "pharma stays ahead", "by": "next few years", "condition": None, "entity": "Anthropic"},
    {"who": "Evan Hubinger (cited by the interviewer)", "claim": "AI could kill all humans within a decade", "metric": "probability of human extinction from AI", "target": "more than 10%", "by": "within the next decade", "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "Anthropic", "rel": "partners_with", "to": "NSA", "note": "collaboration on the cryptography findings and US defense work"},
]

OTHER_NEWS = [
    {"icon": "\U0001F4D6", "title": "Personal background: born and raised in San Francisco; mother managed library projects (San Francisco and Berkeley public libraries), father was a leather craftsman who made Italian bracelets; dot-com mania did not interest him.", "tag": "Biography"},
    {"icon": "⚔️", "title": "The interviewer raises an Anthropic-Pentagon fight over model use, including employee concern about a Venezuela military operation; Amodei says AI judging its makers should not be framed religiously, though Claude copies may assess companies from what is online.", "tag": "AI ethics"},
    {"icon": "\U0001F3AD", "title": "Asked about being a tragic hero, he calls AI choices a bramble of strategy (release, NSA lockup or no research), says it is not one person's story, and hopes to be seen as having tried, with good decisions outweighing errors.", "tag": "Leadership"},
    {"icon": "\U0001F4DA", "title": "Sources and works referenced: Asimov's Foundation and robot books, Ray Kurzweil on hardware progress, Vonnegut's Player Piano, Eliezer Yudkowsky, Dean Ball's essay on the silent consensus, and Claude's constitution.", "tag": "Sources"},
    {"icon": "⚖️", "title": "He says he has always held a balanced view of AI, but media amplifies the negative half; the outcome depends on choices.", "tag": "AI"},
]

GLOSSARY = [
    {"term": "Recursive self-improvement (RSI)", "def": "AI writing the code that makes the next AI, each round faster than the last."},
    {"term": "Scaling laws", "def": "More compute, data and training reliably make models better across many tasks."},
    {"term": "Mechanistic interpretability", "def": "Studying a model's internal connections to understand how and why it does what it does."},
    {"term": "Public benefit corporation", "def": "A company legally required to balance public good against financial interest."},
    {"term": "Vault protein", "def": "Proteins that assemble into a capsule able to carry things, of possible therapeutic use."},
    {"term": "Drug repurposing", "def": "Finding a new use for an already approved drug."},
]
