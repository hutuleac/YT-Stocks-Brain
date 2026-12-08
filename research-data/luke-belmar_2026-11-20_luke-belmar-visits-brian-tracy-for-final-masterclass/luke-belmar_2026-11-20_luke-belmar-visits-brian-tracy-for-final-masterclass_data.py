META = {
    "title": "Luke Belmar Visits Brian Tracy For Final Masterclass",
    "channel": "Luke Belmar",
    "speakers": "Brian Tracy, Luke Belmar",
    "date": "2026-11-20",
    "video_url": "https://youtu.be/wRtc8L4szek",
    "thread_line": "Masterclass playbook · Create, Multiply, Preserve, Live · 15 chapters",
    "category": "life",
    "region": "",
}

SNAPSHOT = [
    "A 3-hour masterclass built to distil Brian Tracy's 50 years of business into **Create, Multiply, Preserve**; Luke Belmar's introduction calls it Tracy's final one and says rest in peace.",
    "**Create:** write 10 goals every morning from memory, decide to become a self-made millionaire, learn one key skill at a time and improve about 2% a month.",
    "**Multiply:** earnings are a product of how the business is designed; fix the model, cut what you would not start again, and keep sales first.",
    "**Productivity:** three tasks carry 90% of your value; list the night before and start on the most important one.",
    "**Preserve:** pay yourself first at 10%+, save 50% of every raise, avoid debt, never lose money, and put patient money with advisors who invest their own alongside yours.",
    "**Life:** a child spells love t-i-m-e; Tracy says he put his wife and children ahead of everything, and has no regrets.",
]

C1, C2, C3, C4 = "Part I · Create", "Part II · Multiply", "Part III · Preserve", "Part IV · Live"


def theme(id, part, tags, color, badge, status, title, lead, bullets, quote=None, watch=None):
    return {"id": id, "part": part, "tags": tags, "color": color, "badge": badge, "status": status,
            "title": title, "lead": lead, "bullets": bullets,
            "quote": {"text": quote[0], "cite": quote[1]} if quote else None,
            "watch": watch, "names": None}


