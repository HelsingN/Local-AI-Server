# M2 · OEM drivers for Legion Go 2 8ASP2 (83N0)

[M0 recovery checks](M0-recovery.md) passed for the hardware inventory and separate OEM driver export. Reuse those files. Leave factory Windows at OOBE. The export location and completeness still need local verification.

## Before the first external boot

1. Locate the saved inventory and export. Verify readability, match hardware IDs and versions, and check for INF files with their catalogs and payloads. Keep an independent working copy away from the Rufus target. Disconnect B0.
2. Compare with the [Lenovo catalog](https://pcsupport.lenovo.com/us/en/products/laptops-and-netbooks/legion-series/legion-go-8asp2/83n0/downloads/driver-list/). Stage missing signed packages separately, including Wi-Fi if needed. Track source and version. Applications such as Legion Space may require separate installers.
3. After [Rufus preparation](M2-windows-to-go.md), manually identify the external offline Windows volume and verify its parent disk and Windows directory. Use DISM /Image with /Add-Driver for matching signed INF packages from the working copy. Never use /Online, force unsigned packages or service factory Windows. Inspect /Get-Drivers and resolve failures before boot.

## Validation

- Check Device Manager for unknown devices and errors. Test chipset and power controls, USB4 storage and dock, Wi-Fi, Bluetooth, audio, touch, rotation, controllers, card reader and fingerprint reader where present.
- Record active graphics driver and verify Vulkan enumeration and llama.cpp GPU offload. Capture the OEM baseline before driver updates. Compare Lenovo updates separately. Only consider generic AMD packages with documented device support.
- Compare Legion Space running, startup disabled and absent if feasible. Record background services, TDP, fan control and button behavior. Stop if thermal controls are unreliable.
- Keep inventories, installers and raw logs offline. Publish reviewed versions, compatibility results and unresolved issues only.
