META = {
    "title": "From 20 Days to 38 Minutes: How One Company Transformed With AI",
    "channel": "Salim Ismail",
    "speakers": "Salim Ismail, Sergio (Grupo PDC), the Grupo PDC / Vikingo AI team, coach Fabian",
    "date": "2026-12-05",
    "video_url": "https://www.youtube.com/watch?v=C1PSZJMR-uQ",
    "thread_line": "5 threads · the two workflows · choosing and mapping work · governance · people reaction · scaling",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Grupo PDC, a consumer goods company in seven Latin American countries, put eight AI agents on two workflows in a 90-day pilot.",
    "A forecast that took 20 days is calculated in 38 minutes, and is ready in at most three days with human review.",
    "Purchase orders run at about 13 seconds each; in shadow mode decisions matched staff 47 out of 47.",
    "First AI forecast accuracy was 69.3% against 70% for the old process: a starting point, not a win on accuracy.",
    "The surprises were human: exposed errors, job fears, and wrong corrections feeding the agents.",
    "The operating rule is that agents operate and people decide.",
]

THEMES = [
    {
        "id": "workflows", "tags": ["dev-workflow"], "color": "green", "badge": "Results",
        "status": "90-DAY PILOT",
        "title": "Purchase orders and demand forecasting",
        "lead": "Two workflows that move the business, one repetitive and one complex.",
        "bullets": [
            "About 50% of sales go to supermarkets and large wholesalers, who mostly email orders with up to 40-50 attachments that key account managers typed into the ERP.",
            "A dispatcher agent checks each price against JD Edwards and stock, holds mismatches with a reason, and a prioritizer ranks urgency; unusual file formats go to a person.",
            "The old forecast took 20 days across sales, operations, inventory and lead times, with about 3,000 products and 60 people in purchasing and imports.",
            "Models now compete per product, with machine learning beating the statistical ones, and six agents interpret promotions, flag outliers, watch inventory, plan production and supply, and keep score.",
            "Accuracy started at 69.3% versus 70%; Sergio calls that terrible but expects it to improve very quickly.",
        ],
        "quote": {"text": "I think it's a terrible accuracy, but that's our starting point.", "cite": "— Sergio, Grupo PDC"},
        "watch": "Salim Ismail presents this as a case study for his OpenExO method and programs.",
        "names": None,
    },
    {
        "id": "mapping", "tags": ["dev-workflow"], "color": "gray", "badge": "Method",
        "status": "START WITH THE WORK",
        "title": "Choosing the workflow and mapping what really happens",
        "lead": "Most of the value came from discovering that documented and actual processes differ.",
        "bullets": [
            "Four moves: break work into tasks, design agents with one responsibility and a named owner, build governance in, then prove it alongside the existing process.",
            "More than 20 candidate workflows narrowed to two that could be proven in 90 days; the work broke into over 60 tasks, all done by people.",
            "Data sat across systems, Excel macros and heads; staff said they used Excel, not the central database, and gaps in the history still limit the production plan.",
            "Process and technology teams, usually separate, mapped together.",
            "Integration: data is synced around 3 a.m. and agents cannot write directly to core systems, only through an interface layer, during a JD Edwards to SAP migration.",
        ],
        "quote": {"text": "we don't start with the technology, we start with the work.", "cite": "— Salim Ismail"},
        "watch": None,
        "names": None,
    },
    {
        "id": "governance", "tags": ["dev-workflow"], "color": "green", "badge": "Practice",
        "status": "BORN GOVERNED",
        "title": "Governance: earned autonomy, kill switches and a checked learning loop",
        "lead": "Every agent has a human owner, limits and a stop button.",
        "bullets": [
            "Agents start by recommending and earn autonomy through shadow tests; the coach slowed the team down to cost out failures and plan for affected roles.",
            "Kill switches exist per agent and per workflow, designed to stop first and collect the reason after; used once, in edge-case testing.",
            "Human corrections can be wrong, so a supervisor approves each one before the agent learns it.",
            "Agents call a person below 90% confidence or in defined situations; the decision lands on a phone app with a deadline and a backup, so people do not become the bottleneck.",
        ],
        "quote": {"text": "agents do the prep work and people do the call.", "cite": "— Vikingo AI team"},
        "watch": None,
        "names": None,
    },
    {
        "id": "people", "tags": ["career", "dev-workflow"], "color": "amber", "badge": "Friction",
        "status": "HUMAN REACTION",
        "title": "Exposed mistakes and fear for jobs",
        "lead": "Switching the agents on surfaced planners' errors, and people did not take it well.",
        "bullets": [
            "The pilot immediately caught big mistakes in the current purchase planning.",
            "Staff feared looking bad and losing jobs.",
            "A hiring freeze about a year ago plus natural attrition and internal transfers have absorbed the change so far.",
            "The stated aim is growth and moving people to selling and customer time, not cutting jobs.",
            "The board was skeptical that a framework was needed; Sergio argues agentic rollouts are risky without one.",
        ],
        "quote": {"text": "how do we focus on growth rather than cutting jobs?", "cite": "— Sergio, Grupo PDC"},
        "watch": None,
        "names": None,
    },
    {
        "id": "scale", "tags": ["dev-workflow", "software"], "color": "gray", "badge": "Next",
        "status": "PLATFORM, NOT PROJECT",
        "title": "A reusable agent platform that may become a product",
        "lead": "The team built a platform so new workflows reuse existing agents.",
        "bullets": [
            "Vikingo AI is the internal tech company: 50 people, mostly developers, working as a business within the business.",
            "Parent agents with specialized sub-agents mean one update propagates across companies; each agent has a name and avatar.",
            "A forecasting agent could also drive financial budgets; Sergio sees 50 agents very quickly.",
            "Other companies have shown interest, and the team expects a new product line.",
            "What made it finish: a coach, an end goal, Monday and Thursday meetings; Sergio says it would have faded after three or four weeks otherwise.",
        ],
        "quote": {"text": "everybody knows this is huge but nobody's doing anything.", "cite": "— Sergio, Grupo PDC"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F5FA", "tag": "Process", "title": "Map how work actually happens before building any agent"},
    {"icon": "\U0001F3AF", "tag": "Scope", "title": "Pick a workflow with business impact that can be proven in 90 days"},
    {"icon": "\U0001F6D1", "tag": "Governance", "title": "Give each agent an owner, a kill switch and shadow tests"},
    {"icon": "\U00002705", "tag": "Learning loop", "title": "Review human corrections before agents learn from them"},
    {"icon": "\U0001F91D", "tag": "People", "title": "Plan the roles of affected staff before rollout"},
]

HOT_TAKES = [
    {"take": "everybody knows this is huge but nobody's doing anything.", "cite": "— Sergio, Grupo PDC", "why": "dismissal of peers"},
    {"take": "I think humans mess it up most of the time and you should leave the forecasting run run run alone.", "cite": "— Sergio, Grupo PDC", "why": "contrarian"},
    {"take": "if you don't take action your competitors for sure will.", "cite": "— Sergio, Grupo PDC", "why": "urgency call"},
]
CLAIMS = []
RELATIONS = []
OTHER_NEWS = []
GLOSSARY = [
    {"term": "Shadow mode", "def": "Running an agent beside the live process and comparing decisions without acting on them."},
    {"term": "S&OP", "def": "Sales and operations planning: turning a demand forecast into production and purchasing."},
]