THEMES = [
    theme("work", C1, ["career", "mindset"], "green", "Personal story", "FROM MOWING LAWNS TO 95 SALESPEOPLE",
        "Work first, then dig the foundation: knowledge and skill set the height",
        "The height you reach is set by the depth of your preparation, and unlike a building you can always go back and deepen it.",
        [
            "At **10** Tracy mowed lawns, charging $2.50 for work others charged $10 for; within a year he says he earned more than his father.",
            "Then dishes, pots and pans, car washing, janitorial floors, a sawmill, a factory line, digging wells: when he asked a new hotel for any job, the manager said nobody had said that before.",
            "**Skyscraper analogy:** you can tell a building's height by how deep the foundation is dug; yours is knowledge plus skill.",
            "Door-to-door on straight commission ($6 on a $20 item), he studied selling and within three years had 95 salespeople in six countries, earning 10x what he had imagined.",
            "**Learn, do, learn, do.** He reads about 4 books a month, 2-3 hours a day, roughly 6,000 over his career, and still reads books on speaking.",
            "On flights he learned Spanish, French and German plus bits of Italian, Russian and Polish, enough to address audiences.",
            "His rule: be willing to do anything to get started; eventually you stumble into the work that fits.",
        ],
        quote=("You can't get worse by doing it.", "— Brian Tracy")),

    theme("goals", C1, ["mindset"], "amber", "Framework", "THE TECHNIQUE HE SAYS PEOPLE CREDIT MOST",
        "Rewrite 10 goals every morning, in the present tense, without looking back",
        "Daily rewriting concentrates you on one-year goals and wears down self-doubt.",
        [
            "A spiral notebook, a fresh page each morning, **10 goals for the next 12 months**, about three minutes; wording changes and goals drop off or get achieved. Do it for 30 days.",
            "Write them as already true (\"I am excellent at it\"); you can also write 10- or 20-year goals, but one-year goals are more visible and motivating.",
            "**Magic wand question:** if one goal could be achieved within 24 hours, which would have the greatest positive impact? Usually family, health, business or money.",
            "**100-goals story:** a young salesman living with his mother wrote 100 goals once over an afternoon, shelved the notebook, and 11 years later ticked off all 100, including marrying a high-school classmate, six business branches and a lake house.",
            "Business Mastery: $5,000 a head, 20-40 per cohort, 1,000 owners over about 7 years, a money-back promise to double income and time off, and he says no refund requests.",
            "Belmar's add: the notebook is a receipt of growth you don't otherwise notice, like a pet you see every day.",
            "**Two wolves:** one of failure, one of success; the one that wins is the one you listen to.",
        ],
        quote=("You go from positive thinking to positive knowing.", "— Brian Tracy"),
        watch="Tracy attributes the results to the subconscious, a \"superconscious\" universal mind and the law of attraction, and calls it a law that works for everybody. Those are his beliefs; the success stories are his own, from his seminars, which he also sells."),

    theme("belief", C1, ["mindset", "career"], "amber", "Principle", "MILLIONAIRE AS AN IDENTITY",
        "Decide to be a self-made millionaire, give it 10 years, then only ask how",
        "Lock the decision in like a safety deposit box; self-doubt is what he says stops most people.",
        [
            "His figures: **8.8 million** American millionaires, 8.8% of wage earners, 90% self-made, many of them immigrants who started with nothing.",
            "Jim Rohn: the point is the person you must become. Lose the money and you can rebuild faster, because you already know the language.",
            "**Self-discipline** is the master quality: do what you should, when you should, whether you feel like it or not. He says Napoleon Hill's The Master Key to Riches reveals it only in the last paragraph.",
            "Pareto 80/20: around 24 he heard the top 20% earn 80% and decided to be in it. Everyone in the top 20% started in the bottom 20%.",
            "Ask what **one skill**, if you were excellent at it, would move you into the top 20%, then 10%, then 5%.",
            "Be an optimist who studies self-made people; walk open houses in expensive neighbourhoods and imagine buying them for cash.",
            "Start earlier, work harder, stay later. Self-made billionaires, he says, are up before 6:00 a.m., move their bodies, then read.",
        ],
        quote=("You cannot achieve on the outside what you don't believe on the inside.", "— Brian Tracy")),

    theme("capture", C1, ["mindset", "dev-workflow"], "green", "Recommendation", "YELLOW PAD AND 30 MINUTES OF SILENCE",
        "Capture every idea on paper, and solve problems by sitting still",
        "Two cheap tools: a pad that never leaves your hand, and a quiet half hour with no input.",
        [
            "He cites an Inc. magazine survey: **49 of 50** presidents of fast-growing companies named the yellow pad as their most important business tool.",
            "Never answer a phone without a pen; if an idea hits while driving, pull over. A missed note can cost 10 or 20 years of work.",
            "**Go into the silence:** 25-30 minutes, no music, no phone, nothing. Hard the first time, then you look forward to it; with a house full of kids he did it parked by a park.",
            "Belmar: Aristotle wrote to Alexander that a leader's first act on waking is a walk. Tracy agrees walking and nature switch on the best parts of the brain.",
            "**Writing a book:** dump everything you could include, sort into chapters, dictate them conversationally. He has written 92 books, published in up to 55 languages (20 steps free on briantracy.com).",
            "In Iran, where he says books cannot be copyrighted, several publishers sell his work in Farsi and he made nothing from millions of copies.",
        ],
        quote=("Your mind is so powerful, but it's just like a radio station. You got to tune into it.", "— Brian Tracy")),

    theme("compound", C1, ["mindset", "finance"], "amber", "Framework", "THE 2% FORMULA",
        "Get a fraction better every day and lock it in",
        "His law of incremental improvement: small, locked-in gains compound into a multiple of your income.",
        [
            "**2% a month**, about 25% a year, a fifth of a percent a day, to increase your income 10x in 10 years.",
            "A seminar attendee in Seattle joked the formula \"doesn't work\", then said he had 10x'd in 6 years; Tracy says he did it in about 5 and then did it again.",
            "He says most people could double their productivity in a day.",
            "Reinvest net profit in what already earns: \"dance with the one what brung you\". Being good at one field does not make you good overnight at another.",
            "His hotel partner's rule: **about a third (30%) of investments fail** however good the due diligence, so size new bets small.",
            "80% of people earn just enough to reach next month, with zero or negative savings.",
            "Belmar: Lincoln would spend 4 of 6 hours sharpening the axe; a long trajectory brings calm instead of all-in bets.",
        ],
        quote=("About a third of your investments, 30% will fail, no matter how much care you put into them", "— Tracy, quoting his business partner"),
        watch="He says 2% a month doubles income in two years and seven months (later 2.7 years). Exactly 2% compounded monthly is about 27% a year and doubles in about 35 months."),

    theme("lessons", C1, ["mindset", "parenting"], "green", "Principle", "NO MISTAKES, ONLY LESSONS",
        "Don't pay twice for the same mistake",
        "Ask what was learned instead of assigning blame, at work and at home.",
        [
            "Every successful person made major early mistakes, including learning who to work with and who not to.",
            "His son Michael was caught shoplifting. Tracy bailed him out, said he wasn't angry, asked what happened, what he learned and what he'd do now, and never raised it again.",
            "Michael was put in charge of his own **one-month grounding**, home after school with Saturdays free, and kept it unsupervised.",
            "Team version: **\"I am responsible and this is what I learned\"**, with three written lessons. Praise the analysis, and people try more things.",
        ],
        quote=("Don't pay twice for the same real estate.", "— Brian Tracy")),

    theme("model", C2, ["career", "consumer"], "green", "Framework", "THE BUSINESS MODEL IS THE PROFIT MODEL",
        "Your business gives exactly the result you designed it to give",
        "Answer four questions with clarity, then change the design until the numbers rise steadily.",
        [
            "Test: sales and profits **steadily up** is a good model; erratic is a warning; falling will kill it. He cites Harvard (80% of Fortune 500 presidents said theirs wasn't working) and a study where 199 of 200 troubled companies had obsolete models.",
            "**Four questions:** what do you sell (as customer happiness), to whom, against whom, and how do you get it to them. The full model has 10 parts, including money and partners.",
            "People buy results, not products. Zappos: \"we're in the happiness business\". A steak house doesn't advertise to vegetarians.",
            "Competition is any other use of the money: Carnival competed with land vacations, not other cruise lines.",
            "**Jay Abraham's three levers:** more sales, bigger sales, more frequent purchases. A new customer costs about 5x keeping one.",
            "A 60-location restaurant chain gave regulars a private booking number, their own table and a welcome champagne; visits went from monthly to every two weeks.",
            "**Golden triangle:** first sale, second sale, referral. Without referrals you eventually go out of business.",
        ],
        quote=("No company can live without the second sale.", "— Brian Tracy")),

    theme("improve", C2, ["career", "consumer"], "green", "Framework", "ASK CUSTOMERS FACE TO FACE",
        "More of, less of, start, stop: then beat rivals on better, faster or cheaper",
        "Sit with customers, ask what it would take to get all their business, and design around how people actually behave.",
        [
            "Ask: what should we do **more** of, **less** of, and **start** doing? Watch competitors, other industries and the leaders; if it works, it is already becoming obsolete.",
            "Musk at Twitter fired 75% of the technical staff and, in Tracy's account, efficiency and satisfaction did not drop, because the work wasn't valued by customers.",
            "You only need one of better, faster, cheaper. Amazon wins on speed and convenience; Bezos started with 30%-off books, a week's wait and publishers shipping direct.",
            "Unless you sell a commodity, buyers ask \"what's in it for me\", not price: a $100-a-head restaurant has queues next to a $10 meal.",
            "**Expediency theory** (from his book Something for Nothing): people take the fastest, easiest route to what they want with little concern for consequences. Build bonuses and offers so the expedient act is the right one.",
            "Inertia sets in once a company is comfortable; keep forcing the question of what is not being done yet.",
        ],
        quote=("The expediency theory says that people always seek the fastest and easiest way to get the thing they want with little concern for the long-term consequences of their behavior.", "— Brian Tracy")),

    theme("team", C2, ["career", "relationships"], "green", "Framework", "HIRE, LEAD, MAKE PEOPLE FEEL IMPORTANT",
        "Build loyalty with a voice, a weekly meeting and visible example",
        "Teams copy what you do; they stay when they feel heard and important.",
        [
            "Albert Schweitzer, whose Lambaréné village Tracy worked at for a week: teach at the school of example, \"for they will learn at no other\".",
            "**Hiring:** write down with colleagues the qualities you want, ask strengths, weaknesses and five-year goals, then listen to your gut.",
            "**Tuesday meeting:** every person is an agenda item (working on what, which problems, what help), and a different person chairs each week. He ran about 22 businesses and often heard it was people's best job.",
            "Involve people in decisions that affect them; keep everyone thinking about revenue, because without it nothing is possible.",
            "**Dale Carnegie:** make people feel important. A big boss he admired wrote down Tracy's answers as if they mattered.",
            "Be open to being completely wrong about your most cherished idea: clear on the goal, flexible on the route.",
        ],
        quote=("Make people feel important. You can never go wrong making people feel important.", "— Tracy, citing Dale Carnegie")),

    theme("zero", C2, ["career"], "amber", "Counterintuitive take", "ZERO-BASED THINKING AND LETTING GO",
        "Knowing what you know now, would you start this again today?",
        "Run the question over every person, product, activity and ad spend; if no, get out fast and with dignity.",
        [
            "From **Peter Drucker**. The tell is stress, anger or preoccupation. Steve Jobs, he says, found 104 products at Apple with only four profitable.",
            "A friend's rule: the best time to fire someone is the first time it crosses your mind. A founder who planned to wait until Friday let his long-time accountant go that Monday, with severance and a hug.",
            "Never fire on a Friday; offer office space and time to job-hunt. **Protect their face:** a good person, wrong job at this time.",
            "Be hardest in sales and marketing: cash flow is blood to the brain.",
            "A turnaround team of three (CEO, accountant, marketer) gets 2-6 months and a bonus of several hundred thousand dollars; \"Chainsaw\" Al Dunlap was the famous, much-hated version.",
            "**Napoleon's orderly retreat:** think a big decision over overnight, then act; a lost battle at five can be won by six.",
            "Stop-loss logic applies: Belmar likens clinging to a product to refusing to cut a losing stock.",
        ],
        quote=("The very best time to fire someone is the first time it crosses your mind.", "— Tracy, quoting a consultant friend")),

    theme("keep", C2, ["career"], "amber", "Principle", "RETENTION AND DOWNTURNS",
        "Pay people at least what the market would, and stop the bleeding when cash dries up",
        "Satisfaction matters, but money comes first; the company's survival comes before keeping everyone.",
        [
            "Match any outside offer if the person is good: compare the raise with the cost of rebuilding their knowledge, like a secretary who knew every major customer by voice.",
            "Give raises before they're asked for: every 3-6 months he offered his accountant Helen one.",
            "If they aren't performing, let them leave.",
            "In a long downturn, decide after **2-3 months**: let people go fairly, with references and a promise to rehire. Delaying can sink the company and those you kept.",
            "His premise: people are lazy, greedy and selfish (three of seven traits he lists) and think of their own families first.",
        ],
        quote=("Stop the bleeding before the patient dies.", "— Brian Tracy")),

    theme("focus", C2, ["career", "mindset"], "green", "Framework", "LAW OF THREE · EAT THAT FROG · IVY LEE",
        "Three tasks are 90% of your value; start the day on number one",
        "He calls this the key to productivity: list, prioritise, finish the top task before anything else.",
        [
            "**Law of three:** of your 20-30 monthly tasks, ask which one you'd do before leaving town for a month, then the second and third. Those three are 90% of your contribution.",
            "Write tomorrow's list the night before; add nothing without writing it down; work the top item non-stop. Beating procrastination can double the day's output.",
            "**IBM:** with 82% of the world computer market, he says, John Akers recast it as an engineering company and sidelined sales; billions in losses followed. Lou Gerstner declared sales eats first, gave everyone a big three, and sales and profits doubled.",
            "**Ivy Lee:** list everything, pick the six most important, rank them, start at one. In Tracy's telling Andrew Carnegie paid over $25,000 for it and trained everyone on it.",
            "Warren Buffett, as quoted: say no to everything but the top two or three tasks.",
            "The greatest motivator is the **perception of progress**.",
        ],
        quote=("Procrastination is not only, as they say, the thief of time, it's the thief of life.", "— Brian Tracy"),
        watch="The Ivy Lee story is usually told about steel executive Charles M. Schwab, not Andrew Carnegie."),

    theme("preserve", C3, ["finance"], "green", "Recommendation", "KEEP IT, COMPOUND IT",
        "Pay yourself first, don't lose money, and let compounding do the work",
        "Financial independence is bought with short-term sacrifice and money that goes in and never comes out.",
        [
            "**10% (or 15-20%) off every paycheck first**, from The Richest Man in Babylon. By his research the average American retires with about $31,000 net worth plus Social Security and Medicare.",
            "**The wedge:** to break Parkinson's Law (expenses rise to meet income), save 50% of every raise. It costs nothing felt. A friend froze his cost of living at 25 and was independent by his early 50s.",
            "Billionaire's rule from Forbes: don't lose money. Separate a relative loss (cash flow recovers it) from an absolute one (gone for good); Tracy lost heavily once for not checking a partner's background.",
            "**What he owns:** income-producing property, preferably apartments, with partners who put their own money in, plus conservative managed portfolios; no speculation and no debt beyond a small home mortgage.",
            "Hire a financial advisor even if you're successful. Every stock trade is a bet against someone studying it 50-60 hours a week.",
            "**10 hours a month** reading about money (Wall Street Journal or the Globe and Mail) versus an hour a week arguing over bills.",
            "His goal: his wife, 9 years younger, never has to worry about money again. Drucker: profits are the cost of the future.",
        ],
        quote=("The only thing easy about money is losing it.", "— Brian Tracy"),
        watch="His allocation reflects his stage of life and wealth. He mentions interest rates having moved from 3% to 7-8% and homes losing about 20%, which dates the conversation to that rate environment."),

    theme("patience", C3, ["finance", "mindset"], "amber", "Cautionary tale", "FORCE-FIELD MONEY AND LIFESTYLE CREEP",
        "Patient money wins; the expensive toy bought too early is what sinks founders",
        "Keep an untouchable reserve, delay the big purchases and want only what is on your own goal list.",
        [
            "After losing most of their money in a first business, his wife Barbara quietly set aside **$10,000** from the house sale. He says they never had a money problem again and credits a \"force field\" that attracts opportunity.",
            "A Wells Fargo manager's warning sign: the owner who buys the big house or boat on debt just before cash flow turns. Wait two or three years.",
            "**Return on life:** how much of your life will you spend on a gadget? Belmar: you pay in the time it took to earn, and many wants are marketing, not your goals.",
            "The Millionaire Next Door habit: don't buy new cars (20%+ gone off the lot), buy 2-year-old ex-lease and drive 10-15 years.",
            "**Law of accelerating acceleration:** progress is slow, then most of a big goal arrives in the last 20% of the time.",
            "Phrase it \"I am a millionaire by 2030\"; a financial plan is a sextant that shows where you are. Allow 10 to 20 years and no get-rich-quick.",
        ],
        quote=("Successful money is patient money.", "— Brian Tracy")),

    theme("family", C4, ["family", "relationships", "parenting"], "green", "Personal story", "MARRIAGE, CHILDREN, NO REGRETS",
        "A child spells love t-i-m-e, and so does a spouse",
        "Say that family comes first every day and prove it with the calendar.",
        [
            "Together with Barbara since 1977; he says they have never had an argument.",
            "She asked him to stop weekend speaking. After sulking he agreed, and every client moved to Fridays or Mondays: **no business lost**.",
            "Trips rarely over two weeks; no golf or fishing; when not working he was with them, with weekly rituals like Saturday movies.",
            "They read about **30 parenting books**, then he wrote How to Raise Happy, Healthy, Self-Confident Children.",
            "Recently he asked each of his four children whether anything he said still hurts; all said no.",
            "Belmar's Singapore tycoon: 20,000 hours learning business, next 20,000 learning to be a husband and dad. Jack of all trades, master of life.",
            "Closing advice: get clear, work the priorities, put relationships above everything; picture the deathbed and ask what you'd wish you'd done more of.",
        ],
        quote=("How does a child spell the word love? And the answer is t i m e.", "— Brian Tracy"),
        watch="The account of the marriage and family is Tracy's own."),
]

