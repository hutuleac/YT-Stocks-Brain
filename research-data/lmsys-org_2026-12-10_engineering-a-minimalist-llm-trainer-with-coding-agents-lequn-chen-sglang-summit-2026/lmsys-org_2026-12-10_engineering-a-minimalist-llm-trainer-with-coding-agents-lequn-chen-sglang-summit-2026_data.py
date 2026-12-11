META = {
    "title": "Engineering a Minimalist LLM Trainer with Coding Agents | Lequn Chen | SGLang Summit 2026",
    "channel": "LMSYS Org",
    "speakers": "Lequn Chen (Perplexity)",
    "date": "2026-12-10",
    "video_url": "https://youtu.be/kfuzigv1UEM",
    "thread_line": "5 threads · framework pain · pipeline parallelism and padding · parallelism design · benchmarks · agent-written code",
    "category": "dev",
    "region": "",
}

SNAPSHOT = [
    "Lequn Chen of Perplexity explains why the team built its own LLM training framework, called Lotus, instead of extending Megatron.",
    "Existing frameworks carry too many features, untested combinations and hundreds of tuning knobs.",
    "Lotus drops pipeline parallelism and padding, using expert parallel plus FSDP for MoE weights and context parallel for long inputs.",
    "Reported result: **2x to 4x** faster than Megatron, with 1M-context runs that Megatron cannot complete.",
    "The codebase is written 100% by coding agents, kept clean by one chosen solution per feature, composition and strict types.",
    "Code, methodology and the agent workspace are to be open sourced very soon.",
]

