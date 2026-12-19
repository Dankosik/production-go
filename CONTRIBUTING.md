# Contributing to Production Go

Start with a plausible bad decision and a real caller that could suffer it. If two correct solutions satisfy the same contract, leave room for both.

## Authoring rules for agent skills

- **Single source of truth & Skill tool calls**: keep shared material inside the single skill that owns it, and reach other skills by naming the Skill tool (`Call the Skill tool with "<skill>"`)—no relative `../go-*` cross-skill links.
- **Invocation sync**: model-invoked skills omit `disable-model-invocation` and `policy` in `agents/openai.yaml`; user-invoked orchestrators set both `disable-model-invocation: true` and `policy.allow_implicit_invocation: false`.
- **Context pointers & branch disclosure**: front-load leading words and distinct trigger branches in model-invoked descriptions; inline what every branch needs in `SKILL.md` and move branch-specific rules into sibling `references/*.md` files.
- **No-op pruning & positive targets**: delete sentences modern models already obey by default and checks already enforced by `gofmt`/`go vet`; state positive targets rather than bare prohibitions, and reserve hard prohibitions for real guardrails paired with the positive action.
- **Fresh non-forked contexts**: every phase brief or review subagent runs in a fresh context window without forking parent conversation history, receiving only its primary inputs.

## Verification

Every fenced Go block in Markdown must be a self-contained, `gofmt`-clean test package with a named `Test` or runnable `Example` and expected `// Output:`. Keep pedagogical examples outside installed skills under `docs/examples/`, and multi-file projects under `examples/`. Run [all local checks](README.md#verify-this-distribution), [mutation exercises](lints/README.md) for affected claims, and `actionlint` for workflow edits.

Try a realistic unsignposted task with a fresh agent before claiming a routing improvement. Keep the original notices; contributions use MIT OR Apache-2.0.