PLAYBOOK = [
    {"name": "10 goals", "when": "Every morning · 3 min", "steps": [
        "Fresh page, don't look back.", "10 goals for the next 12 months, present tense.", "Run it 30 days, then keep going."]},
    {"name": "Magic wand", "when": "After the list", "steps": [
        "If one goal happened in 24 hours, which changes the most?", "Which one skill would get you there?", "Write that skill as a goal."]},
    {"name": "Law of three", "when": "Once a month", "steps": [
        "List all 20-30 things you do.", "Pick the one you'd do before leaving for a month, then two more.", "Agree each person's big three."]},
    {"name": "Eat that frog", "when": "Night before + first thing", "steps": [
        "List tomorrow.", "Mark the single most valuable task.", "Start it first and finish before anything else."]},
    {"name": "Silence", "when": "When stuck · 30 min", "steps": [
        "Sit alone, no sound, no screen.", "Don't force it.", "Write down what arrives."]},
    {"name": "Business model check", "when": "Quarterly", "steps": [
        "What do we sell, to whom, against whom, how?", "Ask customers: more, less, start.", "Pull a lever: more sales, bigger, more often."]},
    {"name": "Zero-based thinking", "when": "Whenever something nags", "steps": [
        "Would I start this, or hire them, again today?", "If no: how do I get out, and how fast?", "Sleep on it, then protect their face."]},
    {"name": "Tuesday meeting", "when": "Weekly", "steps": [
        "Everyone is an agenda item.", "Working on, stuck on, need help with.", "Rotate the chair."]},
    {"name": "Money rules", "when": "Every paycheck", "steps": [
        "Move 10%+ out first and never spend it.", "Save 50% of each raise.", "Don't lose money; no early luxury debt."]},
]

