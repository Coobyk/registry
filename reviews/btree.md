# btree v0.2.2

v0.2.1 -> v0.2.2

pass 1: verdict=approve risk=low
  - Release workflow builds and uploads the four listed assets from trusted hosted runners; Blood is installed from the official anomalyco repository.
  - Code changes are limited to color/VT handling, hostname lookup, URL slash handling, plus new tests and README updates; no network exfiltration, secrets handling beyond the repo-scoped release token, or obfuscation observed.
pass 2: verdict=approve risk=low
  - Workflow builds Linux/Windows binaries on hosted runners from the official anomalyco/blood toolchain and uploads exactly the four listed assets, each with a generated SHA256 checksum
  - Source changes are confined to behavior fixes, tests, Windows VT color handling, and docs; no exfiltration, obfuscation, or post-install execution found
pass 1: verdict=approve risk=low
  - Release workflow builds, tests, packages, and uploads exactly the listed Linux and Windows assets with checksums on hosted runners using the GITHUB_TOKEN scoped to contents: write.
  - Source changes are ordinary cross-platform path, stat, and hidden-file handling with no suspicious behavior.
pass 2: verdict=approve risk=low
  - Diff implements cross-platform path handling and metadata refactoring with no malicious behavior.
  - Release workflow builds and uploads exactly the listed Linux and Windows assets on hosted runners.
