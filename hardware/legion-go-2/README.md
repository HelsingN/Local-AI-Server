# Lenovo Legion Go 2 · Ryzen Z2 Extreme

The CPU and integrated GPU share 32 GB. Record available memory after boot and the firmware UMA reservation. Avoid counting shared graphics memory twice.

| Device | Intended role |
| --- | --- |
| Internal NVMe, 512 GB | Factory OS and a test copy of active weights after backup verification |
| Samsung T9, 1 TB | External test OS and primary model library |
| Samsung SATA SSD in iODD ST300, 1 TB | Recovery images, ISO files, fixed VHD and archived VHDX |
| 16 GB and 32 GB USB drives | Recovery media and live Linux respectively |

## Recovery first

[Factory OOBE recovery report](M0-recovery.md) · 2026-12-25

1. Verify the files moved off the T9. Disconnect it during backup. Identify disks locally by model and serial. Both external SSDs have the same nominal capacity.
2. Check encryption and recovery-key access privately. Confirm available backup space. Boot [Clonezilla Live](https://clonezilla.org/clonezilla-live.php) from a dedicated USB drive.
3. Use device-image → local_dev. Select the writable iODD backup destination, then savedisk with the entire internal NVMe as source. Stop on any ambiguity.
4. Verify the image and locate it again after reboot. A restore rehearsal needs a separate expendable target. Record it independently.

## Live boot and installation

Use [Try Ubuntu](https://ubuntu.com/desktop/docs/en/26.04/tutorial/try-ubuntu-desktop/) from USB. Record firmware, kernel, Vulkan enumeration and negotiated USB speed. Check touch, rotation, controls, audio, Wi-Fi and resume. Leave internal volumes untouched.

### M1 evidence for issue #2

1. Disconnect the recovery SSD and T9. Boot Ubuntu in live mode from USB. Leave the internal volumes unmounted. Use a separate run for any Mint smoke test.
2. Record distribution, kernel, firmware version, UMA setting if known and power profile. After five idle minutes with no extra applications open, record MemTotal and MemAvailable from /proc/meminfo in KiB. Measure before installing tools or opening a browser.
3. Record the Vulkan device and driver if available. Record the negotiated USB speed and which device and port were tested. A flash drive link does not establish T9 performance.
4. Mark touch, rotation, controller inputs, Wi-Fi, speakers, microphone and suspend/resume as pass, fail or untested. Repeat input and network checks after resume. Distinguish a missing diagnostic tool from a failed device.
5. Share a sanitized summary in [issue #2](https://github.com/HelsingN/Local-AI-Server/issues/2). Keep raw output offline.

### M2 layout decision

Before writing to the T9, verify the independent copy of its existing files. Choose the Linux and Windows test targets before partitioning. Keep the B0 recovery disk disconnected during installation. If considering a fixed VHD on the [ST300](https://help.iodd.kr/product-reference-wiki/iodd-st300), first secure an independent verified B0 copy on disconnected media. Expose only the new virtual disk and verify its capacity. Rufus may erase the selected target. Keep VHDX for archival use.

For persistent Linux place EFI and root on the external drive. Check the installer write summary before proceeding. Test external boot and normal startup with USB disconnected. Keep encryption and TPM settings intact. If internal storage is inaccessible, defer the comparison.

See the [Windows To Go plan](M2-windows-to-go.md) and [OEM driver checklist](M2-driver-management.md) before preparing external Windows.
