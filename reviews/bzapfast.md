# bzapfast v0.0.35

v0.0.34 -> v0.0.35

pass 1: verdict=approve risk=low
  - Diff only bumps version, updates changelog, and adjusts link-status handling for paired accounts; no malicious or exfiltrating behavior.
  - Release workflow builds the listed Linux tarball and Windows zip/exe/msi on hosted runners, generates SHA256SUMS and verify-release.sh, and uploads only those artifacts; official upstream Blood installer use is acceptable.
pass 2: verdict=approve risk=low
  - Diff is a small bug fix (reconnection state handling), version bump, and changelog entry; no obfuscation, exfiltration, network, or self-update behavior
  - Release workflow builds and uploads exactly the listed assets (Windows zip/exe/msi, Linux tar.gz, SHA256SUMS, verify-release.sh) on GitHub-hosted runners
  - Toolchain install from official upstream repo at pinned version tag and actions referenced by tag are ordinary hygiene, not attacker-controlled execution

