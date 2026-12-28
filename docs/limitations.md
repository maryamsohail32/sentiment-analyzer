# Limitations

This project is a learning/demo sentiment analyzer. Its output should be treated as an estimate, not as a reliable measure of a person's intent or emotional state.

Known limits to keep in mind:

- Sarcasm, irony, slang, and mixed reviews can be misclassified.
- Short text gives the model very little context.
- Language, dialect, and domain differences can change results; text unlike the training examples may score poorly.
- A confidence score is not proof that a label is correct.
- Do not use the output for decisions about people, such as hiring, grading, or moderation, without human review.

When reporting results from this repo, describe the exact sample used and avoid accuracy claims unless they come from a documented evaluation run.
