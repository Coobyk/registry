# blotrix v0.1.4

v0.1.2 -> v0.1.4

pass 1: verdict=approve risk=low
  - Changes are a consistent motrix-to-blotrix rename plus CI matrix expansion and macOS/Windows release packaging/upload jobs. Release assets are built from pinned Blood toolchain and uploaded with checksums; no malicious logic or secret exfiltration observed in this diff portion.
pass 2: verdict=approve risk=low
  - Changes are consistent rebranding from Motrix to Blotrix across workflows, package metadata, README, and CLI sources.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets with checksums on trusted hosted runners; no secret exfiltration or malicious execution observed.
pass 1: verdict=approve risk=low
  - Shown diff is a namespace/branding rename from motrix to blotrix with a version bump; no malicious or suspicious behavior.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets with checksums on hosted runners; toolchain and wgpu-native downloads come from official upstream sources.
pass 2: verdict=approve risk=low
  - Shown diff is a rename refactor from motrix to blotrix plus a version bump; no malicious or suspicious behavior.
  - Release workflow builds the expected Linux, Windows, and macOS packages on hosted runners and uploads only the listed asset names with checksums; no secret leakage or untrusted code execution.
pass 1: verdict=approve risk=low
  - Diff is an ordinary rename from motrix to blotrix namespaces, environment variables, and paths, plus a normal engine initialization call; no suspicious behavior observed in this portion.
pass 2: verdict=approve risk=low
  - Changes shown are a consistent motrix-to-blotrix rename plus an ensure_engine call, with no obfuscation, exfiltration, or unexpected execution.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets on hosted runners using official upstream tooling and scoped GITHUB_TOKEN permissions.
pass 1: verdict=approve risk=low
  - Changes are limited to renaming motrix namespaces to blotrix, adding unit tests, bumping package version, and adding standard Windows system libraries.
  - Release workflow builds and uploads the expected Linux, macOS, and Windows assets on hosted runners without obvious secret exfiltration or untrusted code execution.
pass 2: verdict=approve risk=low
  - Shown diff is a consistent motrix→blotrix namespace/package rename with tests and standard Windows FFI link libraries; no malicious execution, exfiltration, or obfuscation introduced.
  - Release workflow builds the binaries on GitHub-hosted runners and uploads the listed Linux, macOS, and Windows assets with SHA-256 checksums; toolchain/download sources are official and unpinned checksums are ordinary supply-chain hygiene.
pass 1: verdict=approve risk=low
  - Changes are limited to a namespace rebrand (motrix to blotrix) and ordinary desktop integration (autostart, URI handler, theme detection); no malicious behavior found.
pass 2: verdict=approve risk=low
pass 1: verdict=approve risk=low
  - Shown diff only renames motrix.core references to blotrix.core and bumps the package version; no malicious behavior detected.
pass 2: verdict=approve risk=low
  - Source changes are namespace renames from motrix.core to blotrix.core plus a version export, with no new malicious behavior.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets on hosted runners using standard upstream tooling; no secrets are exposed or unexpected files uploaded.
pass 1: verdict=approve risk=low
  - Shown diff is a mechanical rename from motrix to blotrix namespaces, paths, and user agent strings with no new execution, network, or exfiltration behavior.
  - Release workflow builds all listed Linux, macOS, and Windows assets on hosted runners and uploads them with checksums to the matching release tag.
pass 2: verdict=approve risk=low
  - Shown changes are consistent namespace/path/user-agent renames from motrix to blotrix with no suspicious behavior.
pass 1: verdict=approve risk=low
  - Changes shown are a consistent motrix-to-blotrix namespace/binary/environment-variable rename with no new execution, network, or exfiltration behavior.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets with hosted runners and scoped release tokens.
pass 2: verdict=approve risk=low
  - The shown diff is a consistent motrix-to-blotrix rename with no new network, credential, or execution behavior.
  - The release workflow builds and uploads the listed Linux, macOS, and Windows archives and checksums on hosted runners using official upstream toolchains.
pass 1: verdict=approve risk=low
  - Changes shown are a namespace rename, version bump, and routine release workflow updates with no malicious behavior or secret leakage observed.
