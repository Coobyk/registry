# tool v0.1.45

v0.1.44 -> v0.1.45

pass 1: verdict=approve risk=low
  - Release workflow builds and uploads exactly the four listed assets from a trusted hosted runner; Windows toolchain download is checksum-verified from the official upstream repo.
  - New request_review feature phones home to the vendor's own endpoint (tool.coobyk.com) with only the package name; no secrets, credentials, or filesystem data are exfiltrated.
  - Worker /registry/review endpoint validates package names and dispatches a registry-repo workflow; unauthenticated access is an abuse/rate-limit concern but not attacker-controlled code execution in this package.
  - Behavior change: installs/updates are skipped when a newer release than the pin exists, pending review; functional policy change, not malicious.
pass 2: verdict=approve risk=low
  - New feature adds a review-request call to the project's own endpoint (tool.coobyk.com/registry/review), sending only the package name; no credentials, tokens, or filesystem data are exfiltrated.
  - Behavior change: update/install paths now skip packages with newer releases and request a review instead; this is a functional gate, not code execution or a backdoor.
  - Worker endpoint validates package names with a strict regex, uses the server-side GITHUB_TOKEN only for GitHub API calls, and does not expose it in responses.
  - Release workflow builds and publishes exactly the four listed assets on trusted hosted runners, with checksum verification for the Windows toolchain download.

