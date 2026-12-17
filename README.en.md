# Shio Kernel for Redmi Turbo 3 / POCO F6 (peridot)

**Redmi Turbo 3 / POCO F6 (peridot) · OS4 · Linux 6.1.157 · SukiSU-Nova + SUSFS**

Personal self-compiled kernel, unofficial. Tested on the peridot OS4.0.3.0.XNPCNXM port.

Built from ACK `android14-6.1` @ `14047afecd8b` (6.1.157), the official OS4.0.3 stock config, SukiSU-Nova builtin `4bec532`, SUSFS v2.3.0, and Droidspaces settings. No KPM.

Release tag: `Shio-20261217-ack-full-6.1.157`

Releases: <https://github.com/sakanamaru/Shio-Kernel-Peridot/releases>

The release ships `SHA256SUMS.txt`, `PROVENANCE.txt` and `SOURCE-OFFER.txt`; unsigned builds are explicitly marked `UNSIGNED`.

See `README.md` for flashing/rollback notes. Back up boot/init_boot/vendor_boot to a PC before flashing; unsigned boot may fail AVB/Play Integrity. Do not relock the bootloader.

Credits: Linux/ACK, SukiSU-Nova, SUSFS, Droidspaces, AnyKernel3; the build/packaging scaffolding was inspired by the earlier Flavenz-Kernel-Peridot work, but the 6.1.157 kernel source/config is not from the old Flavenz kernel.

GPL-2.0; exact source locations are in the release's `SOURCE-OFFER.txt` and `PROVENANCE.txt`.
