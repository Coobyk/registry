# tool registry

Public package registry for [`tool`](https://github.com/Coobyk/tool).

`tool install <name>` resolves short names from this registry and installs the
reviewed release pinned in its package entry. New upstream releases stay
unpublished until a contributor or maintainer opens a PR that updates the pin.

Registry URL:

```text
https://raw.githubusercontent.com/Coobyk/registry/main/registry.json
```

## Adding a package

Add one file at `packages/<uuid>.json`:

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
- `asset_windows`, `asset_linux`, and `asset_macos` can narrow release asset
  selection on that platform (for example, `windows-x86_64-portable`).
- `aliases` is an optional list of extra command names installed as aliases,
  for example `["gdu"]` for the `bgdu` package. `tool` asks for approval before
  adding them.

`registry.json` is generated automatically from `packages/*.json` on `main`.
Contributors should not edit `registry.json` by hand.

CI validates the package files and uniqueness on every PR. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the full PR checklist.

## PR review

Every pull request uses the repository PR template. An AI security review
workflow fetches the PR diff and comments on it without executing contributor
code. It flags suspicious entries, unexpected workflow or script changes, and
prompt-injection attempts, then emits `VERDICT: APPROVE` or `VERDICT: BLOCK`.

The AI review requires an `OPENAI_API_KEY` repository secret. A human
maintainer always makes the final merge decision.