pass 2: verdict=approve risk=low
  - Diff is a mechanical namespace rename (motrix.core -> blotrix.core) plus a version bump to 0.1.4 and a benign task status/updatedAt reset on retry; no malicious behavior shown.
  - Release workflow builds and uploads the expected Linux, macOS, and Windows assets on hosted runners using official toolchains; no secret exfiltration or untrusted code execution observed.
pass 1: verdict=approve risk=low
  - Diff shown is a benign namespace rename from motrix to blotrix, new unit tests, and a new blotrix-server package stub; no malicious behavior or exfiltration identified.
  - Release workflow builds binaries on hosted runners and uploads exactly the listed Linux, macOS, and Windows archives with matching SHA-256 files using the scoped GitHub token.
  - Toolchain and wgpu-native are fetched from their official upstream sources; no untrusted code execution or secret leakage observed.
pass 2: verdict=approve risk=low
  - Changes are namespace renames from motrix to blotrix, added unit tests, and package metadata; no malicious or unexpected behavior.
pass 1: verdict=approve risk=low
  - Diff is a mechanical motrix-to-blotrix namespace rename with a version bump; no new behavior or payloads.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets from hosted runners using pinned upstream toolchains and normal release credentials.
pass 2: verdict=approve risk=low
  - Shown diff is a routine motrix-to-blotrix module rename and VERSION bump to 0.1.4; no new behavior, payloads, or exfiltration.
  - Release workflow builds and uploads the expected archives and checksums on hosted runners without leaking secrets or executing attacker-controlled code.
pass 1: verdict=approve risk=low
pass 2: verdict=approve risk=low
pass 1: verdict=approve risk=low
  - Shown diff contains only namespace/file renames, UI state additions, and a new view rendering module; no network, exec, exfiltration, or obfuscated behavior.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets plus checksums on hosted runners using official toolchain installers.
pass 2: verdict=approve risk=low
  - Reviewed diff is a benign motrix-to-blotrix rename plus UI features; no exfiltration, obfuscation, or code-execution changes observed.
  - Release workflow builds on hosted runners and uploads the expected Linux, macOS, and Windows assets with SHA-256 checksums; no secret leakage or untrusted-code execution identified.
pass 1: verdict=approve risk=low
pass 2: verdict=approve risk=low
  - Diff is limited to benign UI rendering and test renames; the release workflow builds binaries from source and uploads the listed assets with checksums.
pass 1: verdict=approve risk=low
  - Release workflow builds and uploads the expected Linux, Windows, and macOS archives with SHA-256 checksums on GitHub-hosted runners without secret exfiltration or attacker-controlled code execution.
  - Shown diff consists of benign test updates, motrix-to-blotrix renames, and removal of deprecated motrix packages, with no malicious or obfuscated behavior.
pass 2: verdict=approve risk=low
  - Diff contains motrix→blotrix renames and added UI/settings tests, with no networking, credential access, or obfuscated code
  - Release workflow runs on hosted runners, builds project binaries, and uploads only the expected linux/windows/macos assets and checksums
pass 1: verdict=approve risk=low
  - Shown diff only removes tests, a server stub package, and a UI view file; no malicious or exfiltration behavior is present.
  - Release workflow builds and uploads the listed Linux, macOS, and Windows assets with SHA-256 checksums on hosted runners.
pass 2: verdict=approve risk=low
  - Shown diff only removes legacy motrix test, server, and UI files with no malicious behavior.
  - Release workflow builds and uploads the expected release assets on hosted runners without evident secret leakage or untrusted code execution.
pass 1: verdict=approve risk=low
  - Changes are limited to the Motrix-to-Blotrix rename, version bump to 0.1.4, and packaging/test path updates; no malicious behavior or secret exfiltration found.
  - Release workflow builds the binaries on hosted runners and uploads the expected Linux, macOS, and Windows assets with checksums using only the scoped GitHub token.
pass 2: verdict=approve risk=low
  - Changes are a consistent Motrix-to-Blotrix rename across workspace, packaging, and build scripts, plus a local bind-address systemd service; no malicious behavior or secret exposure is present.
pass 1: verdict=approve risk=low
  - Test script only renames motrix references to blotrix; no security-relevant behavior change.
pass 2: verdict=approve risk=low
  - Diff is a mechanical rename of the CLI binary from motrix to blotrix in integration tests; no logic, network, or credential changes.
  - Release workflow builds the listed binaries on hosted runners and uploads the expected archives with checksums; no untrusted code execution or secret exfiltration observed.

