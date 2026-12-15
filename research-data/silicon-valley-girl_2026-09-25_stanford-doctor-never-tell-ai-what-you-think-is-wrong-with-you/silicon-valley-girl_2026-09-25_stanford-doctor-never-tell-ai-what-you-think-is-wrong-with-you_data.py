META = {
    "title": "Stanford Doctor: Never Tell AI What You Think Is Wrong With You",
    "channel": "Silicon Valley Girl",
    "speakers": "Dr. Jonathan Chen (guest, Stanford physician and computer scientist), host (Silicon Valley Girl)",
    "date": "2026-09-25",
    "video_url": "https://www.youtube.com/watch?v=oOpF0ZXSXuk",
    "thread_line": "5 threads · AI beats doctors but not on trust · how to ask health questions · what AI misses · screening and early detection · deskilling and where this goes",
    "category": "life",
    "region": "",
}

SNAPSHOT = [
    "Chen's trial found GPT-4 alone diagnosed better than doctors using it, which he calls \"uncomfortable\" but not a reason to drop doctors.",
    "Regular people with AI did worse than without it in a Nature Medicine triage study: models agree with you and amplify a wrong path.",
    "His rule for prompting: give objective facts and never state what you think is wrong; safety tuning also biases toward higher triage.",
    "Summaries fail by omission, not hallucination, and long histories cause context rot; \"chart lore\" copies old diagnoses forward.",
    "Early detection in healthy people \"almost always\" turns into a dead end; genetics and symptoms are the exceptions he names.",
    "Roughly 20% of health is medicines, 30% genetics and 50% behaviour; he sees AI companions as the behaviour lever.",
    "He sees AI prescribing as inevitable but won't back curing all diseases in 10 years; \"your biology is a lot smarter than any AI\".",
]

