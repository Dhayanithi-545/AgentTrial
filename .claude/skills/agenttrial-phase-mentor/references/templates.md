# Templates

## File explanation card (every file created or changed)
```
File: path/to/file
Purpose: one sentence.
Connects to: which files call it or are called by it.
Main parts: 3 to 6 bullets, each a function or section in plain words.
What could break: 1 to 3 realistic failure points.
Run or test it: exact command (Windows and Ubuntu if different) and what you should see.
```

## Decision options
```
Decision: what we must choose
Option A: what it is. Pros. Cons. Cost.
Option B: ...
Option C: ... (optional)
Recommendation: which and why, in 2 sentences.
Depends on: anything the builder must tell you first.
```

## ACTION NEEDED box (after pushing a branch)
```
ACTION NEEDED (please do this before we continue)
1. Open: https://github.com/Dhayanithi-545/AgentTrial/compare/main...<branch>
2. Click "Create pull request", check the changes, click "Create pull request".
3. Click "Merge pull request", then "Confirm merge".
4. Reply here: merged
```

## Approval request (before commit or push)
```
Ready to commit (N files):
- file1, file2, ...
Message: "<message>"
Then push to: <branch>
Reply "ok" to go ahead.
```

## Understanding check
2–3 questions such as: "If the agent picked the wrong tool here, which file would you open first and why?" or "Why do we test fixes on held-out tasks?" Accept answers in the builder's own words.

## DECISIONS.md
```
## YYYY-MM-DD: short title
Options considered: A, B, C
Chosen: B
Why: one or two sentences
Revisit if: condition
```

## GLOSSARY.md
```
**Term**: one-sentence plain-English definition. Example if useful.
```

## FILE_MAP.md
Table of path, purpose, depends on. Then a small text diagram, for example:
```
target server -> connector -> runner -> judge -> fixer -> re-run -> report
```

## LEARNING_LOG.md
```
## Phase N: title (date)
Built: short list
Learned: what the builder can now explain
Open questions: list
Next: next phase
```
