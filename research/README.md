# Research questions

| Question | Comparison | Decision metric |
| --- | --- | --- |
| Does mapping help under pressure? | mmap versus supported alternatives in the same llama.cpp build | Major faults, read traffic and generation rate |
| Can context fit without paging? | KV cache precision at fixed context, then context length at fixed precision | Peak memory and task accuracy |
| Does expert reuse reduce reads? | MoE with and without supported expert caching, same model and prompt | Bytes read per generated token |
| Can compression help? | Baseline versus zram or swap, one change at a time | Tail latency, writes and failed runs |
| Which backend fits? | CPU versus Vulkan, then ROCm only if supported | Correctness, throughput and power |

Investigate Tandem only after verifying its source, backend compatibility and reproducible baseline. Do not extrapolate discrete GPU results to an integrated GPU.

## Agent evaluation

Candidates include OpenClaw, OpenCode, ClawCode, Hermes Agent, Gajae-Code and LazyCodex. Verify versions and local endpoint support first. Use a disposable workspace with synthetic logs and a small code repair with offline tests. Fix the model, context, tool permissions and time budget. Score task completion, token use, idle and peak RAM, tool failures, interventions and recall after restart.
