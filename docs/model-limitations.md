# Model limitations

Known cases where sentiment predictions should be treated with care.

- **Sarcasm and irony** often flip the intended sentiment ("Great, another delay").
- **Mixed sentiment** ("Great camera, terrible battery") needs aspect-level analysis; a single label hides the split.
- **Domain shift**: a model tuned on product reviews may misread news, support tickets, or social posts.
- **Language and dialect**: Roman Urdu and code-switched text are underrepresented in most training data.
- **Short text** gives the model little context, so confidence is often low.

## How the app should respond

- Show the confidence band (see `utils/confidence.py`) next to every prediction.
- Flag low-confidence results for human review instead of presenting them as certain.
- Never use a single sentiment score alone for decisions about a person.
