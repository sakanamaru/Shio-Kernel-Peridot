# Shio Kernel for Redmi Turbo 3 / POCO F6 (peridot)

**Redmi Turbo 3 / POCO F6 (peridot) · OS4 · Linux 6.1.157 · SukiSU-Nova + SUSFS**

个人自编译定制内核，非官方。当前测试环境是 peridot 的 OS4.0.3.0.XNPCNXM。

## 组成

- ACK `android14-6.1` @ `14047afecd8bfcb7685edf2d88bb65bbffa31f25`（6.1.157）
- 官方 OS4.0.3 stock kernel config（`configs/peridot_6.1.157_stock.config`）
- SukiSU-Nova builtin `4bec532dd447e2852aa8932afa768255350c103a`
- SUSFS v2.3.0（patch 已按 6.1.157 对齐）
- Droidspaces 容器/kABI-safe 配置
- 不含 KPM

版本字符串后缀：`-shio-<date>-<flavor>-g<ack-short>-<repo-short>`。
这是自编译定制构建，不是自研内核，也不是 SukiSU 官方内核。

## 下载与校验

Release tag：`Shio-20261217-ack-full-6.1.157`

GitHub Releases：

```text
https://github.com/sakanamaru/Shio-Kernel-Peridot/releases
```

每个 release 附 `SHA256SUMS.txt`、`PROVENANCE.txt`、`SOURCE-OFFER.txt`。
没有配置 GPG 时 release 会明确标注 `UNSIGNED`，不会伪装成已签名。

## 刷入

当前 OS4 环境没有可用的 TWRP/OrangeFox；AnyKernel3 zip 不是一键安装包。

优先顺序：

1. 备份 `boot` / `init_boot` / `vendor_boot` 到电脑并校验；
2. 用与当前 ROM 匹配的 stock boot 重打包；
3. 先 `fastboot boot` 临时测试；
4. 确认 root、模块、Wi-Fi、相机、充电正常后再永久写 boot；
5. 回滚：`fastboot flash boot <stock_boot.img>`。

注意：

- boot 镜像未签名、无完整 AVB footer；刷后可能无法通过 Play Integrity；
- 不要重新上锁 bootloader；
- 如果之前用 LKM 方式 root 过，先恢复 stock `init_boot`。

## 来源与 credits

- Android Common Kernel / Linux
- SukiSU-Nova：<https://github.com/SukiSU-Nova/SukiSU-Nova>
- SUSFS：<https://github.com/ShirkNeko/susfs4ksu>
- Droidspaces：<https://github.com/ravindu644/Droidspaces-OSS>
- AnyKernel3：<https://github.com/osm0sis/AnyKernel3>
- 构建流程/打包脚手架受到早期 Flavenz-Kernel-Peridot 工作的启发；当前 6.1.157 内核源码与配置不来自 Flavenz 旧内核。

GPL-2.0。详细源码位置见 release 的 `SOURCE-OFFER.txt` / `PROVENANCE.txt`。
