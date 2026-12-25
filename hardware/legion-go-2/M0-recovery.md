# Legion Go 2 recovery check · 2026-12-25

**B0 passed the recovery checks in the [roadmap](../../ROADMAP.md).** The image captures Windows during initial setup (OOBE), before user configuration. It is a disk image of that state. A test restore has not been performed.

| Check | Result |
| --- | --- |
| Local encryption status inspected | PASS |
| Hardware inventory and OEM driver export saved separately | PASS |
| Whole internal disk captured to separate storage | PASS |
| GPT metadata and images for EFI, MSR, Windows and recovery present | PASS |
| Clonezilla image verification | PASS |
| Image recognized by Clonezilla after a fresh boot | PASS |

Clonezilla reported all four partition images as restorable. The reserved partition was saved as raw blocks and has no filesystem to check. A restore rehearsal would require a separate expendable disk. Keep the original recovery copy offline.

## Samsung T9 migration

[Issue #1](https://github.com/HelsingN/Local-AI-Server/issues/1) records the confirmed transfer of existing files off the Samsung T9. Keep both external SSDs disconnected for the first live boot. Verification of the transferred files is a separate [M2 pre-write check](https://github.com/HelsingN/Local-AI-Server/issues/3).

## Next session

Follow the [Ubuntu Live checklist](README.md#live-boot-and-installation) for [M1](https://github.com/HelsingN/Local-AI-Server/issues/2). Record results separately for each distribution. Leave Windows at OOBE.
