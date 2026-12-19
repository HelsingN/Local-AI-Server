# Lenovo Legion Go 2 · Ryzen Z2 Extreme

The CPU and integrated GPU share 32 GB. Record available memory after boot and the firmware UMA reservation. Avoid counting shared graphics memory twice.

| Device | Intended role |
| --- | --- |
| Internal NVMe, 512 GB | Factory OS and a test copy of active weights after backup verification |
| Samsung T9, 1 TB | External test OS and primary model library |
| Samsung SATA SSD in iODD ST300, 1 TB | Recovery images, ISO files, fixed VHD and archived VHDX |
| 16 GB and 32 GB USB drives | Recovery media and live Linux respectively |

## Recovery first

1. Verify the files moved off the T9. Disconnect it during backup. Identify disks locally by model and serial. Both external SSDs have the same nominal capacity.
2. Check encryption and recovery-key access privately. Confirm available backup space. Boot [Clonezilla Live](https://clonezilla.org/clonezilla-live.php) from a dedicated USB drive.
3. Use device-image → local_dev. Select the writable iODD backup destination, then savedisk with the entire internal NVMe as source. Stop on any ambiguity.
4. Verify the image and locate it again after reboot. A restore rehearsal needs a separate expendable target. Record it independently.

## Live boot and installation

Use [Try Ubuntu](https://ubuntu.com/desktop/docs/en/26.04/tutorial/try-ubuntu-desktop/) from USB. Record firmware, kernel, Vulkan enumeration and negotiated USB speed. Check touch, rotation, controls, audio, Wi-Fi and resume. Leave internal volumes untouched.

Decide whether to test Windows To Go on a dedicated fixed VHD on the [ST300](https://help.iodd.kr/product-reference-wiki/iodd-st300) or the T9 before partitioning. Rufus may erase the selected target. For VHD deployment expose only the new virtual disk and verify its capacity. Keep VHDX for archival use.

For persistent Linux place EFI and root on the external drive. Check the installer write summary before proceeding. Test external boot and normal startup with USB disconnected. Keep encryption and TPM settings intact. If internal storage is inaccessible, defer the comparison.
