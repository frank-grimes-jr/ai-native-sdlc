# Skill sources

Start with [ai-native-sdlc](ai-native-sdlc/SKILL.md), a team adaptation of Anthropic’s published playbook for Codex. It includes artifact templates and metrics. Use the smallest set of procedures appropriate to each task.

The 26 upstream entries in [upstream.json](upstream.json) preserve installed source identities and folder hashes. Each directory carries the upstream MIT notice. Twenty-four come from [agent-skills](https://github.com/addyosmani/agent-skills), one from [skills](https://github.com/vercel-labs/skills) and one from [book-to-skill](https://github.com/virgiliojr94/book-to-skill). The latter includes its Python helpers. Check dependencies and review scripts before use.

The eight shorter recipes for context, controlled studies, interface reference, service design, compatibility, database operations, startup and client releases are portable teaching versions. The catalog shows how a team could track copies from Claude Code. The three operations recipes here are newly generalized equivalents. No project credentials or project commands are required.

Copy only a selected skill directory to the relevant project skill root after reviewing it. Preserve existing local files. System skills such as skill-creator and skill-installer and hosted packages such as PDF and Visualize remain supplied by their respective hosts.
