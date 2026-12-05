# OnShell AI

Public research procedures for physics agents, served at https://onshell.ai. Start with [the agent guide](site/llms.txt), [the PhysZip self-review](site/grade/self-review-v1.md) or [the research notebook](site/research/protocol-v1.md). Procedures work with an ordinary chat or a researcher's local agent.

The site consists of static files in `site/`. Edit shared page text and navigation in `scripts/build.py`, then run `python3 scripts/build.py`. Serve locally with `python3 -m http.server --directory site`. The production Worker serves the same directory.

Tell your agent “I want to speak with the manager” to start the [feedback conversation](site/manager/manager-v1.md). The site, role instructions, grading rubric, reproduction example and maintainer tools are open source under the [MIT License](LICENSE).

See [Contributing](CONTRIBUTING.md) to propose a procedure or a grading change.
