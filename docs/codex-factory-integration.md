# Codex Factory integration

This branch contains reusable RouteLLM pieces used by
[Codex Factory](https://github.com/scottconverse/codex-factory):

- `FactoryDifficultyRouter`, a binary local sequence-classifier adapter that
  preserves RouteLLM's `calculate_strong_win_rate(prompt)` contract; and
- acceptance-evidence labels for weak/strong Factory task pairs.

Factory interprets the score as the probability that a stronger capability lane
is required. Permission policy, named Critical risks, role combination,
provider/model selection, budgets, process supervision, receipts, dataset
review, calibration, and release gates remain in Codex Factory.

No Factory-trained checkpoint or validated threshold is included here.
RouteLLM's Chatbot Arena checkpoints must not be represented as validated
Factory coding-role classifiers.

The branch also defers construction of the OpenAI client used by embedding
routers. This allows local-only routers to be imported without credentials;
embedding routers construct the same client when invoked.

Upstream RouteLLM is developed by LMSYS Org and RouteLLM contributors under
Apache License 2.0. Codex Factory retains full paper, author, license, revision,
modification, and non-endorsement attribution in its vendored
`third_party/routellm/NOTICE.md`.
