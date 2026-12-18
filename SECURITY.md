# Security Policy

## Supported versions

This is a personal, non-commercial project maintained on a best-effort basis.

Only the **latest published release** on the
[Releases page](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases)
is supported. Older releases are kept for history and receive no updates.
The `main` branch is supported at the maintainer's discretion.

## Reporting a vulnerability

**Please report security issues privately.** Do not open a public issue or pull
request containing exploit details.

Use GitHub's private vulnerability reporting:

1. Open the repository's **Security** tab.
2. Select **Report a vulnerability** (or open the private advisory form at
   <https://github.com/sakanamaru/Shio-Kernel-Peridot/security/advisories/new>).
3. Include:
   - affected release tag and, if known, the Image SHA256;
   - device/ROM build, root mode, and whether the kernel is built-in;
   - a clear description of impact and reproduction steps;
   - whether the issue is in this repository's integration, or in an upstream
     project.

Reports are reviewed privately on a best-effort basis. This is a personal
project: there is no bounty, no SLA, and no guarantee of a fix or coordinated
disclosure timeline.

## Scope

In scope for this repository:

- the build and release workflows under `.github/workflows/`;
- `configs/pins.env` and the peridot stock kernel config;
- vendored SUSFS files and local patches, including our local correctness fixes;
- AnyKernel3 packaging and release verification scripts;
- provenance, checksum, and source-offer handling.

Out of scope for this repository (report to the relevant upstream project):

- Android Common Kernel / Linux vulnerabilities not caused by our changes;
- SukiSU-Nova userspace/manager and kernel vulnerabilities;
- SUSFS, Droidspaces, AnyKernel3, and other upstream components;
- issues that require an unlocked bootloader, root, or a custom kernel to be
  exploited and are expected consequences of those choices;
- Play Integrity, banking, payment, or game/anti-cheat verdicts.

If an upstream issue affects how Shio integrates or builds a component, tell us
privately so we can update the pinned input or disable the affected feature.

## Release and flashing security

- Releases are explicitly marked `SIGNED` or `UNSIGNED` in `SIGNING.txt`.
  Without a configured maintainer GPG key, releases are **UNSIGNED**.
- `SHA256SUMS.txt` proves transport integrity only; it is not authorship proof.
- Check `PROVENANCE.txt` for the exact source commits, input hashes, Image hash,
  and workflow run.
- Boot images produced from these kernels are unsigned and do not carry a valid
  OEM AVB footer. Do not relock the bootloader with a custom boot image.
- Back up the active `boot`, `init_boot`, and `vendor_boot` partitions to a PC
  before flashing.
- The workflows pin external inputs and apply patches with exact `git apply`;
  the build job runs with read-only repository permissions.

## Dependency and workflow security

- Do not commit signing keys, tokens, personal data, or private logs.
- Redact IMEI, serial numbers, account information, and network details from
  public logs and screenshots.
- Report exposed credentials immediately through private vulnerability reporting.

Thank you for helping keep Shio Kernel and its users safe.
