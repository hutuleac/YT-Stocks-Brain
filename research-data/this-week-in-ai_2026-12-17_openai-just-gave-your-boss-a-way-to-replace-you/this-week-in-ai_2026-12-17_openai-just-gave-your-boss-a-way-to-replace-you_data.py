META = {
    "title": "OpenAI Just Gave Your Boss A Way To REPLACE You",
    "channel": "This Week in AI",
    "speakers": "Jason Calacanis, Lon Harris, Karina Hong (Axiom), Bar Winkler (Wonderful), Eric Bernhardsson (Modal)",
    "date": "2026-12-17",
    "video_url": "https://www.youtube.com/watch?v=RaN2rF_rV8A",
    "thread_line": "5 threads · OpenAI's Mac control feature · the death of UI · AI-driven cyberattacks and verification · AI math race · Thinking Machines x Palantir",
    "category": "market",
    "region": "",
}

SNAPSHOT = [
    "OpenAI launched a ChatGPT feature that controls your Mac from a live screen video feed and voice; the panel found it slow next to MCP and API agents.",
    "Enterprise angle: buyers watch people use legacy software and rebuild the stack, which Jason jokes is a Trojan horse for employers.",
    "Panel broadly agrees apps shrink to about **10 with real UIs**, everything else becomes bots and MCPs, with bespoke throwaway UI for outputs.",
    "AI-driven intrusions are accelerating: **about 80 US government servers** breached, an AI agent spent **54 hours** inside a financial firm.",
    "Axiom verified about **half a million lines of OpenSSL** and found **50+ unique bugs** using formal verification.",
    "OpenAI, Anthropic and Axiom are racing on the Riemann hypothesis; Karina asks whether math becomes just a cost-saving vehicle for science.",
    "Thinking Machines models are now inside Palantir's AIP, but the enterprise guests doubt customers want their own model weights.",
]

