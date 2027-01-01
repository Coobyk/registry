# bloodymagick v0.2.0

v0.1.0 -> v0.2.0

pass 1: verdict=approve risk=low
pass 2: verdict=approve risk=low
  - Release workflow changes only add maintainer-gated manual dispatch support; tag input is passed through env vars and quoted safely.
  - Build and release jobs use trusted hosted runners and publish exactly the expected Linux x86_64 binary artifact.
  - Source diff only bumps package and CLI version strings from 0.1.0 to 0.2.0.

