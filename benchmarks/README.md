# Storage benchmark protocol

**Question** — does internal storage improve sustained generation when the working set exceeds available RAM, or just initial load time?

1. Start with a resident 7–8B Q4 GGUF. Repeat with a 14–32B model and an oversized working set if stable. Separate dense and MoE series. Verify matching SHA-256 digests across drives.
2. Assign a config ID to a fixed OS, kernel, llama.cpp revision, model, backend, layer placement, thread count, context, KV precision, memory mapping, swap location, prompt, seed and power profile. Record those settings with the report. Use AC power and record temperatures. Keep the OS drive constant and note competing I/O.
3. Alternate drive order across three or more pairs. Reboot for each cold run. Repeat with a new process without clearing caches for the warm run. Use the same pair identifier within each cold/warm pair. Do not preload weights before the cold run.
4. Request 128 generated tokens per run. Record actual token counts, early stops, major faults, swap traffic, throttling and failures in the experiment notes. Stop on instability or OOM. Report failed attempts separately and rerun incomplete pairs. Never substitute zeros for missing values.
5. Compare CPU and Vulkan separately. Vary one parameter at a time. If throughput differences fall within run-to-run variation, repeat and leave placement undecided. If only startup improves, keep the library on the external SSD.

## CSV contract

Use [template.csv](template.csv) for successful runs. Use a short non-identifying config name. Drive is **nvme** or **t9** and phase is **cold** or **warm**. Measure load_s from process launch to model readiness and ttft_s from request submission to first token on the ready server. Report prompt and generation tokens per second separately. Use peak process RSS in GiB and mean physical reads from the model drive in decimal MB/s during generation.

[The summary script](summarize.py) groups by configuration, drive and phase. It outputs sample count, medians and the observed generation range. Check that both drives are present before interpreting a comparison. Never combine measurements from different configs. No device results are available yet.