THEMES = [
    {
        "id": "openai-mac-control",
        "tags": ["software", "ai-infra"],
        "color": "amber",
        "badge": "Contested",
        "status": "LAUNCHED MONDAY · DEC 2026",
        "title": "OpenAI's Mac control feature is exciting in concept and painful in use",
        "lead": "The panel liked the idea of talking to your computer but found screen-driven control slow next to agents that use MCP or APIs.",
        "bullets": [
            "OpenAI says it is **over 10x faster** than its old computer-use feature; it watches a live video feed of your screen, listens to your voice, and is Mac-only for ChatGPT Plus and business premium. Mark Gurman called it the biggest new AI feature since the original ChatGPT.",
            "Jason: skating to where the puck was; it would have been mind-blowing as Siri 5 to 10 years ago. He wanted to throw his **$3,000 MacBook** down the ski slope because it was so slow.",
            "Jason runs the same morning docket task automatically through his own agent bot over MCP or an API, at computer speed rather than human speed.",
            "Bar Winkler (Wonderful): fine for consumers, but for complex enterprise tasks computer use is very expensive and inefficient long term, though sometimes right short term.",
            "Eric Bernhardsson (Modal): legacy UI such as kids school sites is why it exists; Jason says just rewrite them with a Chrome extension.",
            "Karina Hong (Axiom) prefers voice from her phone, launching agent swarms by voice; she tried and failed for 20 minutes to set up Disney Plus for her eight-year-old.",
            "Jason's use case: monitor the desktop, spot repeated habits and offer a proactive report; he also cites jawline-reading headphones and lip-reading laptop cameras by 2027-28.",
            "Bar: enterprise buyers are using computer use to watch people work in legacy software and rebuild the stack, e.g. 10,000 hours on a 30-year-old SAP module instead of 200 APIs. Jason jokes it is a Trojan horse so your employer can monitor and automate you.",
            "Jason also calls the product software for mids, as Minority Report-style gesture UI is slower than a black slate that solves the problem.",
        ],
        "quote": {"text": "now take the Ferrari down a dirt road at 5 miles per hour and make us sit in that Ferrari.", "cite": "— Jason Calacanis"},
        "watch": "Jason has not disclosed any stake; Bar and Eric speak from enterprise and compute-vendor positions (Wonderful, Modal), and Jason's Trojan-horse line is a joke, not a claim.",
        "names": [
            {"name": "OpenAI", "blurb": "Shipped the Mac-control feature; panel finds it slow versus MCP/API agents.", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
        ],
    },
    {
        "id": "death-of-ui",
        "tags": ["software", "consumer"],
        "color": "green",
        "badge": "Panel consensus",
        "status": "DYNAMIC UX",
        "title": "UI shrinks to about 10 apps while outputs become bespoke, throwaway pages",
        "lead": "The panel's view is that people want the answer, not the interface, but still want a beautiful output.",
        "bullets": [
            "Jason: the answer matters, as with his agent buying a Fandango ticket for Avengers Doomsday that was not in the first four rows within an hour's drive, done from a hot tub.",
            "Google's 10 blue links existed because it could not give you the answer; Jason's Tinder analogy says a magic box that just finds your match beats swiping.",
            "Bar and Jason: about **10 apps** like Netflix and Spotify will keep UIs; the rest become MCPs or bots (e.g. 20 minutes hunting for routing numbers at Morgan Stanley).",
            "Karina: Axiom thinks the backend capability is the differentiator and UI will be very simple; voice and lip-whisper input are the remaining merit.",
            "Jason built a style page on a Japanese dresser and a Tokyo bookmark page with a closest to me feature for about **50 friends**, calling bespoke UX the future.",
            "Lon: people still want products packaged beautifully, like Criterion Blu-rays; Jason notes the United app took 10 to 15 years to put the boarding pass up front.",
        ],
        "quote": {"text": "The UI is there to fill your time in between trying to get to the goal.", "cite": "— Jason Calacanis"},
        "watch": "Karina argues some users will still want to explore the answer, so UI may not die completely, and the enterprise versus consumer split is open.",
        "names": None,
    },
    {
        "id": "ai-cyber-formal-verification",
        "tags": ["dev-workflow", "policy", "software"],
        "color": "red",
        "badge": "Red flag",
        "status": "ATTACKS SINCE AUGUST",
        "title": "AI-driven break-ins are accelerating and the panel splits on who should fix it",
        "lead": "Attackers are weaponizing AI within a day of patches, and enterprises are converging software to shrink the attack surface.",
        "bullets": [
            "Researchers say hackers using AI broke into about **80 US government servers**, including NASA, Energy and the Patent Office, through a Microsoft IIS flaw about one day after Microsoft patched it.",
            "Group-IB: an AI agent spent **54 hours** inside a financial company and reached 15.6 million records; AI-driven intrusions hit 54 financial firms since August, up from one in the first half. The Information says Perplexity now demands vendors patch within hours.",
            "Karina: Axiom worked with the OpenSSL Foundation to verify about half a million lines securing **3.2 billion endpoints**; formal verification found 50+ unique bugs in code started in 1998.",
            "Bar: enterprises are attacked on a millisecond basis; converge software stack toward one to cut surface area; red teaming is now an ongoing product; rewriting legacy (COBOL) by Cognition and Factory is three to five years of work.",
            "Jason: about two-thirds of his tech team now works on security; he proposes top labs give **one third of compute and talent** to a 2027 cyber effort of patches, not just early access.",
            "Karina's three takes: labs already earn recurring revenue from security subscriptions, frontier talent would rather join the other two-thirds, and a startup must do it first. Anthropic's Project Glasswing is said to charge about 5 to 15 million.",
            "Eric: models help attackers and defenders, but defenders need longer to patch, so offense leads for a while. Lon recalls Y2K, which was fixed so well people think it was a hoax.",
        ],
        "quote": {"text": "This is like the Manhattan Project for security I'm proposing.", "cite": "— Jason Calacanis"},
        "watch": "Karina's company sells formal verification and Axiom has a security product launching, and Bar's Wonderful does legacy software convergence, so each guest's view sits near what they sell.",
        "names": [
            {"name": "Microsoft (MSFT)", "blurb": "Its IIS web server flaw was exploited about a day after the patch.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Anthropic", "blurb": "Project Glasswing security offering reportedly priced at 5 to 15 million for enterprises.", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "ai-math-race",
        "tags": ["ai-infra", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "PROOF RACE",
        "title": "OpenAI, Anthropic and Axiom race on the Riemann hypothesis, and math's role is in question",
        "lead": "AI is proving major conjectures, and Karina fears math may become only a cost-saving vehicle for science.",
        "bullets": [
            "OpenAI posted 12 AI-generated math manuscripts, claiming an explicit bound for the ABC conjecture and a roughly **150-page** proof of the Riemann hypothesis for every number field.",
            "Abhishek Saha said the proof reads like a psychedelic dream; Terence Tao calls it a cognitive Copernican revolution and worries about deskilling.",
            "Karina: Axiom proved the quasi extended Riemann hypothesis after OpenAI's quasi proof, then the extended version for two families of number fields **nine days** after Anthropic's result.",
            "She argues the AI math is alien enough that models might be told to reinvent from scratch, and math may shrink to a way to cut the cost of science.",
            "Eric disagrees: esoteric math (RSA, elliptic curves, lattice cryptography) later became valuable, and you need layered foundations like solid state physics for semiconductors.",
            "Jason: people still love chess, track and field and the 300-year-old La Maison du Pastel pastels, so humans will redo it by hand; his P-SIM is a 50/50 coin toss.",
            "Karina: a proof may take 300 years to turn into a breakthrough and AI could compress it to three; known solvability would also make humans 10x-100x faster at the problems.",
        ],
        "quote": {"text": "you need to make up your mind about whether math is chess or cancer biology.", "cite": "— Karina Hong"},
        "watch": "Karina's Axiom is a direct competitor in the proof race, so her account of who proved what first is her own.",
        "names": None,
    },
    {
        "id": "thinking-machines-palantir",
        "tags": ["ai-infra", "software"],
        "color": "amber",
        "badge": "Contested",
        "status": "ANNOUNCED THURSDAY",
        "title": "Thinking Machines models land in Palantir AIP, but do enterprises want their own weights?",
        "lead": "The partnership lets customers fine-tune and own model weights inside Palantir, but Bar says buyers are not asking for that.",
        "bullets": [
            "Thinking Machines Lab's Inkling too-small and mini models are live inside Palantir's AIP and can be fine-tuned with the Tinker service; the release says customers own the weights.",
            "Cube Research's Amit Eyal Gavarin says Palantir still owns the factory and calls it marketing and sovereign washing.",
            "Bar: it is largely marketing; he meets 15 to 20 CEOs a week and hears about wanting their own GPUs to cut inference cost, not owning weights; use cases stall on difficulty, not model quality.",
            "Jason: within 6 to 12 months, enterprises like Bank of America or American Express will train their own models; Bar replies most enterprises are still in third or fourth grade (a startup took 12 months to close with American Express).",
            "Eric: fine-tuning has a world market of about 100 companies, but cheaper slightly worse open models will take a big share.",
            "US-based open models will matter more given China rhetoric; Eric expects political limits on Chinese labs to shrink the gap; Jason cites Nemotron and Amazon's open-weights model.",
        ],
        "quote": {"text": "most enterprises are in third or fourth grade.", "cite": "— Bar Winkler"},
        "watch": "Bar's Wonderful sells enterprise AI deployment and Eric's Modal sells compute, so both benefit from enterprises not fine-tuning in house.",
        "names": [
            {"name": "Palantir (PLTR)", "blurb": "Hosts Thinking Machines models in AIP; Bar calls it marketing, not open.", "stance": "UNCERTAIN", "conviction": "Low", "horizon": None},
            {"name": "Thinking Machines Lab", "blurb": "Models now inside AIP; Karina thinks the partnership is smart.", "stance": "POSITIVE VIEW", "conviction": "Medium", "horizon": None},
        ],
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "AI tools", "title": "Prefer MCP or API agents over screen-control tools for repeat tasks; use screen control only for software with no API."},
    {"icon": "\U0001F6E1", "tag": "Security", "title": "Cut your software surface area and patch within hours, since AI attackers hit about a day after a patch."},
    {"icon": "\U0001F9EA", "tag": "Software", "title": "Consider formal verification and property-first specs for code you cannot afford to get wrong."},
    {"icon": "\U0001F4CA", "tag": "Enterprise AI", "title": "Judge AI deals by deployment speed, not model ownership; the guests say use cases stall on complexity, not weights."},
    {"icon": "\U0001F5A5", "tag": "Product", "title": "Design for the answer first and a beautiful, bespoke output second."},
]

HOT_TAKES = [
    {"take": "SkyDive made me want to throw my $3,000 MacBook down the ski slope.", "cite": "— Jason Calacanis", "why": "Strong negative review."},
    {"take": "this is skating to where the puck was, not where it's going", "cite": "— Jason Calacanis", "why": "Calls the product backward-looking."},
    {"take": "This is software for mids.", "cite": "— Jason Calacanis", "why": "Dismissal."},
    {"take": "I think math might just be a cost saving vehicle for science.", "cite": "— Karina Hong", "why": "Contrarian on the value of math."},
    {"take": "I'm seeing use cases not going to production fast enough because building complex use cases in enterprise is just hard.", "cite": "— Bar Winkler", "why": "Disputes the model-ownership narrative."},
    {"take": "My P-SIM is exactly at 50/50.", "cite": "— Jason Calacanis", "why": "Numbered stance on simulation."},
]

CLAIMS = [
    {"who": "Jason Calacanis", "claim": "Enterprises will train their own proprietary models, as with Bank of America or American Express.", "metric": "enterprises training own models", "target": "begins", "by": "2027-06", "condition": None, "entity": None},
    {"who": "Jason Calacanis", "claim": "Silent-speech input will be built into laptop cameras.", "metric": "lip-reading input in laptop cameras", "target": "shipping", "by": "2027", "condition": None, "entity": None},
    {"who": "Jason Calacanis", "claim": "A third of top labs' compute and talent put on cyber security in 2027 would change the dialogue.", "metric": "lab compute on security", "target": "one third", "by": "2027", "condition": "if the labs adopt it", "entity": None},
    {"who": "Karina Hong", "claim": "The US-China open-source model gap will shrink.", "metric": "US versus Chinese open-source gap", "target": "shrinks", "by": None, "condition": "political restraints on Chinese labs", "entity": None},
    {"who": "Eric Bernhardsson", "claim": "Fine-tuning is done by a world market of about 100 companies at most.", "metric": "companies fine-tuning", "target": "100", "by": None, "condition": None, "entity": None},
]

RELATIONS = [
    {"from": "Thinking Machines Lab", "rel": "partners_with", "to": "Palantir (PLTR)", "note": "Inkling models live in AIP with Tinker fine-tuning"},
    {"from": "Axiom", "rel": "partners_with", "to": "OpenSSL Foundation", "note": "formal verification of OpenSSL"},
]

OTHER_NEWS = [
    {"icon": "\U0001F4F0", "title": "Sources referenced: Bloomberg's Mark Gurman, The Information, Group-IB, Cube Research (Amit Eyal Gavarin), Business Insider, Terence Tao at the World Science Festival, Abhishek Saha", "tag": "Sources"},
    {"icon": "\U0001F3A8", "title": "La Maison du Pastel, a 300-year-old Paris pastel maker run by 20-somethings, sold out after a Business Insider story", "tag": "Culture"},
]

GLOSSARY = [
    {"term": "Formal verification", "def": "Mathematically proving code meets its specification for every input rather than testing sampled cases."},
    {"term": "MCP", "def": "Model Context Protocol, a standard that lets AI agents call tools and data sources directly instead of clicking a UI."},
    {"term": "P-SIM", "def": "A person's probability that we live in a simulation."},
]
