# tool v0.1.47

v0.1.46 -> v0.1.47

pass 1: verdict=approve risk=low
  - Source changes add review-status polling, registry refresh, and download progress without introducing malicious behavior or exfiltration.
  - Token use is limited to source-authorized hosts, and release downloads still verify digests before installation.
  - Release workflow builds on hosted runners and publishes exactly the four declared release assets with checksums.
pass 2: verdict=approve risk=low

