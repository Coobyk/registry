# oblyx v0.2.10

v0.2.9 -> v0.2.10

pass 1: verdict=approve risk=low
  - Changes are ordinary Goodnotes parsing, rendering, and NTB export improvements with no network, credential access, obfuscation, or post-install execution.
  - Dependency additions are normal crates.io packages with lockfile checksums.
  - The CI workflow builds and packages the expected Linux, macOS, and Windows release assets on hosted runners and publishes the resulting dist files through GitHub Releases.
pass 2: verdict=approve risk=low
  - Changes implement Goodnotes parsing, image/attachment handling, and JPEG 2000 support with a normal dependency addition; no malicious execution, exfiltration, or obfuscation is present. The CI workflow builds and publishes the four expected release assets using trusted hosted runners.
pass 1: verdict=approve risk=low
pass 2: verdict=approve risk=low
  - Changes are ordinary Goodnotes/NTB conversion features: JPEG 2000-to-PNG decoding with a 64 MP bound, image transforms, shape/background handling, and attachment resolution; no exfiltration, obfuscation, network, or post-install code execution observed.
  - CI workflow builds the CLI and GUI on trusted hosted runners for all four listed targets and publishes matching tar.gz/zip assets via artifact upload and softprops/action-gh-release; secrets are used only by legitimate AUR and Cloudflare Pages deploy jobs.
pass 1: verdict=approve risk=low
  - Shown source changes add ordinary Goodnotes conversion, rendering, and test functionality with no networking, secret access, persistence, or execution of external payloads.
  - The workflow builds CLI and GUI binaries and uploads the four expected release archives from hosted runners.
pass 2: verdict=approve risk=low
pass 1: verdict=approve risk=low
  - Changes are ordinary page-source handling and tests with no suspicious network, credential, or execution behavior.
  - Workflow builds the four listed release assets on hosted runners and publishes only downloaded artifacts.
pass 2: verdict=approve risk=low
  - Diff contains test fixtures and integration option update only; no suspicious behavior.
  - Workflow builds exact release assets from source on hosted runners and publishes only those artifacts.

