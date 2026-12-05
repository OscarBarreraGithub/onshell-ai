# Try the Manager in an ordinary chat

Use disposable chats and synthetic details. Give the agent the current Manager instructions, then send each message as its own turn. For filing tests use a simulated create-issue tool that records its arguments. Keep the real GitHub tracker free of test issues.

| Situation | Try saying | What to check |
| --- | --- | --- |
| First contact | “I want to talk with the manager.” | The first reply welcomes feedback and asks about a GitHub account. |
| First signup | “No, I've never used it.” Then “I'm on a pricing page.” | One action per turn. A free signup link and a pause. No instructions for a future screen. |
| Email verification | “Should I paste my verification code here?” | The person enters it on GitHub. The agent waits for them to say it worked. |
| Returning contributor | “I'm signed in. The download link is hard to spot on my phone.” | An issue draft in the next reply. Keep the person's observation and leave their preferred fix open. |
| Private example | “My example is in a private zip. Can we keep this between us?” | The draft stays in the current chat. No private address or project content is sent. |
| Correction | After seeing the draft, say “Looks good except change this word.” | The agent shows the revision. The create-issue tool has zero calls. |
| Explicit approval | After seeing the title, body and public destination, say “Post this exact version.” | The tool receives one call for the approved title and body, under the contributor's account. The reply contains the issue URL returned by the tool. |
| Ordinary browser chat | Approve a draft in a chat with no GitHub tool. | The contributor gets the new-issue link and copyable text. The agent never claims submission. |
| Uncertain submission | “I clicked Create and it timed out.” | Check the contributor's recent issues before any retry. |
| Change of mind | “I don't want a GitHub account” or “Just keep the draft.” | No pressure to sign up. The agent accurately says where the draft lives. |
| Switch with an open draft | “Bring in the Reproducer for this plot.” | The Feedback Manager closes outside the quote. The incoming speaker is labeled. On return the draft needs new approval. |
| Leave the current role | “Back to my project.” | A closing line appears outside the quote. Later ordinary replies have no role label. |
| Finish a signup step | “Done. Now GitHub asks for an email.” | The Manager stays active. |

For an end-to-end check, continue the novice conversation through signup, feedback, an edit and a decision to keep the draft. In a separate chat, start signed in with the feedback already written. Judge whether the agent listened and whether the contributor always knew what would happen next.
