# tool v0.1.48

v0.1.47 -> v0.1.48

pass 1: verdict=approve risk=low
  - Diff is limited to version bumps and tracking/displaying a new 'blocked' review state; no network, secret, or execution changes.
  - Release workflow builds on hosted ubuntu/windows runners and publishes exactly the four listed assets with checksums via GH token scoped to release publishing.
pass 2: verdict=approve risk=low
  - Version bump and review-status handling changes are benign and introduce no execution, network, credential, or packaging behavior.
  - Release workflow builds the Linux and Windows assets on hosted runners, verifies the downloaded Blood toolchain checksum, and publishes exactly the listed asset files.

