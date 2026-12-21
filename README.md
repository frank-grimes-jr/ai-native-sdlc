# AI-native software development

**[Present the full story](https://frank-grimes-jr.github.io/ai-native-sdlc/case.html#tour)** · 53 slides from the engineering journey through the end-to-end flow, feature handoffs and team discussion. Use the arrow keys to advance or go back. Press **R** to jump to a QA stop.

**[Engineering evolves. So should your AI-DLC.](https://frank-grimes-jr.github.io/ai-native-sdlc/)** · [End-to-end flow](https://frank-grimes-jr.github.io/ai-native-sdlc/flow.html) · [Journey poster](docs/journey.pdf)

Follow a reporting team from manual work to skills, MCP lookups, a coordinator and independent specialists. Use the team exercise to choose the smallest change that solves the next problem.

**[Feature walkthrough · One export, two attempts](https://frank-grimes-jr.github.io/ai-native-sdlc/case.html)** · [Present walkthrough only](https://frank-grimes-jr.github.io/ai-native-sdlc/case.html#present) · [Interactive swimlanes](https://frank-grimes-jr.github.io/ai-native-sdlc/case.html#swimlanes) · [One-page map](docs/swimlanes.pdf) · [Map and eight steps](docs/case.pdf)

Follow a lost export response through a simulated release. Run `python -B docs/retry.py` to check overlapping submissions and reconnects in a temporary database.

[Reevaluate the workflow](docs/review.md) after a consequential discovery. [Maintenance instructions](AGENTS.md) explain how to record and verify a change.

[Open the interactive explorer](https://frank-grimes-jr.github.io/ai-native-sdlc/explorer.html) · [Read the guide](docs/guide.pdf) · [Download the offline workshop](https://frank-grimes-jr.github.io/ai-native-sdlc/workshop.zip)

Follow a report export from a user complaint through a specification, an implementation plan, a test, independent review and user acceptance. Use the eight sections of the explorer to inspect triggers, tools, example requests and the evidence behind each decision.

![Development pipeline](docs/development-pipeline.png)

## Run a 30-minute workshop

1. Start with the [facilitator guide](docs/staff-workshop.md). Use [the worksheet](docs/pilot-template.md) to bring one real feature into the discussion.
2. Open [the QA pipeline](docs/qa-pipeline.png) and predict why an empty lookup response can pass a smoke test.
3. Run the offline exercise from this repository with Python 3.10 or newer.

~~~sh
python docs/lab.py
python docs/lab.py --lookup export_rules
python docs/lab.py --drift
~~~

The last command should exit 1. It changes a fixture in memory to demonstrate stale evidence. The [nine examples](docs/workshop-data.json), simulated timings, reviewer assessments and user cases are training material. They grant no access or release authority.

## Reuse the components

| Directory | What to inspect |
|---|---|
| [Skills](skills/) | Lifecycle recipe, project-neutral templates, community skills and attribution |
| [Plugins](plugins/) | Eight read-only MCP operations with a transport test, plus the optional Babysitter package |
| [Agents](agents/) | Independent review profiles with scoped evidence and no write permissions |
| [Docs](docs/) | Self-contained Pages site, PDF, diagrams and executable Python lab |

Review instructions and scripts before enabling them. Cloning the repository activates no tools. Third-party material keeps its own license notices. The offline ZIP contains the training materials. Clone the repository for the full engineering toolkit.
