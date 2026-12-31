# M2 · Windows To Go on Legion Go 2

Planned experiment for [issue #3](https://github.com/HelsingN/Local-AI-Server/issues/3). Complete M1 Ubuntu Live first. Keep factory Windows at OOBE. Windows 11 on USB is an unsupported experiment. No device results yet.

## Before writing

1. Verify that the files moved off the Samsung T9 are complete and readable on independent storage. Check the [saved OEM drivers](M2-driver-management.md) before disconnecting recovery media.
2. Choose the Linux, Windows and GGUF locations together using the [layout rules](README.md#m2-layout-decision). The 1 TB T9 is a candidate. Rufus can erase the whole target, including any Linux partitions and model files. Stop if the layout depends on preserving them.
3. Disconnect B0 and unrelated storage. Manually confirm the external target by model, capacity and device identity. Never select the internal 512 GB NVMe. **Leave Silent Installation off.** It can overwrite the first detected disk without prompting. Drive letters do not identify that disk.

## Prepare the external system

Use the [Microsoft Windows 11 x64 ISO](https://www.microsoft.com/software-download/windows11) and [Rufus 4.16](https://github.com/pbatard/rufus/releases/tag/v4.16) as the reference configuration. Verify the ISO against Microsoft's published hash and check the Rufus signature. Record actual versions and choose a licensed edition.

| Setting | Planned choice |
| --- | --- |
| Image option | Windows To Go, GPT, UEFI, NTFS for Windows |
| Internal disks | Keep offline. Stop if isolation cannot be established |
| TPM and Secure Boot | Keep enabled, no requirement bypass |
| Account and privacy | Local account and minimal optional data if offered |
| Quality of Life | Record availability and actual effects on bundled apps, Fast Startup and context menu |
| Encryption | Preserve existing settings. Keep recovery keys offline |

Record unavailable options. Do not switch to standard installation to expose them. Follow the [driver plan](M2-driver-management.md) before boot.

## Acceptance

- Boot via the one-time UEFI menu. Confirm Windows and its EFI partition reside on the external target and the internal NVMe stays offline.
- Check devices and Vulkan. Reboot from USB, then power down and remove USB. Confirm normal factory startup without completing OOBE.
- Verify independent Linux boot and access to identical GGUF copies under the agreed layout. Defer blocked comparisons. Record failures in #3 and use the [benchmark protocol](../../benchmarks/README.md) for later measurements.
