# mca-selector-rs v0.3.1

v0.3.0 -> v0.3.1

pass 1: verdict=approve risk=low
  - Diff removes the GitHub nightly self-updater (network fetch and executable replacement/restart logic) and its ureq/sha2 dependencies, reducing post-install code execution risk.
  - Workflow builds the pinned release on hosted runners and uploads the exact listed assets, generating latest.json with checksums; deployment/AUR jobs only run on main with standard secrets handling.
pass 2: verdict=approve risk=low
  - Changes only bump the crate versions, update the lockfile, and remove the GitHub self-updater and its dependencies; no new network, credential, or execution behavior is introduced.

