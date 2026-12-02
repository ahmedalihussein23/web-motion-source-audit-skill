# Static CSS prompts for web animation review

Some CSS motion patterns deserve focused review, but source-only checks cannot establish the rendered experience. This scanner highlights a small set of patterns and explicitly leaves browser verification to the reviewer.

Maintained by Ahmed Ali Hussein Al-Janabi. This individual project is a small, inspectable prototype and does not claim production certification.

## Features

- Flag layout-affecting declarations inside keyframes.
- Flag broad `transition: all` and `will-change: all`.
- Prompt for reduced-motion review when motion is present but the file lacks a reduce media query.
- Scan CSS only; no browser, network, or project code execution.

## Demo

[Open the hosted example](https://ahmedalihussein23.github.io/engineering-agent-skills/demos/web-motion-source-audit/). It shows actual output from the CLI run on the included synthetic fixture; the page itself does not execute Python or inspect another site.

Reproduce the output from the central repository root:

```bash
python skills/web-motion-source-audit/scripts/audit_motion.py docs/demos/web-motion-source-audit/demo_fixture --format json
```

The findings are heuristic review prompts, not confirmed defects. The demo does not measure rendered behavior or performance.

## Installation

### Universal Agent Skills CLI

Install into a project with the current Agent Skills CLI (Python is needed only for the bundled script):

```bash
npx skills add ahmedalihussein23/web-motion-source-audit-skill --skill web-motion-source-audit --agent codex --copy --yes
```

The CLI supports repository sources and named skills. See [CLI documentation](https://www.skills.sh/docs/cli). Installation verification is recorded in `TESTING.md`; a test using `DISABLE_TELEMETRY=1` avoids generating leaderboard telemetry.

### Claude Code

The CLI can target Claude Code with `--agent claude-code`. For manual project installation, copy the entire `skills/web-motion-source-audit/` directory to `.claude/skills/web-motion-source-audit/` (user scope: `~/.claude/skills/web-motion-source-audit/`). Keep `scripts/` beside `SKILL.md`.

### OpenAI Codex

The CLI can target Codex with `--agent codex`. For manual project installation, copy the full `skills/web-motion-source-audit/` directory to `.agents/skills/web-motion-source-audit/` (user scope: `~/.agents/skills/web-motion-source-audit/`). Start a new Codex session after adding it.

### GitHub Copilot and other clients

The folder follows the portable Agent Skills layout. The skills CLI documents targets for multiple coding agents, but this project's runtime behavior has not been tested in each client. See the [Agent Skills format](https://agentskills.io/specification) and the [CLI's supported agent list](https://www.skills.sh/docs/cli).

### ChatGPT

This repository does not claim direct raw-`SKILL.md` import into ChatGPT. Use a ChatGPT skill/plugin import surface only if it is available to your account or workspace; no ChatGPT import test has been performed.

## Quick start

```bash
python skills/web-motion-source-audit/scripts/audit_motion.py examples --format markdown
```

## Usage

```bash
python skills/web-motion-source-audit/scripts/audit_motion.py examples --format markdown
```

See [`skills/web-motion-source-audit/SKILL.md`](skills/web-motion-source-audit/SKILL.md) for trigger conditions, workflow, edge cases, and limitations.

## Comparison

The design-audit space already includes broader code and rendered-interface reviews. This package differs by being a small offline CSS pattern scanner with a few named heuristics and no browser dependency. It is not a visual auditor or performance profiler, and no head-to-head comparison has been performed.

## Supported platforms

| Surface | Status |
|---|---|
| Agent Skills CLI discovery/install | Public GitHub-source install tested with the Agent Skills CLI for Codex; target runtime not tested; see `TESTING.md` |
| Claude Code | CLI file-placement tested; runtime not tested |
| OpenAI Codex | CLI local install tested; runtime not tested |
| GitHub Copilot | CLI file-placement tested; runtime not tested |
| ChatGPT | Direct import not claimed or tested |

## Testing

Run the local unit tests, metadata validator, and release preflight example; review `SECURITY.md` before use:

```bash
python -m unittest discover -s tests -v
python scripts/validate_skill.py
```

Test outcomes and CLI installation checks are recorded in [`TESTING.md`](TESTING.md).

## Limitations

- Output is a review aid and may be incomplete or heuristic.
- Do not pass private data unless its local inspection is authorized.
- No browser behavior, client runtime, or cross-platform installation is claimed unless explicitly recorded as tested.

## License and attribution

MIT License. The first version was extracted from the maintainer's [`engineering-agent-skills`](https://github.com/ahmedalihussein23/engineering-agent-skills) collection and is maintained as a separate product. No competitor content or code was copied.

## Contributing

Contributions should include a focused example, tests for executable behavior, clear limits, and no private data or credentials.

