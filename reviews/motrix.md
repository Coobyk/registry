# motrix v0.1.2

v0.1.0 -> v0.1.2

pass 1: verdict=approve risk=low
  - Workflow diff only adds official LLVM clang-19 toolchain, GUI dev packages, and wgpu-native from the official gfx-rs GitHub release, which are legitimate build dependencies for the GUI binary.
  - The wgpu-cc compiler wrapper merely sets the WGPU define and rpath; libwgpu_native.so is copied into the packaged tarball, and the workflow builds and uploads exactly the two listed release assets with a generated sha256.
  - No secrets exfiltration, untrusted code execution, or unexpected network destinations introduced in this portion.
pass 2: verdict=approve risk=low
  - Adds official LLVM apt-key/repo and clang-19, plus official gfx-rs wgpu-native release download and a local clang wrapper for the GUI build
  - Downloaded toolchains/binaries lack checksum pinning, but all come from official upstream sources (apt.llvm.org, github.com/gfx-rs/wgpu-native) and are used only at build time
  - Packaging includes libwgpu_native.so in the tarball and still produces and uploads exactly motrix-linux-x86_64.tar.gz and its .sha256 on hosted ubuntu-24.04 runners
  - No secret exposure, no attacker-controlled code execution, no telemetry or unexpected exfiltration

