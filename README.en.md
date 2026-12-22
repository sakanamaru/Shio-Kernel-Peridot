<div align="center">

# Shio Kernel

**for Redmi Turbo 3 / POCO F6 (peridot)**

**OS4 · Linux 6.1.157 · SukiSU-Nova + SUSFS · KPM 0.14.0**

[Download KPM C2](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/download/Shio-20261222-kpm-c2-6.1.157/Peridot-Kernel-ACK-SukiSU-Nova-KPM-C2-6.1.157-20261222.zip) · [Release notes](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261222-kpm-c2-6.1.157) · [Previous release without KPM](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261218-ack-full-6.1.157-g82d904c-r28)

[![License](https://img.shields.io/badge/License-GPL--2.0-blue.svg)](LICENSE)
[![Kernel](https://img.shields.io/badge/Kernel-6.1.157-0b7285.svg)](https://android.googlesource.com/kernel/common)
[![Root](https://img.shields.io/badge/Root-SukiSU--Nova-6f42c1.svg)](https://github.com/SukiSU-Nova/SukiSU-Nova)
[![Releases](https://img.shields.io/github/v/release/sakanamaru/Shio-Kernel-Peridot?label=Release)](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases)

Personal, self-compiled custom kernel. Unofficial.

[简体中文](README.md) | **English**

</div>

---

## Overview

Shio Kernel is a self-compiled Android GKI kernel for the **Redmi Turbo 3 / POCO F6 (`peridot`)**, based on the Linux **6.1.157** kernel from the official **OS4.0.3.0.XNPCNXM** package.

It is built from the Android Common Kernel using the official OS4.0.3 stock kernel config, and integrates **SukiSU-Nova builtin** and **SUSFS**, while keeping the **Droidspaces** kABI-safe configuration for peridot.

## Disclaimer

> This is a self-compiled custom build, **not an official kernel**.
> Personal, unofficial, provided **AS-IS**, without warranty of any kind.
> Flashing, unlocking the bootloader, and rooting carry risk, including bricking, data loss, and account/bank/payment/game risk-control consequences.
> Back up your device and make sure you can roll back before flashing. You use this project at your own risk.

## Features

- **ACK 6.1.157**: `android14-6.1` @ `14047afecd8b`
- **SukiSU-Nova builtin**: `4bec532`, UAPI 6
- **SUSFS v2.3.0**: path/mount/map hiding, uname/cmdline spoofing, open redirect, and our local inode exact-match and readlink return-value fixes
- **Droidspaces configuration**: MACVLAN, IPv6 NAT, USER_NS, SYSVIPC and other kABI-safe options
- **Traceable build**: fixed input commits and SHA256 hashes; CI generates `PROVENANCE.txt`
- **GPL compliance**: the zip and release include `LICENSE`, `PROVENANCE.txt`, and `SOURCE-OFFER.txt`

The December 22 C2 release includes KPM. The default CI build keeps KPM off. Enable `kpm_experiment` to build comparison Images.

## Version

| Item | Value |
|---|---|
| Device | Redmi Turbo 3 / POCO F6 (`peridot`) |
| Android | 17 / SDK 37 |
| Tested ROM | OS4.0.3.0.XNPCNXM |
| Kernel | ACK 6.1.157 |
| Root | SukiSU-Nova builtin `4bec532` (UAPI 6) |
| SUSFS | v2.3.0 with local correctness fixes |
| KPM | 0.14.0 · C2 |
| Release | [`Shio-20261222-kpm-c2-6.1.157`](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261222-kpm-c2-6.1.157) |

## Download and verification

Extract `Image` from the C2 ZIP for the boot repack procedure below. Both the original failed build and C2 display `639c35c` in `uname`. Verify the extracted Image by SHA-256.

```text
d55a5244b6afb93835522432e95bec9313fb6cb6701f2c19b35b602555bc1800
```

Each published release includes:

| File | Purpose |
|---|---|
| `Peridot-Kernel-ACK-SukiSU-Nova-*.zip` | AnyKernel3 package (kernel + license + provenance) |
| `SHA256SUMS.txt` | SHA256 of all assets |
| `PROVENANCE.txt` | Exact commits, input hashes, Image hash, CI run |
| `SOURCE-OFFER.txt` | GPL-2.0 corresponding-source offer |
| `SIGNING.txt` | Signing status |

Verify:

```bash
sha256sum -c SHA256SUMS.txt
```

When no maintainer GPG key is configured, the release is explicitly marked `UNSIGNED` and never pretends to be signed. `SHA256SUMS.txt` proves transport integrity only, not authorship.

## Compatibility

- **Tested**: Redmi Turbo 3 / peridot, OS4.0.3.0.XNPCNXM, boot_a.
- **Theoretical**: official or ported builds of the same device and the same kernel base (Linux 6.1.157 / OS4.0.3 family) may work.
- **Untested**: other ROMs, other Android versions, and other devices. Test at your own risk.
- Before flashing, make sure the stock `boot.img` of your current ROM matches the kernel version.

## Flashing

> The current peridot OS4 environment has no usable TWRP / OrangeFox / NEBULA.
> Releases from this project **do not attach a boot image**. You must repack the kernel with the stock boot of your current ROM.

Recommended flow:

1. **Back up to a computer**, not only to `/sdcard`. Detect the active slot first and back up the actual A/B slot:

   ```bash
   SLOT=$(adb shell getprop ro.boot.slot_suffix | tr -d '\r\n')
   [ -n "$SLOT" ] || { echo "Cannot detect active slot, stopping"; exit 1; }
   echo "Active slot: ${SLOT}"

   for part in boot init_boot vendor_boot; do
     adb shell su -c "dd if=/dev/block/by-name/${part}${SLOT} of=/sdcard/${part}${SLOT}.img bs=4M"
     adb pull "/sdcard/${part}${SLOT}.img" "./${part}${SLOT}.img"
   done
   ```

   The filenames automatically include the actual slot suffix (for example `boot_b.img`). Never treat an A-slot backup as a B-slot backup.

2. Use `magiskboot` with the stock boot of your current ROM as the base, replace its `Image` with this kernel's `Image`, and repack. The header/AVB must come from the **stock boot of the current ROM**.

3. Test temporarily first, without writing any partition:

   ```bash
   fastboot boot boot_shio.img
   ```

4. After confirming boot, root, Wi-Fi, camera, charging, and vendor modules all work, permanently write the boot partition of the **current active slot**. Do not write to the wrong slot or use a stock boot that does not match the current ROM.

5. Roll back using the active-slot backup from step 1 (the `${SLOT}` below is still the detected `_a` / `_b`):

   ```bash
   fastboot flash "boot${SLOT}" "./boot${SLOT}.img"
   ```

`fastboot flash boot` writes the current active slot; rollback must write back the stock boot that matches the original ROM. `fastboot boot` is only a temporary boot, not a rollback. On A/B devices you can confirm the slot again with `fastboot getvar current-slot`, but always trust the backup for the actual active slot.

### Notes

- The boot image is unsigned and has no complete AVB footer.
- With an unlocked bootloader, verified boot shows orange; Play Integrity, banking, payment, and some games may reject the device.
- Do not relock the bootloader unless you have restored a completely official signed system.
- If you previously rooted via LKM, restore the stock `init_boot` first.
- `dm-verity` / Play Integrity may not pass after flashing. This is a consequence of unlocking and using a custom kernel, not a kernel bug.

## Verification

```bash
adb shell uname -a
adb shell su -c 'zcat /proc/config.gz' | grep -E '^CONFIG_(LOCALVERSION|KSU|KSU_SUSFS|KPM)='
adb shell su -c 'ksud --version'
adb shell su -c '/data/adb/ksud kpm version'
adb shell su -c '/data/adb/ksud kpm num'
adb shell su -c 'lsmod | wc -l'
adb shell getenforce
```

Expected:

```text
6.1.157-shio-...-g14047afecd8b-...
CONFIG_KSU=y
CONFIG_KSU_SUSFS=y
CONFIG_KPM=y
Enforcing
```

On C2 the loader reports `3584` (0.14.0). A count of `0` is expected with no modules loaded.

## Build and provenance

- Source: ACK `android14-6.1` @ `14047afecd8bfcb7685edf2d88bb65bbffa31f25` (6.1.157)
- Config: `configs/peridot_6.1.157_stock.config`, captured from the official OS4.0.3 `/proc/config.gz`
- SukiSU-Nova: `4bec532` builtin
- SUSFS: v2.3.0, patch rebased to 6.1.157, with local inode exact-match / readlink fixes
- Droidspaces kABI patch: `cea978d5...`
- All input commits and SHA256 hashes are pinned in [`configs/pins.env`](configs/pins.env)
- GitHub Actions workflow: `.github/workflows/build-droidspaces.yml`

Release policy:

- Public releases are created as drafts by default;
- CI never deletes or recreates tags;
- Build inputs never use floating branches;
- Published assets include provenance and the GPL source offer.

## Known limitations

- **Experimental KPM**: The original `639c35c` KPM artifact caused an FPAC panic in
  `tcp_init_sock`. Do not boot it directly. The locally corrected C2 Image with
  the original PAC instructions restored booted both temporarily and after flashing
  `boot_a` on peridot OS4.0.3.0.XNPCNXM. Partition readback matched the repacked
  image. Root, enforcing SELinux, netd and KPM 0.14.0 loader queries passed
  with zero modules. See the Chinese README for the tested
  hash. New builds and third-party modules require separate validation.
- **SUSFS cannot hide the root manager package name**; banks, games, and anti-cheat systems have their own risk controls.
- **Play Integrity fails**: see "Flashing → Notes".
- **vendor/ODM remains an Android 14 base**: this is the state of the ROM, not something the kernel provides.
- **MIUI Settings "Kernel version"**: with Neutron clang, the original LLD version string has multiple parenthesis groups and MIUI's regex cannot parse it. Current Shio builds normalize the LLD version to `Neutron LLD 23.0.0`, and `/proc/version` was verified to match the Settings regex on the test device.

## Credits

- **Linux / Android Common Kernel**: kernel base
- **SukiSU-Nova**: <https://github.com/SukiSU-Nova/SukiSU-Nova>
- **SUSFS**: <https://github.com/ShirkNeko/susfs4ksu>
- **Droidspaces**: <https://github.com/ravindu644/Droidspaces-OSS>
- **AnyKernel3**: <https://github.com/osm0sis/AnyKernel3>
- Build workflow and packaging scaffolding were inspired by the earlier **Flavenz-Kernel-Peridot / ZxAlif-ID** work. Current 6.1.157 kernel sources, config, and patches are documented in `PROVENANCE.txt` and do not use the old Flavenz kernel source.

## Community and project documents

- [Contributing](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [License](LICENSE)

## License

GPL-2.0. Kernel and related sources follow their respective licenses; `AnyKernel3` retains its original license and credits.
