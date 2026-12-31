# tool v0.1.44

v0.1.43 -> v0.1.44

pass 1: verdict=approve risk=low
  - Version bump to 0.1.44 only; no executable code changes in the shown diff apart from updated version constants.
  - Release workflow builds Linux and Windows assets on hosted runners, verifies the Blood Windows archive checksum, uploads only expected artifacts, and publishes only the four listed release files.
pass 2: verdict=approve risk=low
  - Changes are limited to the version bump and AGENTS.md documentation.
  - Release workflow builds the exact listed Linux and Windows assets on GitHub-hosted runners and uploads only those four files to the release.

