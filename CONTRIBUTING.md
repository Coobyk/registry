# Contributing a package

1. Pick a new UUID and create `packages/<uuid>.json`:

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

2. Do not edit `registry.json`; CI regenerates it from `packages/*.json`.

3. Open a PR and fill out the PR template, including ownership confirmation and
   the latest release URL.

4. Wait for:
   - the registry validation check
   - the AI security review comment
   - a human maintainer review

Package versions are pinned and immutable from the client's perspective. Update
a pin only in a dedicated, reviewed PR after checking the release contents.
