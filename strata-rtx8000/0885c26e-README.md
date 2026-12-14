# Strata standard benchmark: Quadro RTX 8000

Protocol `strata-qwen38-thinking-v1-draft.1` (draft), run `20261214T154541Z-0885c26e`, started 2026-12-14T15:45:41Z. **Status: complete.**

Written by `strata bench run`. The machine-readable result is [results.json](results.json); every request, its raw usage and timings and the client event offsets are in [outputs.jsonl](outputs.jsonl).

## Hardware and software

- GPU: Quadro RTX 8000 (48.0 GiB dedicated)
- CPU: Intel(R) Xeon(R) W-2145 CPU @ 3.70GHz; RAM: 91.8 GiB
- Storage of the model files: nvme PC SN730 NVMe WDC 256GB (nvme)
- OS: Ubuntu 26.04.1 LTS 7.0.0-48-generic; drivers: gpu-driver 580.178.04; runtime: cuda 13.0
- Strata commit: `68d642db54d4e41054f74ff09d9d173dbcaa446d`; engine 0.1.79; release build
- Background work: Chrome open on the same card

## Model and configuration

- Model: qwen4-35b-a3b-ud-q6_k_xl; quantization UD-Q6_K_XL; revision not measured; source revision not measured
- Files: `trunk40-UD-Q6_K_XL.gguf` `c7beaa4eb63d8280...`
- Track: **custom** (Strata 0.2.30, Qwen4-35B-A3B Unsloth UD-Q6_K_XL, 256K context, fp16 KV, MTP drafting, effort low default, STRATA_SPEC_COST=1, one RTX 8000 at a 225 W cap)
- Context 262144 tokens; server capacity 1 slot(s)
- Sampling: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repetition_penalty 1.0, reasoning_effort xhigh; thinking on, preserved
- Engine options: `config.json`; chat template: `provenance/chat_template.jinja`

## Method

The frozen requests of `bench/prompts/standard-v1` (corpus `e75eff8b9feea04f...`) were sent over loopback HTTP, streaming, one at a time, in this order: 1 warm-up (excluded), 3 repetitions of the short, 4K and 16K prompts, and the twelve sanity checks. Prompt and decode speed are the engine's own `timings`; time to first token is the client's monotonic clock from dispatch to the first nonempty reasoning, answer or tool-call delta. No request was retried. Time after the model loaded: 1 min 59 s.

## Results

| Case | Prompt tok/s | Decode tok/s | TTFT s | First answer s | Total s | Capped |
| --- | --- | --- | --- | --- | --- | --- |
| short | n/a | 119.2 (113.7-124.3) n=3 | 0.38 (0.26-0.39) n=3 | not measured | 4.5 (4.5-4.9) n=3 | 3/3 |
| prompt-4k | 1498.9 (1469.3-1565.1) n=3 | 112.7 (110.2-125.1) n=3 | 2.74 (2.63-2.79) n=3 | 6.27 (6.27-6.27) n=1 | 7.3 (6.7-7.4) n=3 | 3/3 |
| prompt-16k | 1548.7 (1525.8-1599.9) n=3 | 105.1 (102.9-110.5) n=3 | 10.59 (10.26-10.76) n=3 | not measured | 15.2 (15.1-15.7) n=3 | 3/3 |

Cells are median (min-max) n=samples. Short is a prompt of about 80 tokens: its prompt rate is dominated by the fixed cost of a request, so it is not shown; read prompt speed from prompt-4k and prompt-16k. Capped = requests that reached the 512-token cap, reasoning and answer together. A capped request's total time is the time to the cap, not to an answer, and it has no first-answer time when it was still reasoning.

| Phase | Planned | Completed | Truncated | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: | ---: |
| warmup | 1 | 0 | 1 | 0 | 0 |
| performance | 9 | 0 | 9 | 0 | 0 |
| sanity | 12 | 12 | 0 | 0 | 0 |
| concurrency | 0 | 0 | 0 | 0 | 0 |

Sanity checks: **10 of 12**.

| Case | Result | Reason |
| --- | --- | --- |
| I1 | pass | the expected JSON value |
| I2 | fail | the answer is not one strict JSON value (Expecting value: line 1 column 1 (char 0)) |
| I3 | pass | the expected JSON value |
| I4 | pass | the exact expected text |
| R1 | pass | the exact expected text |
| R2 | pass | the exact expected text |
| R3 | pass | the exact expected text |
| R4 | fail | the answer is not one strict JSON value (Expecting value: line 1 column 1 (char 0)) |
| T1 | pass | the expected tool call |
| T2 | pass | the expected tool call |
| T3 | pass | the expected tool call |
| T4 | pass | the expected tool call |

## Failures, exclusions and limitations

- No request failed.
- Excluded from speed summaries: performance-prompt-16k-r1: first_answer_s is not available for this request
- Excluded from speed summaries: performance-prompt-16k-r2: first_answer_s is not available for this request
- Excluded from speed summaries: performance-prompt-16k-r3: first_answer_s is not available for this request
- Excluded from speed summaries: performance-prompt-4k-r1: first_answer_s is not available for this request
- Excluded from speed summaries: performance-prompt-4k-r3: first_answer_s is not available for this request
- Excluded from speed summaries: performance-short-r1: first_answer_s is not available for this request
- Excluded from speed summaries: performance-short-r2: first_answer_s is not available for this request
- Excluded from speed summaries: performance-short-r3: first_answer_s is not available for this request
- Prompt-prefix reuse is the shared template prefix only; the cache was not emptied between requests, and the expert cache stays warm and evolves. These are not cold-model measurements.
- Output caps include reasoning; a request that reaches its cap is `truncated` and fails its sanity check.
- The runner cannot see other programs on the machine, the repeat-stop and loop-recovery switches of the server, or the quantization repository's revision; see `missing` in results.json for every value it could not read.
- The server had answered 1 request(s) before this run.