THEMES = [
    {
        "id": "framework-pain",
        "tags": ["ai-infra", "software"],
        "color": "red",
        "badge": "Structural critique",
        "status": "WHY BUILD A NEW TRAINER",
        "title": "Building on existing training frameworks is painful",
        "lead": "Features are easy to write and very costly to validate in combination",
        "bullets": [
            "Megatron is the **de facto standard**, but new model support and features are scattered across repos, branches, forks and PRs; merging takes weeks to months.",
            "RL frameworks such as Miles keep their own Megatron forks; TorchTitan, meant to be simpler, was not.",
            "Many code paths are untested, which leads to **silent failures** and performance degradation.",
            "Getting a runnable setup across hundreds of tuning knobs takes hundreds of hours and a lot of GPU time.",
            "Training has shifted: frequent new attention mechanisms, much smaller and **very dynamic** RL batches, documents up to 1M tokens, and big high-speed domains like NVL72.",
        ],
        "quote": {"text": "the problem is the possible feature combinations grows exponentially. So this problem space is so big that even the agents cannot help.", "cite": "— Lequn Chen"},
        "watch": None,
        "names": None,
    },
    {
        "id": "pp-padding",
        "tags": ["ai-infra"],
        "color": "red",
        "badge": "Flagged problem",
        "status": "TWO DESIGN CHOICES TO REMOVE",
        "title": "Pipeline parallelism and padding are the main sources of waste",
        "lead": "Remove both from the start instead of optimizing around them",
        "bullets": [
            "Pipeline bubbles need retuning whenever the model, hardware, dataset or upstream implementation changes.",
            "Reducing bubbles needs a big batch, which conflicts with RL's small ones; tuned Megatron often ends up **running without** pipeline parallelism while still paying its engineering cost.",
            "The concept leaks into model, trainer and optimizer code and weakens types, so errors a type checker could catch surface at runtime.",
            "Padding is still the training default even though inference engines have not padded since **continuous batching** in 2022.",
            "Padding waste is linear in linear layers, quadratic in attention, and in MoE layers routes all pad tokens to one expert, creating load imbalance.",
        ],
        "quote": {"text": "You don't need to come up with this kind of optimizations that shouldn't even exist.", "cite": "— Lequn Chen"},
        "watch": None,
        "names": None,
    },
    {
        "id": "parallelism",
        "tags": ["ai-infra", "semis"],
        "color": "green",
        "badge": "Design choice",
        "status": "TARGET: 1T-PARAMETER MODELS, 1M CONTEXT",
        "title": "Two meshes: EP plus FSDP for experts, context parallel for long inputs",
        "lead": "Solve the MoE experts and you solve most of the scaling problem",
        "bullets": [
            "At about **18 bytes** per parameter, a trillion-parameter model does not fit one NVL72 rack without leaning on CPU memory, so the design scales across racks.",
            "Experts hold **98-99%** of MoE weights; FSDP shards them and expert parallel runs inside each NVLink domain, reusing existing kernels.",
            "Pipeline waste is structural; FSDP communication costs essentially nothing once a few thousand tokens of computation cover it.",
            "For 1M context, tokens are sharded over **32 or 64 GPUs**.",
            "Ring attention, Ulysses and all-gather KV were all tried; **all-gather KV** won: easy to implement, no head-count limit, no attention kernel changes.",
            "Newer models keep shrinking the KV cache, so that communication keeps getting cheaper, and the same all-gather primitive serves linear attention.",
        ],
        "quote": None,
        "watch": None,
        "names": None,
    },
    {
        "id": "results",
        "tags": ["ai-infra", "semis"],
        "color": "green",
        "badge": "Reported benchmarks",
        "status": "SFT COMPARISON VS MEGATRON",
        "title": "Lotus reports 2x to 4x over Megatron and near-parity on B200",
        "lead": "The lead grows with context length",
        "bullets": [
            "On a GLM Flash model Lotus was about **4x** faster than Megatron in an SFT comparison that also included a third-party LoRA training service; at 1M context Megatron would not run.",
            "NVL8 works too: B200 reaches about **90%** of GB200 speed, with a power cap difference of 1 kW vs 1.2 kW.",
            "NVL8 needs two additions: two-step context parallel over NVLink and RDMA, and at least **32,000** tokens per GPU per microbatch against 4,000 on GB200.",
            "Kernels from Nvidia's Cake project, which generates them with agents, added a **60%** boost on top of the team's own.",
            "As an early access partner for Vera Rubin, initial testing shows it about **1.8x** faster than GB200.",
            "Numerical checks found bugs in Flash Attention, PyTorch and Miles; the fixes were upstreamed.",
        ],
        "quote": None,
        "watch": "These are Perplexity's own measurements of its own framework, presented before the code is public.",
        "names": [
            {"name": "Perplexity", "blurb": "Built the Lotus training framework with coding agents", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
            {"name": "Nvidia (NVDA)", "blurb": "Cake kernel project and Vera Rubin early access", "stance": "CASUAL MENTION", "conviction": "None", "horizon": None},
        ],
    },
    {
        "id": "agent-code",
        "tags": ["dev-workflow", "software"],
        "color": "green",
        "badge": "Recommendation",
        "status": "100% AGENT-WRITTEN CODEBASE",
        "title": "Keeping agent-written code free of slop takes basic software engineering",
        "lead": "Cut the choices, compose small tested parts and let types block mistakes",
        "bullets": [
            "The setup is simple: a **loop** calling coding agents, one folder for instructions and another where agents raise questions.",
            "For each feature, try several solutions, **bake in the best one** and avoid exposing knobs, so later features need no combination testing.",
            "Build small components with clear responsibilities, then test and trust them layer by layer.",
            "Testing every combination of branches grows **exponentially**; composition makes the test count grow linearly.",
            "Design types so that mistakes cannot be represented.",
        ],
        "quote": {"text": "There's only one choice. And so you don't have to tune the tuning knobs.", "cite": "— Lequn Chen"},
        "watch": None,
        "names": None,
    },
]

TAKEAWAYS = [
    {"icon": "\U0001F3AF", "tag": "Agent workflow", "title": "Pick one solution per feature and delete the knobs before letting agents extend the code."},
    {"icon": "\U0001F9EA", "tag": "Testing", "title": "Compose small components and test each layer instead of testing every combination."},
    {"icon": "\U0001F6E1️", "tag": "Types", "title": "Encode invariants in types so agent mistakes fail before runtime."},
    {"icon": "⚙️", "tag": "Training", "title": "Skip padding and pipeline parallelism from the start when designing for MoE and long context."},
    {"icon": "\U0001F440", "tag": "Open source", "title": "Watch for the Lotus release, including its agent workspace."},
]

HOT_TAKES = [
    {"take": "agents write code very, very fast, but it will take very long time for you to convince yourself that this is correct.", "cite": "— Lequn Chen", "why": "verification, not writing, is the bottleneck"},
    {"take": "the pipeline parallel concepts, it just pollutes the whole training framework.", "cite": "— Lequn Chen", "why": "dismisses a standard technique"},
    {"take": "leverage the type system to make the mistakes impossible to express.", "cite": "— Lequn Chen", "why": "design stance for agent-written code"},
]

CLAIMS = [
    {"who": "Lequn Chen", "claim": "Perplexity will open source the training framework, its methodology and the agent workspace very soon.",
     "metric": "open-source release", "target": "code, methodology and agent workspace", "by": None, "condition": None, "entity": "Perplexity"},
]

RELATIONS = [
    {"from": "Perplexity", "rel": "partners_with", "to": "Nvidia (NVDA)", "note": "early access partner for Vera Rubin"},
]

OTHER_NEWS = []

GLOSSARY = [
    {"term": "Pipeline parallelism", "def": "Splitting model layers across devices in stages, leaving idle bubbles between them."},
    {"term": "FSDP", "def": "Fully sharded data parallel: model weights are split across GPUs and gathered when needed."},
    {"term": "Expert parallel (EP)", "def": "Spreading a mixture-of-experts model's experts across GPUs and routing tokens to them."},
    {"term": "Context parallel", "def": "Splitting one long sequence's tokens across many GPUs."},
    {"term": "NVL72 / NVL8", "def": "Nvidia systems linking 72 or 8 GPUs in one high-speed NVLink domain."},
]
