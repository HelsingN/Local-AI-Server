# Local AI Server

Can a 32 GB handheld run a useful local coding assistant when model weights exceed available memory? The first experiment compares the same GGUF on internal NVMe and a Samsung T9. It measures startup and sustained generation separately.

**Status** — [Factory OOBE recovery checks passed](hardware/legion-go-2/M0-recovery.md). Next up is Ubuntu Live. No inference benchmarks have been published.

| Start here | What you will find |
| --- | --- |
| [Roadmap](ROADMAP.md) | Five stages with linked issues and exit criteria |
| [Legion Go 2](hardware/legion-go-2/README.md) | Storage layout, recovery and live boot checks |
| [Benchmark protocol](benchmarks/README.md) | Controlled comparisons and reporting rules |
| [Research backlog](research/README.md) | Memory pressure, expert loading and local agents |

## Analyze a run

With Python 3.10 or later, copy [the CSV header](benchmarks/template.csv) to a local file under `private/` and add measured rows. From the repository root run

```sh
python3 benchmarks/summarize.py private/runs.csv
python3 -m unittest discover -s tests -v
```

Publish only reviewed aggregates and reproducible settings. Keep raw logs, user prompts, model files, credentials, serial numbers and disk images offline. See [contribution guidelines](CONTRIBUTING.md).

Original code is available under the [MIT license](LICENSE). Model weights and third-party tools retain their own terms.