THEMES = [
    {
        "id": "human-plus-ai",
        "tags": ["health", "career"],
        "color": "amber",
        "badge": "Counterintuitive take",
        "status": "STUDIES",
        "title": "AI alone beat doctors with AI, and laypeople with AI did worse",
        "lead": "Chen's studies break the idea that human plus computer always wins, and show where the human adds value instead.",
        "bullets": [
            "The host cited a randomised trial with **70 practicing doctors**: those who saw the AI before forming an opinion did better.",
            "His earlier study set out to help doctors with GPT-4 and found GPT-4 alone beat doctors who had it, which cuts against the \"fundamental theorem of informatics\" that human plus computer beats either.",
            "Context: a third of the doctors had never used a chatbot and a third only once or twice; with real-time teaching the combination improved but still trailed AI alone.",
            "In a Nature Medicine study, regular people given AI for triage did **worse than without it**: they ask the wrong way and the AI confidently follows them down the wrong path.",
            "He compares it to a mirror: AI amplifies what you do, good or bad, so \"dropping in people's lap doesn't actually solve all our problems\".",
            "He says the doctor's identity as holder of knowledge is under \"existential angst\"; answer to \"do you need doctors\" is yes, but for something different.",
            "Chainsaw analogy: useful but dangerous; a former pastor is suing ChatGPT after it said a blood clot was fine.",
        ],
        "quote": {"text": "knowing everything doesn't make you somebody who's worthy of trust.", "cite": "— Jonathan Chen"},
        "watch": "Chen directs AI in medical education at Stanford and says he is \"very biased\" toward democratising expertise.",
        "names": None,
    },
    {
        "id": "how-to-ask",
        "tags": ["health", "dev-workflow"],
        "color": "green",
        "badge": "Recommendation",
        "status": "HOW TO ASK",
        "title": "Give objective facts, not your theory, and use AI to explain and prepare",
        "lead": "Models are sycophantic and anchor on what you suggest, so describe, don't diagnose.",
        "bullets": [
            "Never say what you think is wrong: describe the symptoms in \"objective statements\"; he cites a rash example where ChatGPT said scabies and the doctor said allergy.",
            "Safety tuning pushes triage upward: companies prefer you go to the ER unnecessarily than be told it's fine.",
            "Ask it to assume the opposite or \"convince me why it's not\" and use follow-up questions as a sparring partner; this is more useful than reading an article.",
            "Saying \"I'm a doctor\" formalises the style; you can also request a more accessible format; use it to translate, not decide.",
            "Good uses: explain a note or jargon, prepare four bullets and questions for the appointment, and for an undiagnosed or delayed diagnosis ask what anybody may be missing after several doctors.",
            "Specialty choices like picking chemotherapy need more opinions; \"worth it\" is a question of values, not facts.",
            "For a second opinion, ask Gemini and Claude to double check ChatGPT, then synthesise; he says this gets safer answers.",
            "Ideal setup: a continuous coach and ongoing dialogue, grounded in your doctor's real note rather than your own guesses; he can't officially call it medical advice but people will use it anyway.",
            "Host's setup: a Perplexity chat with seven years of labs and 23andMe raw data that generates a custom PDF for each doctor; Chen sees this as net good.",
        ],
        "quote": {"text": "Don't tell it what you're thinking.", "cite": "— Jonathan Chen"},
        "watch": "Chen declined to endorse any product; he says he still uses ChatGPT and Claude, and personalities differ between models.",
        "names": None,
    },
    {
        "id": "failure-modes",
        "tags": ["health", "software"],
        "color": "red",
        "badge": "Structural critique",
        "status": "WHAT AI MISSES",
        "title": "Errors of omission, context rot and copied-forward diagnoses",
        "lead": "In hospitals the common failure isn't invention but leaving things out and trusting what the chart already says.",
        "bullets": [
            "Summaries have to omit; the common error is **omission**, like forgetting a lung nodule needing follow-up, not hallucination.",
            "Stanford plugged a ChatGPT-style tool into its Epic record; with many notes the model gets confused on dates and numbers and mixes in irrelevant history (\"context rot\").",
            "\"Chart lore\": a stigmatising label copies forward; a homeless man called schizophrenic stayed that way in summaries even though psychiatry found otherwise.",
            "Communication is the same problem: a 10-page drug label tells the patient nothing, so selection matters.",
            "A \"no harm\" study still finds harmful advice from every model.",
            "Vulnerable people, including those with mental-health issues, are less able to catch mistakes, and a business thread with a health question worsened answers.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "screening-health",
        "tags": ["health"],
        "color": "gray",
        "badge": "Perspective",
        "status": "SCREENING AND LIFESTYLE",
        "title": "Screening healthy people mostly fails; behaviour is half of health",
        "lead": "He argues for diet, exercise and symptom-led checks over scans for the asymptomatic, with AI as a coach.",
        "bullets": [
            "Full-body MRI success stories hide thousands of scans that find nothing; early detection in healthy people \"almost always\" ends in a dead end.",
            "Pancreatic cancer (five relatives died) and ovarian cancer screening don't work yet; breast and colon screening were studied broadly.",
            "Small lesions found early may be cleared by the immune system; survival hasn't changed as much as detection; better treatment lets later catches be treated.",
            "AI might one day track biomarkers over **10 years** to find signals, though it can also be confused by noise.",
            "Symptoms, unexplained 10-pound weight loss or family history (his parents both died of heart attacks in their 40s) call for aggressive evaluation.",
            "Annual physicals show no clear benefit; health is roughly **20% medicines, 30% genetics, 50% behaviour**.",
            "Genetics is high leverage for things like familial hypercholesterolemia, but only interesting for the other 90%.",
            "AI companions could be the lever for behaviour change through continuity and nudges, the way a trainer provides motivation and accountability.",
        ],
        "quote": None,
        "watch": "Opinions on screening are Chen's clinical view and were delivered with caveats; he said he was \"trying to be optimistic\".",
        "names": None,
    },
    {
        "id": "deskilling-future",
        "tags": ["health", "career"],
        "color": "amber",
        "badge": "Contested",
        "status": "WHERE THIS GOES",
        "title": "Deskilling risk, doctor-free prescribing, and what makes a professional",
        "lead": "Chen thinks AI prescribing is coming and that doctors must keep competence, communication and character.",
        "bullets": [
            "Endoscopists using AI polyp detection got better, then did **worse than before** once it was switched off: deskilling and never-skilling.",
            "His definition of a professional: **competence, communication and character**, all three.",
            "Students should still learn knowledge, since judgment needs the vocabulary; he is disappointed in Bill Gates's claim that AI would replace many doctors and teachers within 10 years.",
            "He says AI prescribing is inevitable and \"already happening\": a Utah regulatory experiment lets companies like Doctronic and Legion Health refill safe medicines with no human check.",
            "He doesn't back curing all diseases in 10 years but expects a front door to the doctor's office to become \"boringly normal\" in a few years.",
            "After seeing GPT-4 he \"threw away half my research program\"; he is excited about role-play practice conversations, agentic workflows, and democratising expertise.",
            "Personal: his blood pressure was 155 over 90 at a colonoscopy, he keeps a spreadsheet, and he calls himself a terrible patient; he is also a magician.",
        ],
        "quote": {"text": "your biology is a lot smarter than any AI we've ever created or ever will.", "cite": "— Jonathan Chen"},
        "watch": "Utah refill programs and Gates's quote are cited as examples; Chen says he would not have said AI prescribing out loud three years ago.",
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F9FE", "tag": "AI health", "title": "State symptoms as plain facts and leave your own diagnosis out of the prompt."},
    {"icon": "\U0001F501", "tag": "AI health", "title": "Ask the AI to argue the opposite, then ask a second and third model to double check."},
    {"icon": "\U0001F4DD", "tag": "AI health", "title": "Paste your doctor's real note and ask for jargon explained and four bullets to bring."},
    {"icon": "⚖️", "tag": "Safety", "title": "Check high-stakes decisions with someone accountable; low-stakes questions are fine on your own."},
    {"icon": "\U0001F3C3", "tag": "Health", "title": "Put effort into diet, exercise and symptom-led checks before buying scans while healthy."},
]

HOT_TAKES = [
    {"take": "Don't tell it what you're thinking.", "cite": "— Jonathan Chen", "why": "Direct rule for prompting health questions"},
    {"take": "knowing everything doesn't make you somebody who's worthy of trust.", "cite": "— Jonathan Chen", "why": "Limit of knowledge vs accountability"},
    {"take": "your biology is a lot smarter than any AI we've ever created or ever will.", "cite": "— Jonathan Chen", "why": "Absolute claim that biology outsmarts AI"},
    {"take": "I'm a little disappointed in him because he really should know better about how economics works.", "cite": "— Jonathan Chen", "why": "Criticises Bill Gates's forecast"},
]

CLAIMS = [
    {"who": "Jonathan Chen", "claim": "A front door to the doctor's office through AI will become boringly normal within a few years.",
     "metric": "AI as front door to care", "target": "boringly normal", "by": "a few years", "condition": None, "entity": None},
    {"who": "Jonathan Chen", "claim": "AI that prescribes medicines is inevitable and already happening in limited form such as refills.",
     "metric": "AI prescribing", "target": "inevitable", "by": None, "condition": None, "entity": None},
    {"who": "Jonathan Chen", "claim": "Curing all diseases within the next 10 years is not plausible.",
     "metric": "curing all diseases", "target": "not plausible", "by": "2036", "condition": None, "entity": None},
    {"who": "Jonathan Chen", "claim": "Tracking biomarkers over 10 years could let AI spot pancreatic cancer risk 10 years in advance.",
     "metric": "early detection of pancreatic cancer", "target": "10 years in advance", "by": None, "condition": "if AI can find a real signal in long-run biomarker trends", "entity": None},
]

RELATIONS = []

OTHER_NEWS = [
    {"icon": "\U0001F4DA", "title": "Sources referenced: a New York Times article (\"AI defeats doctors\") and a story of a pastor suing over medical advice, a Nature Medicine triage study, Bill Gates's 10-year forecast, Utah's Doctronic and Legion Health refill pilot, medical tools Glass Health and Open Evidence (licence required).", "tag": "Sources"},
    {"icon": "\U0001F9EA", "title": "Stanford is testing every major model for safety, since \"nobody's done that study\"; Chen wants clinicians and families to know which is safest.", "tag": "Research"},
]

GLOSSARY = [
    {"term": "Sycophancy", "def": "A model's tendency to agree with what the user suggests, in either direction."},
    {"term": "Context rot", "def": "Quality drops when a model is given too many notes at once; it confuses dates and numbers."},
    {"term": "Chart lore", "def": "A diagnosis or label copied forward in a medical chart until nobody questions it."},
    {"term": "Deskilling / never-skilling", "def": "Losing, or never building, a skill because a tool does it for you."},
    {"term": "Errors of omission", "def": "Summaries that leave out an important item rather than inventing one."},
]
