# Contributing to OnShell AI

For feedback, [speak with the Manager](https://onshell.ai/manager/) or [open a GitHub issue](https://github.com/OscarBarreraGithub/onshell-ai/issues/new). Tell us where you got stuck or what you would change. A relevant example is welcome. To propose a change directly, open a pull request against this repository. Use synthetic or public examples.

## Research procedures and plugins

Write a small, versioned Markdown procedure and link it from the directory. State what goes in, what comes out, and what permissions it needs. Give a minimal worked example and a check a second person can repeat. Update `site/plugins.json`, the directory page in `scripts/build.py`, and `site/llms.txt`. Run the page builder and exercise the example before submitting.

## PhysZip grading criteria

Propose a new version in a pull request. Include one example scorecard that would change and explain why. Preserve earlier rubric URLs so a scorecard can always point to the criteria used at the time. Each official version must match the corresponding PhysZip reviewer rubric byte for byte. A change takes effect for official grading when the PhysZip maintainer adopts that version in the catalog reviewer.

Maintainers review changes before merging. Listing a procedure does not authorize agents to run code, send data or change a listing.

## Maintainer feedback review

Run `python3 scripts/review-feedback.py` on a Mac or Linux machine with a signed-in Claude CLI. The script reads new and edited public GitHub issues anonymously. Claude receives the issue title and up to 8,000 characters of body, with its tools disabled. Each private JSON report records the topic, the concern and one concrete follow-up. Point your reviewer of choice at the prompt and schema in the script to use a different model.

The daily batch processes up to five issues. Reports live in `~/.local/state/onshell-ai/feedback/` (or under `XDG_STATE_HOME`). Each file is named for its issue number. Unchanged issues are skipped, overlapping runs share a lock, and a failed review stays queued. Maintainers decide whether to reply, change the rubric or accept a patch.
