# bloodmca v0.2.1

v0.2.0 -> v0.2.1

pass 1: verdict=approve risk=low
  - Diff only embeds localization strings, refactors language parsing, bumps version metadata, and changes no-argument CLI exit status; no executable or exfiltration behavior is introduced.
pass 2: verdict=approve risk=low
  - Diff only bumps versions, embeds localization strings, and changes help exit status; no malicious or exfiltration behavior.
  - Release workflow builds the two binaries on hosted runners and publishes exactly the listed v0.2.1 assets.