TAKEAWAYS = [
    {"icon": "\U0001F4D3", "tag": "Goals", "title": "Write 10 present-tense goals every morning for 30 days."},
    {"icon": "\U0001F438", "tag": "Productivity", "title": "Pick tomorrow's most valuable task tonight and finish it before opening anything else."},
    {"icon": "\U0001F9F9", "tag": "Leadership", "title": "Apply the start-it-again-today test to one product, one expense and one role."},
    {"icon": "\U0001F501", "tag": "Business", "title": "Ask your best customers what to do more of, less of and start, then design for the second sale and the referral."},
    {"icon": "\U0001F4B0", "tag": "Money", "title": "Automate a 10%+ transfer out of every payment and send half of every raise after it."},
    {"icon": "\U0001F46A", "tag": "Family", "title": "Book the time with your partner and children first and fit work around it."},
]

HOT_TAKES = [
    {"take": "People hate to be wrong, but always be open to the possibility that you could be wrong", "cite": "— Brian Tracy", "why": "leader's discipline"},
    {"take": "Poor people get up as late as they can", "cite": "— Brian Tracy", "why": "contentious"},
    {"take": "Do you think that anybody will ever come up with a business to compete with Amazon ever in the history of the world?", "cite": "— Brian Tracy", "why": "dated-proof dismissal of future rivals"},
    {"take": "Satisfaction, joy is okay, but the money comes first.", "cite": "— Brian Tracy", "why": "against purpose-first management"},
    {"take": "Everybody should read the Wall Street Journal", "cite": "— Brian Tracy", "why": "flat prescription"},
    {"take": "jack of all trades, master of none. But I don't find that to be true", "cite": "— Luke Belmar", "why": "contrarian on specialisation"},
]

