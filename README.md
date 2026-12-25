# tool registry

Public package registry for [`tool`](https://github.com/Coobyk/tool).

`tool install <name>` resolves short names from this file, then fetches the
actual release live from the package's forge. Versions are never stored here.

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
  "description": "What it does"
}
```

Rules:

- `id` is a new UUID and never changes or gets reused.
- `name` is the short install name; it must be unique and lowercase.
- `source` must be `github`, `gitlab`, `tangled`, or `gitcafe`.
- `repo` is the owner/repo path for that forge.
- Do not put versions here. The forge is always queried live.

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
