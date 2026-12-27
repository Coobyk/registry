# tool v0.1.40

v0.1.39 -> v0.1.40

pass 1: verdict=approve risk=low
  - Diff is limited to version bumps in package.blood/main.blood and a CRLF normalization when writing a prompt frame
  - Release workflow builds and publishes exactly the four listed assets from trusted hosted runners, and the Windows toolchain is checksum-verified from the official upstream repo
pass 2: verdict=approve risk=low
  - Workflow builds and publishes exactly the four listed release assets on hosted runners; source diff is limited to version bumps and a terminal line-ending change.

