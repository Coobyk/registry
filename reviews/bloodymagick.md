# bloodymagick v0.2.1

v0.2.0 -> v0.2.1

pass 1: verdict=approve risk=low
  - Static dependencies are fetched from pinned official upstream sources and linked into the release binary; no malicious code, exfiltration, or unexpected uploads found.
  - Release workflow builds bin/bloodymagick on a hosted Ubuntu runner and publishes it as bloodymagick-v0.2.1-linux-x86_64, matching the listed release asset.
pass 2: verdict=approve risk=low
  - Release workflow builds the expected binary and publishes it as bloodymagick-v0.2.1-linux-x86_64; changes add static dependency bundling and version updates only.