CLAIMS = [
    {"who": "Brian Tracy", "claim": "Improving 2% a month multiplies income tenfold in ten years", "metric": "income", "target": "10x", "by": "10 years", "condition": "the gains are locked in", "entity": None},
    {"who": "Brian Tracy", "claim": "Saving 10% or more, not losing it and compounding makes you wealthy by the time you settle down", "metric": "savings rate", "target": "10%+", "by": "working lifetime", "condition": "no losses", "entity": None},
    {"who": "Brian Tracy", "claim": "Going from nothing to a millionaire takes ten to twenty years", "metric": "time to $1M", "target": "$1M net worth", "by": "10-20 years", "condition": None, "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Books named: Tracy's Goals, Eat That Frog, Something for Nothing and How to Raise Happy, Healthy, Self-Confident Children (audio via Nightingale-Conant); Hill's Think and Grow Rich (new Harper Collins edition with Tracy's introduction); The Richest Man in Babylon; The Millionaire Next Door; Delivering Happiness.", "tag": "Reading list"},
    {"icon": "\U0001F3A4", "title": "Tracy's career as he tells it: over 90 books, 1,000+ audio and video programs, consulting for more than 1,000 companies (over 100 billion-dollar multinationals), 30+ talks for IBM from 1984, and 21 ways to become a self-made millionaire.", "tag": "Background"},
    {"icon": "\U0001F6A2", "title": "Side stories: crossing Africa to Johannesburg, working a Norwegian freighter from Halifax to England, and opening speeches in China with the local greeting.", "tag": "Biography"},
    {"icon": "\U0001FA99", "title": "Belmar says he made money fast through early crypto and online selling and calls it possibly an anomaly; he offers to buy Tracy some Bitcoin.", "tag": "Host"},
    {"icon": "\U0001F517", "title": "Belmar's framing: time, energy and attention are the only resources you truly have; a leader knows, goes and shows the way (John Maxwell); without cash flow the business perishes.", "tag": "Host"},
]

GLOSSARY = [
    {"term": "Law of three", "def": "Three of your tasks produce about 90% of your value."},
    {"term": "Zero-based thinking", "def": "Asking whether, knowing what you now know, you would start this again today."},
    {"term": "Expediency theory", "def": "People take the fastest, easiest route to what they want with little regard for long-term consequences."},
    {"term": "Golden triangle of sales", "def": "First sale, repeat sale, referral."},
    {"term": "The wedge", "def": "Saving half of every income increase so spending can't absorb it."},
    {"term": "Parkinson's Law", "def": "As used here: expenses rise to meet income."},
    {"term": "Relative vs absolute loss", "def": "A loss your cash flow can recover versus one you never get back."},
]
