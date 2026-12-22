<div align="center">

# Shio Kernel

**for Redmi Turbo 3 / POCO F6 (peridot)**

**OS4 · Linux 6.1.157 · SukiSU-Nova + SUSFS · KPM 0.14.0**

[下载 KPM C2](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/download/Shio-20261222-kpm-c2-6.1.157/Peridot-Kernel-ACK-SukiSU-Nova-KPM-C2-6.1.157-20261222.zip) · [发布说明](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261222-kpm-c2-6.1.157) · [上一版（无 KPM）](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261218-ack-full-6.1.157-g82d904c-r28)

[![License](https://img.shields.io/badge/License-GPL--2.0-blue.svg)](LICENSE)
[![Kernel](https://img.shields.io/badge/Kernel-6.1.157-0b7285.svg)](https://android.googlesource.com/kernel/common)
[![Root](https://img.shields.io/badge/Root-SukiSU--Nova-6f42c1.svg)](https://github.com/SukiSU-Nova/SukiSU-Nova)
[![Releases](https://img.shields.io/github/v/release/sakanamaru/Shio-Kernel-Peridot?label=Release)](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases)

个人自编译定制内核，非官方。

[简体中文](README.md) | [English](README.en.md)

</div>

---

## 简介

Shio Kernel 是为 **Redmi Turbo 3 / POCO F6（peridot）** 编译的 Android GKI 内核，当前基线为官方 **OS4.0.3.0.XNPCNXM** 的 Linux **6.1.157**。

它基于 Android Common Kernel 源码，使用官方 OS4.0.3 stock kernel config，集成 **SukiSU-Nova builtin** 和 **SUSFS**，并保留适用于 peridot 的 **Droidspaces** kABI-safe 配置。

## Disclaimer
> 这是“自编译定制构建”
> 个人、非官方、AS-IS，无任何担保。  
> 刷机、解锁 bootloader、root 均有风险，可能导致变砖、数据丢失、账号或银行/支付/游戏风控。  
> 刷机前务必自行备份并确认能回滚；使用本项目的后果由使用者自负。

## 特性

- **ACK 6.1.157**：`android14-6.1` @ `14047afecd8b`
- **SukiSU-Nova builtin**：`4bec532`，UAPI 6
- **SUSFS v2.3.0**：隐藏路径 / 挂载 / 映射、uname / cmdline spoof、open redirect 等；含本仓库的 inode 精确匹配与 readlink 返回值修复
- **Droidspaces 配置**：MACVLAN、IPv6 NAT、USER_NS、SYSVIPC 等 kABI-safe 选项
- **可追溯构建**：输入 commit + sha256 固定，CI 生成 `PROVENANCE.txt`
- **GPL 合规**：zip 与 release 包含 `LICENSE`、`PROVENANCE.txt`、`SOURCE-OFFER.txt`

12 月 22 日发布的 C2 包已集成 KPM。自行构建时，CI 默认关闭 KPM，勾选 `kpm_experiment` 可生成对照镜像。

## 版本

| 项目 | 值 |
|---|---|
| 设备 | Redmi Turbo 3 / POCO F6（`peridot`） |
| Android | 17 / SDK 37 |
| ROM 实测 | OS4.0.3.0.XNPCNXM |
| Kernel | ACK 6.1.157 |
| Root | SukiSU-Nova builtin `4bec532`（UAPI 6） |
| SUSFS | v2.3.0 |
| KPM | 0.14.0 · C2 |
| Release | [`Shio-20261222-kpm-c2-6.1.157`](https://github.com/sakanamaru/Shio-Kernel-Peridot/releases/tag/Shio-20261222-kpm-c2-6.1.157) |

## 下载与校验

从 C2 压缩包提取根目录的 `Image`，按下文说明重打包。旧故障版与 C2 的内核版本字符串均含 `639c35c`，请用以下 SHA-256 核对提取出的 `Image`。

```text
d55a5244b6afb93835522432e95bec9313fb6cb6701f2c19b35b602555bc1800
```

每次 release 发布后会附带：

| 文件 | 用途 |
|---|---|
| `Peridot-Kernel-ACK-SukiSU-Nova-*.zip` | AnyKernel3 格式内核包（内核 + 许可证 + provenance） |
| `SHA256SUMS.txt` | 全部资产的 SHA256 |
| `PROVENANCE.txt` | 精确 commit、输入哈希、Image 哈希、CI run |
| `SOURCE-OFFER.txt` | GPL-2.0 对应源码提供说明 |
| `SIGNING.txt` | 签名状态 |

校验：

```bash
sha256sum -c SHA256SUMS.txt
```

没有配置 GPG 时，release 会明确标记 `UNSIGNED`，不会伪装成已签名。`SHA256SUMS.txt` 只证明传输完整性，不等于作者签名。

## 兼容范围

- **已测试**：Redmi Turbo 3 / peridot，OS4.0.3.0.XNPCNXM，boot_a。
- **理论上**：同机型、同内核底座（Linux 6.1.157 / OS4.0.3 系列）的官方包或移植包可能可用。
- **未测试**：其他 ROM、其他 Android 版本、其他机型；实际效果请自行测试。
- 刷机前请确认当前 ROM 的 stock `boot.img` 与内核版本匹配。

## 刷入方式

> 当前 peridot OS4 环境没有可用的 TWRP / OrangeFox / NEBULA。  
> 本项目的 release **不附带 boot 镜像**；需要自行用当前 ROM 的 stock boot 重打包。

推荐流程：

1. **备份到电脑**，不是只放 `/sdcard`。先检测当前活动槽，A/B 槽都按实际槽位备份：

   ```bash
   SLOT=$(adb shell getprop ro.boot.slot_suffix | tr -d '\r\n')
   [ -n "$SLOT" ] || { echo "无法检测活动槽，停止"; exit 1; }
   echo "当前活动槽：${SLOT}"

   for part in boot init_boot vendor_boot; do
     adb shell su -c "dd if=/dev/block/by-name/${part}${SLOT} of=/sdcard/${part}${SLOT}.img bs=4M"
     adb pull "/sdcard/${part}${SLOT}.img" "./${part}${SLOT}.img"
   done
   ```

   备份文件名会自动带上实际槽位后缀（例如 `boot_b.img`）。不要把 A 槽的备份当成 B 槽的备份。

2. 用 `magiskboot` 以当前 ROM stock boot 为底，替换本内核 `Image` 并重新打包。pack 的 header/AVB 必须来自**当前 ROM 的 stock boot**。

3. 先临时启动测试，不写分区：

   ```bash
   fastboot boot boot_shio.img
   ```

4. 确认能开机，且 root / Wi-Fi / 相机 / 充电 / vendor 模块正常后，再永久写入**当前活动槽**的 boot 分区。不要写错槽或写入与当前 ROM 不匹配的 stock boot。

5. 回滚（使用第 1 步按活动槽备份的文件；下面 `${SLOT}` 仍是检测到的 `_a` / `_b`）：

   ```bash
   fastboot flash "boot${SLOT}" "./boot${SLOT}.img"
   ```

`fastboot flash boot` 会写当前活动槽；回滚时必须写回与原 ROM 匹配的 stock boot。`fastboot boot` 只是临时启动，不是回滚。双槽设备也可以在 fastboot 下用 `fastboot getvar current-slot` 再次确认当前槽位，但要以实际槽位对应的备份为准。

## 验证

```bash
adb shell uname -a
adb shell su -c 'zcat /proc/config.gz' | grep -E '^CONFIG_(LOCALVERSION|KSU|KSU_SUSFS|KPM)='
adb shell su -c 'ksud --version'
adb shell su -c '/data/adb/ksud kpm version'
adb shell su -c '/data/adb/ksud kpm num'
adb shell su -c 'lsmod | wc -l'
adb shell getenforce
```

预期：

```text
6.1.157-shio-...-g14047afecd8b-...
CONFIG_KSU=y
CONFIG_KSU_SUSFS=y
CONFIG_KPM=y
Enforcing
```

C2 加载器版本返回 `3584`（0.14.0）。未加载模块时，模块数量应为 `0`。

## 构建与可追溯

- 源码：ACK `android14-6.1` @ `14047afecd8bfcb7685edf2d88bb65bbffa31f25`（6.1.157）
- 配置：`configs/peridot_6.1.157_stock.config`（从官方 OS4.0.3 `/proc/config.gz` 捕获）
- SukiSU-Nova：`4bec532` builtin
- SUSFS：v2.3.0，patch 针对 6.1.157 重新对齐，并含本仓库 inode 精确匹配 / readlink 语义修复
- Droidspaces kABI patch：`cea978d5...`
- 所有输入 commit + sha256 固定在 [`configs/pins.env`](configs/pins.env)
- GitHub Actions 构建：`.github/workflows/build-droidspaces.yml`

构建相关安全策略：

- 不生产永远公开的“同名自动覆盖” release；release 默认 draft；
- 不删除、不重建 tag；
- 构建输入不使用浮动分支；
- 发布资产包含完整 provenance 与 GPL source offer。

## KPM 实验构建

在 Actions 的 `build-droidspaces.yml` 手动运行时勾选 `kpm_experiment`，使用
`exp` 和 `not-boot-tested`。从该次运行下载 `Shio-KPM-test-*`，解压后执行
`sha256sum -c SHA256SUMS.txt`。实验构建仅上传 Actions 工件，跳过 Release。

- `Image.bridge` 只启用 Nova 的 `CONFIG_KPM=y`，用于验证桥接配置能否启动。
- `Image.kpm` 由同一份 `Image.bridge` 加入独立校验的 Android ARM64 kpimg。
  CI 恢复原内核的 PAC 签名指令，逐字节校验 64 字节启动头之后的原内核正文，
  并检查启动分支、载荷代码及内存预留。每次补丁生成随机参数，以当次清单中的哈希识别镜像。

两者均为裸内核，需要按上文用相同 ROM 的 stock boot 分别重打包。
先验证默认版和 bridge，再测试 KPM。首次验证时保持 KPM 模块列表为空。
记录每份 Image 的 SHA256、启动结果和管理器识别状态。CI 静态检查无法验证真机启动。

## 已知限制

- 2026-10-27 的旧 KPM 工件只嵌入了 16 字节占位数据，启动分支越界。
- 2026-12-22 实测：原始 [639c35c 工件](https://github.com/sakanamaru/Shio-Kernel-Peridot/actions/runs/50974130906)
  的 `Image.kpm` 会在 netd 初始化时触发 `tcp_init_sock+0x12c` FPAC panic，请勿直接使用。
  将该工件恢复 10 条原始 PAC 指令后得到 C2，裸内核 SHA-256 为
  `d55a5244b6afb93835522432e95bec9313fb6cb6701f2c19b35b602555bc1800`。
  在 peridot OS4.0.3.0.XNPCNXM 上，C2 临时启动及正式写入 `boot_a` 后的正常启动均通过。
  正式启动后，分区回读 SHA-256 与本机重打包的镜像一致，Root 可用，SELinux 为 Enforcing，
  netd 正常运行，KPM 0.14.0 加载器版本及空列表查询通过。
  第三方模块加载及长期稳定性待验证。新构建需按各自哈希重新验证。
- **SUSFS 不能隐藏 root 管理器包名**；银行/游戏/反作弊有自己的风控；
- **Play Integrity 不过**：见“刷入方式 → 注意事项”；
- **vendor/ODM 仍是 Android 14 底座**：这是 ROM 现状，不是内核提供的；
- **MIUI 设置“内核版本”显示**：使用 Neutron clang 时，原始 LLD 版本字符串含多个括号组，MIUI 正则可能无法解析；当前 Shio 构建已把 LLD 版本规范化为 `Neutron LLD 23.0.0`，并已在本机验证 `/proc/version` 能被 Settings 正则匹配。

## Credits

- **Linux / Android Common Kernel**：内核基础
- **SukiSU-Nova**：<https://github.com/SukiSU-Nova/SukiSU-Nova>
- **SUSFS**：<https://github.com/ShirkNeko/susfs4ksu>
- **Droidspaces**：<https://github.com/ravindu644/Droidspaces-OSS>
- **AnyKernel3**：<https://github.com/osm0sis/AnyKernel3>
- 构建流程和打包脚手架受到早期 **Flavenz-Kernel-Peridot / ZxAlif-ID** 工作的启发；当前 6.1.157 内核源码、配置和补丁来源见 `PROVENANCE.txt`，不再使用 Flavenz 旧内核源码。

## 社区与项目文档

- [Contributing](CONTRIBUTING.md) — 英文贡献指南
- [Security Policy](SECURITY.md) — 英文安全政策与私密漏洞报告
- [Code of Conduct](CODE_OF_CONDUCT.md) — 英文行为准则
- [License](LICENSE) — GPL-2.0 原文
- [English README](README.en.md)

## License

GPL-2.0。内核及相关源码遵循各自许可证；`AnyKernel3` 保留其原始许可证与 credits。
