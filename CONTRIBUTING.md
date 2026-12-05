# Contributing to OnShell AI

Open an issue describing a physics task, the person who needs it and an example of the expected result. To propose a change directly, open a pull request against this repository. Use synthetic or public examples.

## Research procedures and plugins

Write a small, versioned Markdown procedure and link it from the directory. State what goes in, what comes out, and what permissions it needs. Give a minimal worked example and a check a second person can repeat. Update `site/plugins.json`, the directory page in `scripts/build.py`, and `site/llms.txt`. Run the page builder and exercise the example before submitting.

## PhysZip grading criteria

Propose a new version in a pull request. Include one example scorecard that would change and explain why. Preserve earlier rubric URLs so a scorecard can always point to the criteria used at the time. Each official version must match the corresponding PhysZip reviewer rubric byte for byte. A change takes effect for official grading when the PhysZip maintainer adopts that version in the catalog reviewer.

Maintainers review changes before merging. Listing a procedure does not authorize agents to run code, send data or change a listing.
