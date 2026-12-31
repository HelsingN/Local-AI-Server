# Roadmap

Open the linked issue for the current state. Complete each stage only after verifying its exit criteria.

[B0 recovery report](hardware/legion-go-2/M0-recovery.md) · Image verification and rediscovery passed. The T9 files have been moved. Check the transferred files before writing to the T9 in M2. M1 can proceed with both external SSDs disconnected.

| Stage | Evidence required to proceed |
| --- | --- |
| [M0 · Recovery](https://github.com/HelsingN/Local-AI-Server/issues/1) | Verified whole-disk image visible from freshly booted recovery media |
| [M1 · Live Linux](https://github.com/HelsingN/Local-AI-Server/issues/2) | Hardware checklist and idle memory baseline |
| [M2 · External OS](https://github.com/HelsingN/Local-AI-Server/issues/3) | Independent boot and accessible model library · [Windows To Go plan](hardware/legion-go-2/M2-windows-to-go.md) |
| [M3 · Storage](https://github.com/HelsingN/Local-AI-Server/issues/4) | Three cold/warm pairs per drive for each viable configuration |
| [M4 · Decision](https://github.com/HelsingN/Local-AI-Server/issues/5) | Reproducible settings and evaluated coding and log-analysis tasks |

Keep factory Windows intact. Revisit model placement only after measuring the effect of storage on generation.
