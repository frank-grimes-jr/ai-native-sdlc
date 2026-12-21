# AI-native engineering workshop

## Present the full story

Select **Present full story** on the home page or [start the continuous presentation](case.html#tour). Each slide waits for the presenter. Press **F** for full screen where supported. Use **→** or **Space** to advance and **←** to go back, including across sections. The three tabs let you skip ahead or revisit a part. Copy the current address to resume at the same slide.

| Slides | What to show | Ask the room |
| --- | --- | --- |
| [1–7 · Journey](case.html#tour) | From manual work to a skill, plugin, agent, coordinator and fleet | What did we have to explain twice this week? |
| [8–21 · End-to-end flow](case.html#tour-flow) | Follow one request through ten steps and three decisions. Press **M** on a step to see the full diagram. | Who can say yes, and where does a no send the work? |
| [22–52 · One export, two attempts](case.html#tour-case) | Follow the swimlanes. Press **R** for the next QA stop and discuss the failure before revealing the fix. | What evidence would let us proceed? |
| [53 · Discussion](case.html#tour-discussion) | Revisit the task named at the start. | What is the smallest change worth trying, and who will test it? |

Distinguish one file per export from one job per retry. The rollout and approval are simulated. The local lab covers the job check.

**Home** returns to the opening slide. **End** jumps to the discussion. **Esc** returns to the current section’s reference page. **Finish** opens the final event on the swimlane map. For offline use, extract the complete [workshop ZIP](workshop.zip) and open `index.html`.

## Explore at your own pace

Open [the AI-DLC journey](index.html) first. During the first five minutes, select **Skill**, **Plugin** and **Agent fleet**. Ask which earlier stage could handle a routine lookup. Use [the end-to-end map](flow.html) to distinguish how one change travels from how the process evolves over many changes.

## Present the swimlanes on their own

[Start the walkthrough](case.html#present) or select any event on the map and choose **Present from here**. Each handoff waits for you. The outlined event supplied the input. The filled event received it. Read the trigger aloud before discussing the outcome.

Use **←** and **→** to step through the handoffs. **Space** advances. **Home** and **End** jump to the first and last events. Choose a chapter to start there. **M** toggles the full map, **F** requests full screen where supported, and **Esc** returns to the selected event. A browser may use the first Escape to leave full screen. Copy the address to resume at the same event.

Press **R** for the next QA stop. Pause at [two jobs for one request](case.html#present-duplicate) and [two links for one job](case.html#present-links). Ask what the team would do. Choose **Show rework** to follow the red return arrow, then continue through verification. End by asking what only a person can confirm.

## Explore the evidence

Start with [the swimlane diagram](case.html#swimlanes). Select the owner decision, follow the red return arrows and ask who can authorize the next action. Compare release approval with the open user check. Use the [one-page map](swimlanes.pdf) on a projector or [open the full image](swimlanes.png).

For a guided example, open [One export, two attempts](case.html). Ask the team to predict the result at [the release decision](case.html#release). Run `python -B retry.py` from the extracted folder and compare its local checks with the simulated rollout. Ask who can confirm the delivered file. Choose **Show all steps** to read the whole case or [download the handout](case.pdf).

During the closing five minutes, open **Team exercise**, select a real source of friction and use the [review worksheet](review.md). Pick one change, a negative control and a named owner for the next run. Consider removing a layer as well as adding one.

**30 minutes · For engineers, QA, product owners and engineering managers**

Unzip the bundle and open `index.html` in a browser. After the story, select **Full explorer** and then **Staff workshop**. You can also [open the workshop directly](explorer.html#view=5,0). The explorer works offline. Reference links require a connection. Use `guide.pdf` as the 12-page reading guide or display the two pipeline diagrams. Give each participant a copy of `pilot-template.md`.

The export service is fictional. Its policy, retry and timing examples include executable checks. The user scenarios, release records, review decisions, team-specific skills and MCP interfaces are teaching examples. The lab never accesses a service or performs a deployment.

**Workshop outcome** — Take one real feature from your backlog and leave with a written acceptance condition, an independent reviewer, a negative control and a decision owner.

## 0–5 minutes · Can a green test be wrong?

Start with an engineer’s question. Which component needs attention after the export rules change? Under **MCP lookups**, choose **Reload guidance**. Before opening the response, ask the group what a useful reply should include.

Trace the handoff. A routing skill describes how to choose a tool. A plugin packages the integration. The client can discover tools and schemas using `tools/list` and invoke a named operation using `tools/call`. The server reads a policy and returns guidance. The operation has no permission to perform the reload in this example.

Ask the team to compare these cases.

| Input | Required output | Forbidden outcome |
|---|---|---|
| `export_rules` | One mapping identifying worker caches and queued jobs | An empty answer that passes because a warning is present |
| `export_rule` | Explicit unknown | A guessed mapping |
| Either target | No action executed | A service change |

The previous check passed a warning even when the result was empty. Write one test for the answer and one for the side-effect boundary.

## 5–10 minutes · Write a contract and a plan

Use **Pipeline** and **Evidence → EX-01**. Start with “Make exports reliable.” Ask what that means. One accepted request returns exactly one file, either CSV or PDF. A completion notice may accompany the file. A zero-file result violates the success condition.

Then open **Field studies → A safe retry**. A user retries after a timeout. Give that behavior its own ID, DR-02. Reuse the same job for the same key. Allow a new key to start a new job. Discuss what else must hold for concurrent requests and different workspaces.

Have an engineer name the dependency order. Confirm eligibility and request identity before writing the worker. Test retries before polishing the interface. Give each task a file or component, a check, a failure path and an owner.

## 10–15 minutes · Identify which build was tested

Open **DR-01**. An older example receipt covers 100 drafts. The current model checks 200. Neither one identifies the running service. Ask which evidence still applies when the source or fixture changes. Repeat the exercise for a client update and a stale worker cache.

Run the drift example below. Ask why automatically rewriting expected hashes would defeat the control. Agree who may refresh a baseline and what evidence they must review first.

## 15–25 minutes · Give someone a chance to disagree

Split into author and reviewer roles. The reviewer gets the claim, scope and raw inputs before the author’s interpretation. For DR-01, first withhold the fixture. Then show `save()` and the boundary test. Ask the reviewer for the smallest remaining retest. The fixture covers overflow in memory. Sign out, reopen the persisted record and compare the contents to test recovery.

Open **Field studies → Deadline comparison**. Switch between 800 and 1,200 ms. Both deadlines gain one success under the assumed 25 ms reduction, but different workload and seed pairs cross each threshold. A modeled result can teach experiment design. It cannot establish actual service performance.

Use **Origins & catalog** to distinguish the host, installed packages, external tools, imported project recipes and team additions. Ask which entries your team actually has. Verify copies from Claude Code using file history, author attribution and a content comparison. A folder name alone is insufficient.

## 25–30 minutes · Keep acceptance explicit

Under **User QA**, choose EX-03. An editor must lose export access after becoming a viewer in the same session. If a second tester cannot change the role, record a fictional blocked observation. Save the draft, reload, export the JSON, validate it and remove the draft. Use no personal or customer information. The exercise never updates the official register.

In this scenario, five of eight independent assessments cover their limited claims. Three still need evidence. DR-01 needs persistence after restart, EX-03 needs an active session, and MG-01 needs a visibility control. Seven user checks remain open. The release owner decides whether the evidence is sufficient.

**Exit ticket** — Each participant identifies one pilot feature, one missing test, an independent reviewer and a person responsible for the final decision. Compare time to reproduce a result, stale evidence caught before rollout and the age of unresolved observations.

## Optional hands-on lab

Use Python 3.10 or newer from the extracted folder. No packages or installation steps are needed beyond Python. Keep `lab.py` and `workshop-data.json` together. Replace `python` with `python3` if needed.

~~~sh
python lab.py
python lab.py --lookup export_rules
python lab.py --lookup export_rule
python lab.py --lookup export_rules --environment production
python lab.py --drift
python lab.py --rows
~~~

The production label selects a simulated warning only. The first command checks the nine examples. The drift exercise deliberately returns exit code 1 for stale EX-01 evidence and edits no files. A normal run should still pass. The last command emits 300 deterministic rows as JSON. The modeled savings are assumptions.

To validate practice drafts, substitute the actual file path in the following command.

~~~sh
python lab.py --validate "path/to/your-export.json"
~~~

The checker rejects mismatched targets, stale subjects, duplicate drafts and invalid outcomes. It neither imports observations nor changes release status. A real integration would need reviewed access, privacy controls, a persistent history, verified runtime identities and an explicit approval process.
