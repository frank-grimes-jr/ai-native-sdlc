# Integrations

- [engineering-tools](engineering-tools/) is a working stdio MCP workshop plugin. It implements the eight illustrated calls. Six replay the exact example arguments, one runs the local reload policy and one checks the workshop evidence. The production label is simulated. Keep the plugin beside the repository’s docs directory.
- [Babysitter](babysitter/) preserves the optional Codex package, skills and hooks from the installed 6.0.2 manifest and its upstream MIT notice. The package lock contains its own generator version. Review upstream runtime requirements and hooks before activation. This workshop does not start them.
- GitHub, PDF, Visualize and other hosted integrations require their provider’s installation and permissions. The catalog explains their role. No account bindings, private plugin caches or vendor runtime binaries are supplied.

## Run the example server

From the root, create a virtual environment and activate it using the command for your shell. Then run

~~~sh
python -m pip install -r plugins/engineering-tools/requirements.txt
python -B plugins/engineering-tools/smoke.py
python -B plugins/engineering-tools/configure.py
~~~

The last command creates an ignored local .mcp.json with absolute paths for the selected interpreter. It refuses to overwrite an existing file. Use the manifest with a compatible host or register the server directly with the Codex CLI using your own absolute paths.

~~~sh
codex mcp add engineering-tools -- /absolute/path/to/venv/python /absolute/path/to/plugins/engineering-tools/server.py
~~~

Read [service-lookup](engineering-tools/skills/service-lookup/SKILL.md) and [examples.json](engineering-tools/examples.json) for the arguments. The server uses no network connection or external database. Python 3.11 or newer is recommended for the optional MCP tools.
