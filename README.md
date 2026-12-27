# tool registry

Public package registry for [`tool`](https://github.com/Coobyk/tool).

`tool install <name>` resolves short names from this registry and installs the
reviewed release pinned in its package entry.

New upstream releases are promoted automatically after two checks pass: a
successful release workflow run on trusted runners (GitHub-hosted, Blacksmith,
or Depot) and an AI security review of the source diff since the pinned
version. Anything else leaves the pin untouched and fails the run.

Registry URL:

```text
https://raw.githubusercontent.com/Coobyk/registry/main/registry.json
```

## Adding a package

Submit a repository at <https://tool.coobyk.com/registry>. The `Registry
submission` workflow resolves the latest release, checks trusted-runner
provenance, runs the AI source review, derives the package metadata and asset
hints, and — on approval — writes the package file with a server-assigned UUID
and commits it. No pull request is needed.

Maintainers can also add one file at `packages/<uuid>.json` directly:

```json
{
  "id": "00000000-0000-4000-8000-000000000000",
  "name": "my-package",
  "source": "github",
  "repo": "your-user/my-package",
  "description": "What it does",
  "version": "v1.2.3"
}
```

Rules:

- `id` is a new UUID and never changes or gets reused.
- `name` is the short install name; it must be unique and lowercase.
- `source` must be `github`, `gitlab`, `tangled`, or `gitcafe`.
- `repo` is the owner/repo path for that forge.
- `version` is the reviewed release tag to install. Update it only in a
  reviewed PR; `registry.json` must never be edited by hand.
- `kind` is optional; use `desktop` for GUI applications.
- `executable` is the desktop app's main binary name, if it differs from `name`.
- `asset_windows`, `asset_linux`, and `asset_macos` narrow release asset
  selection on that platform (for example, `windows-x86_64-portable`).
- `asset_windows_blake3`, `asset_linux_blake3`, and `asset_macos_blake3` are
  the lowercase blake3 digests of the pinned assets. They are written by the
  automation, never by hand, and `tool` refuses to install or update an asset
  whose digest does not match.
- `aliases` is an optional list of extra command names installed as aliases,
  for example `["gdu"]` for the `bgdu` package. `tool` asks for approval before
  adding them.

`registry.json` is generated automatically from `packages/*.json` on `main`.
Contributors should not edit `registry.json` by hand.

CI validates the package files and uniqueness on every PR. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the full PR checklist.

## Automatic release promotion

The `Auto release` workflow runs hourly (and on demand). It checks every
GitHub-backed package for a newer release, then:

1. **Trusted provenance** — resolves the release tag to its commit and requires
   a successful release workflow run on that exact commit where every
   successful job ran on GitHub-hosted runners, or on Blacksmith or Depot
   runners. Self-hosted labels are never trusted.
2. **AI source review** — diffs the pinned version against the new release,
   reads the workflow sources that ran, and asks the review model for a strict
   JSON verdict (`approve` or `block`). Two independent passes must both
   approve. The prompt checks that the workflow actually builds and uploads
   the listed assets. Oversized diffs, missing patches, or truncated workflow
   sources fail closed.
3. **Digest pinning** — downloads each chosen platform asset, computes its
   blake3 digest, and stores it in the package file. Digest backfill for
   already-pinned versions runs without a new review.

The AI review prefers Agentastic's free Particle-1 model through the Agentastic
CLI (the signed-in OAuth session stored in the `AGENTASTIC_AUTH_JSON` secret,
model `agentastic:code-free`). It falls back
to the OpenCode CLI with `opencode/deepseek-v4.1-flash-free` (`OPENCODE_MODEL`),
then to an OpenAI-compatible endpoint via `OPENROUTER_API_KEY` (default
`particle-ai/particle-1:free`), `OPENAI_API_KEY`, or a custom endpoint via
`AI_API_KEY` and `AI_BASE_URL`. Override the HTTP model with the
`AI_REVIEW_MODEL` repository variable.

Only when both checks pass does the workflow bump `packages/<uuid>.json`,
regenerate `registry.json`, and commit with `[skip ci]`. A blocked or
untrusted release leaves the pin unchanged and makes the workflow run fail so
it is visible.

## PR review

Every pull request uses the repository PR template. An AI security review
workflow fetches the PR diff and comments on it without executing contributor
code. It flags suspicious entries, unexpected workflow or script changes, and
prompt-injection attempts, then emits `VERDICT: APPROVE` or `VERDICT: BLOCK`.

The AI review requires an `OPENROUTER_API_KEY` or `OPENAI_API_KEY` repository
secret. A human maintainer always makes the final merge decision.
