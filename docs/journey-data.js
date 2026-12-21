window.journey = {
  "name": "Engineering",
  "slug": "ai-native-sdlc",
  "edition": "Teaching scenario  /  Report exports",
  "intro": "Follow a team from a single support request to a coordinated investigation. Each step answers a different problem in the way the team works.",
  "historyTitle": "Try it with a report export",
  "scope": "This fictional team illustrates a decision process. The code and test fixtures are available in the workshop repository.",
  "stages": [
    {
      "title": "One request at a time",
      "caption": "A one-off task",
      "question": "What did we have to explain twice?",
      "problem": "Imagine an export service with no shared AI instructions. A user reports duplicate files. Each engineer starts by reconstructing request identity, retries and the worker’s response.",
      "change": "Write down the expected outcome and a counterexample. Replay the same request key and check that it returns one job. Use a different key to prove new requests still work.",
      "keep": "A one-off question needs a direct answer and evidence. Wait for recurrence or costly ambiguity before maintaining a shared procedure.",
      "proof": "In this fictional workshop, DR-02 covers sequential retries. The Python lab implements the narrow check in memory. No real deployment is involved.",
      "source": "Inspect the example",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/docs/lab.py",
      "deep": "6,5",
      "owner": "Owner and developer"
    },
    {
      "title": "A skill remembers the fix",
      "caption": "Repeated procedure",
      "question": "What should the next session remember?",
      "problem": "Every export issue starts with the same questions. Which workspace, role, request key and build were involved? Skipping one can make unrelated jobs look identical.",
      "change": "Write a small skill with a trigger, required inputs, test steps and stopping conditions. Ask the agent to verify the target and reproduce the issue before proposing a change.",
      "keep": "Keep the procedure as a skill while the steps are stable and a person can verify the outcome. Automate repeated data collection when it becomes costly or error-prone.",
      "proof": "The project-context skill is a portable example. It records the branch, pending changes and target, and keeps source evidence separate from deployment.",
      "source": "Read the skill",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/skills/project-context/SKILL.md",
      "deep": "3,0",
      "owner": "Skill author"
    },
    {
      "title": "A plugin checks the facts",
      "caption": "Repeated lookup",
      "question": "Which part should a tool do?",
      "problem": "The instructions explain how to inspect a job. Engineers still repeat the same joins and sometimes mistake an empty response for evidence that no job exists.",
      "change": "Keep the skill as the routing guide. Package it with an MCP server that exposes bounded operations. A client calls lookup_job with an example request key. The result distinguishes attempts, jobs and files.",
      "keep": "A predictable input and result can stay a tool. Add an agent only when the next step requires a judgment across several pieces of evidence.",
      "proof": "The teaching plugin exposes eight read-only contracts. Six replay fixed examples. The two other operations run a policy check or compare saved evidence.",
      "source": "Inspect the plugin",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/tree/main/plugins/engineering-tools",
      "deep": "2,2",
      "owner": "Plugin maintainer"
    },
    {
      "title": "An agent owns one question",
      "caption": "A judgment call",
      "question": "Who can challenge an assumption?",
      "problem": "A unit test rejects the 201st draft. Does that prove the last valid draft survives a restart? A passing test answers only part of the question.",
      "change": "Give an integrity reviewer the claim, fixture and raw result. Ask for a counterexample and the smallest retest. Keep the author’s conclusion out of the initial brief.",
      "keep": "One reviewer is sufficient for one disputed claim. If several reviews depend on the same evolving state, give someone responsibility for ordering them.",
      "proof": "The example reviewer can confirm capacity in memory. A restart and a comparison with saved data are still required to establish persistence.",
      "source": "Read the reviewer profile",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/agents/integrity_auditor.toml",
      "deep": "6,4",
      "owner": "Independent specialist"
    },
    {
      "title": "A coordinator holds the plan",
      "caption": "Interdependent work",
      "question": "Who owns the shared state?",
      "problem": "The team wants to compare five configurations. Different test fixtures, clocks or retry settings would make the results impossible to interpret.",
      "change": "Ask the study lead to freeze inputs, define the control, assign questions and reconcile results. A designated operator handles any authorized environment changes. The example lead is read-only.",
      "keep": "Use a coordinator when ordering, conflicting evidence or shared resources need a single decision maker. Keep acceptance and release authority with the owner.",
      "proof": "The model compares six workloads and five seeds across two budgets. Each reviewer must use the same row keys and assumptions.",
      "source": "Read the lead profile",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/agents/study_director.toml",
      "deep": "4,2",
      "owner": "Study lead"
    },
    {
      "title": "A fleet tests competing explanations",
      "caption": "Independent questions",
      "question": "What can safely run in parallel?",
      "problem": "An export can miss its deadline because of workload size, policy, queue time or a retry. A single aggregate count cannot separate those explanations.",
      "change": "One lead assigns fixtures, policy, timing and failures to four specialists. An independent auditor checks the expected keys against raw results. The lead resolves disagreements with a matched retest.",
      "keep": "Use the fleet when independent questions can be checked in parallel and their outputs reconciled. Return routine policy questions to a single tool.",
      "proof": "The bundled lab models 300 cases. A duplicate can hide a missing row even when the count still reads 300. This is a teaching model, not a service benchmark.",
      "source": "Inspect the roles",
      "url": "https://github.com/frank-grimes-jr/ai-native-sdlc/tree/main/agents",
      "deep": "4,2",
      "owner": "Lead + four specialists + auditor"
    }
  ],
  "history": [
    [
      "01",
      "Observe",
      "Capture the duplicate job and identify what success means.",
      0,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/docs/lab.py"
    ],
    [
      "02",
      "Remember",
      "Turn a repeated investigation into a reusable checklist.",
      1,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/skills/project-context/SKILL.md"
    ],
    [
      "03",
      "Retrieve",
      "Give the checklist a bounded, testable way to collect facts.",
      2,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/tree/main/plugins/engineering-tools"
    ],
    [
      "04",
      "Challenge",
      "Ask a specialist to identify the smallest missing control.",
      3,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/agents/integrity_auditor.toml"
    ],
    [
      "05",
      "Coordinate",
      "Freeze the inputs so every reviewer sees the same experiment.",
      4,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/agents/study_director.toml"
    ],
    [
      "06",
      "Compare",
      "Run independent reviews and reconcile the results.",
      5,
      "https://github.com/frank-grimes-jr/ai-native-sdlc/tree/main/agents"
    ]
  ],
  "labs": [
    [
      "A misleading timer",
      "Fix the measurement before tuning the service.",
      "Processing takes 650 ms. A worker-only timer reports success under an 800 ms target.",
      "The job also waits 200 ms in a queue. The user has already waited 850 ms before delivery.",
      "Measure queue time and processing separately. Start the acceptance clock when the user submits the request.",
      "Inspect the timing role",
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/agents/timing_analyst.toml"
    ],
    [
      "A green test with no answer",
      "Strengthen the lookup contract.",
      "The old smoke check accepted a warning and an empty list. Nobody verified the useful part of the answer.",
      "The lab shows why the legacy handler passes. A stronger test checks a known key and an unknown key separately.",
      "Require one useful mapping for export_rules and an explicit unknown for export_rule. Neither can trigger an action.",
      "Inspect the working test",
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/docs/lab.py"
    ],
    [
      "A claim too broad for its test",
      "Ask for a smaller, stronger review.",
      "A passing capacity test was used to argue that stored drafts would survive a restart.",
      "An independent reviewer can establish the storage limit in memory. The fixture never restarts a service.",
      "Split capacity and recovery into separate claims. Test the second with persistent storage and an observed restart.",
      "Read the evidence cases",
      "https://github.com/frank-grimes-jr/ai-native-sdlc/blob/main/docs/workshop-data.json"
    ]
  ]
};
