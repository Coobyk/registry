# registry

Public package registry for [`tool`](https://github.com/Coobyk/tool). `tool` reads
`registry.json` from this repo's `main` branch.

## Workflow

- Package entries live in `packages/<uuid>.json`.
- `registry.json` is generated from `packages/*.json` by the validate workflow.
  Never hand-edit it. After pushing to `main`, confirm the regenerated file via
  the GitHub API before calling the change done.
- Changes land directly on `main`. Do not leave a PR open waiting for a
  maintainer to merge it; once validation passes, merge it or push to `main`.
- Keep the schema, validation rules, and client behavior in sync with
  [`Coobyk/tool`](https://github.com/Coobyk/tool). Check the `tool` source
  (`model.blood`, `main.blood`, `install.blood`, `store.blood`) when changing
  fields or validation so the registry matches what the client actually parses.
- Run Blood commands (`blood run -- build-registry --validate-only`, etc.)
  inside a Heaven sandbox with `hvn`, per the global AGENTS.md rules.

## Package entries

- Every package gets a new UUID (`id`) that is never reused.
- `name` is the lowercase install name and must be unique.
- `source` is one of `github`, `gitlab`, `tangled`, `gitcafe`.
- `repo` is `owner/repo` for that forge.
- `version` is the published release tag to pin, not an unpublished version.
- `kind: "desktop"` marks GUI apps so `tool install` creates `.desktop` /
  Start Menu launchers; set `executable` when the main binary differs from the
  package name.
- `asset_linux`, `asset_windows`, and `asset_macos` narrow release asset
  selection; the matching `asset_*_blake3` fields hold blake3 digests of the
  exact assets.
- To remove a package, delete its `packages/<uuid>.json`. Installed copies stay
  on users' machines until they run `tool remove <name>`.
- A package needs a published release before it can be pinned; the latest
  release is promoted by the auto-release workflow.

## Automation

- `validate.yml` validates package files and regenerates `registry.json` on
  `main`.
- `submit.yml` adds new packages via repository dispatch.
- `auto-release.yml` promotes newer releases and pins digests.
- `ai-review.yml` reviews pull requests.
