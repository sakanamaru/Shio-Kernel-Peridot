# Contributing to Shio Kernel

Thank you for your interest in Shio Kernel.

Shio Kernel is a personal, unofficial, self-compiled GKI kernel for the
Redmi Turbo 3 / POCO F6 (`peridot`). Bug reports, documentation fixes, build
reproducibility improvements, and carefully tested pull requests are welcome.

## Project scope

This repository contains:

- GitHub Actions build and release orchestration;
- pinned build inputs (`configs/pins.env`);
- the peridot stock kernel config used for the current build;
- vendored SUSFS files and patches, with local correctness fixes;
- AnyKernel3 packaging;
- documentation and provenance tooling.

The Linux kernel source itself comes from the Android Common Kernel. SukiSU-Nova,
SUSFS, Droidspaces, and AnyKernel3 remain separate upstream projects. This
repository does not accept large third-party kernel trees or prebuilt binaries.

## Before opening an issue or pull request

GitHub Issues are currently disabled for this personal repository. Use the
following paths instead:

- **Bug report / reproduction:** open a draft pull request with the details, or
  contact the maintainer through their GitHub profile. Do not include secrets,
  IMEI, serial numbers, account details, or personal screenshots.
- **Security vulnerability:** follow [`SECURITY.md`](SECURITY.md). Never disclose
  exploit details publicly.
- **Conduct incident:** follow [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

Useful details for a bug report:

- device model and codename (`peridot`);
- ROM build number and security patch;
- exact release tag and `uname -a` output;
- the exact Image SHA256 from `PROVENANCE.txt`, if available;
- whether boot was temporary (`fastboot boot`) or permanent;
- a minimal reproduction and redacted logs.

## Pull requests

1. Branch from `main` and keep each pull request focused on one logical change.
2. Describe both **what** changed and **why**.
3. Do not add unreviewed binaries, signing keys, credentials, or personal data.
4. Keep the change reproducible:
   - pin any new external source by full commit and SHA256;
   - add the expected hash to `configs/pins.env`;
   - keep patch application exact (`git apply --check` must pass);
   - update `SUSFS_*` hashes when changing vendored SUSFS files or patches.
5. Test what can be tested before opening the pull request:
   - validate the workflow YAML;
   - run `bash -n` on changed shell scripts/run blocks;
   - run the relevant build or explain why it could not be run.
6. If you change a tested binary, include the exact Image SHA256 and the
   device/ROM test conditions. Do not claim a boot test for a different hash.
7. Keep the Chinese and English README files in sync when documentation changes.
8. Do not rewrite the canonical GPL-2.0 text in `LICENSE`.

CI is dispatch-only. A maintainer dispatches verification builds and publishes
releases after review. Opening a pull request does not guarantee a build,
a boot test, or a release.

## Licensing

By contributing, you agree that your original contributions are provided under
GPL-2.0. Upstream components keep their own licenses and credits:

- Android Common Kernel: GPL-2.0;
- SukiSU-Nova: kernel components GPL-2.0-only; other parts GPL-3.0-or-later;
- SUSFS, Droidspaces, AnyKernel3: see their upstream repositories.

## Review and conduct

Be respectful and constructive. Harassment, personal attacks, doxxing, and
deliberate disruption are not acceptable. See
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
