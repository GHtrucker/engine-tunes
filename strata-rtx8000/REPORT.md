# One Quadro RTX 8000 48 GB, Linux: Qwen4-35B-A3B UD-Q6_K_XL at 256K context, engine 0.1.79

**Result in one line:** on the standard benchmark, one RTX 8000 at a 225 W cap decoded at 112 to 119 tok/s on a short prompt and 100 to 105 tok/s after a 16K prompt, and read prompts at about 1,390 to 1,550 tok/s; three of four runs agree closely and one was 4 to 8% slower.

Four runs of `strata bench run` on 2026-12-14, all of them published here. Every run finished 21 of 21 required requests and passed 10 of 12 sanity checks, failing the same two each time. Nothing was left out, including the slower run.

This is a different model from the other two folders in this repository (Qwen3.8-Flash-Next Q2_0), so the numbers here are not comparable with theirs.

## Environment

- One NVIDIA Quadro RTX 8000, 48 GB (compute capability 7.5), driver 580.178.04, CUDA runtime 13.0 (per the runner), power limit set to 225 W.
- A second card, a Quadro P620 (compute capability 6.1), drives the display. The launcher reported it as "Off" for this launch.
- Intel Xeon W-2145, 91.8 GiB RAM (per the runner), Ubuntu 26.04.1 LTS, kernel 7.0.0-48-generic.
- Strata Terminal 0.2.30 (`strata --version`: "strata 0.2.30 (build 0.1.79") with the Qwen4 engine 0.1.79 (`0.1.79-linux-x86_64-cuda-cuda13`). The runner's reports give the Strata commit as `68d642db54d4e41054f74ff09d9d173dbcaa446d`.
- Model files on an NVMe SSD (WD PC SN730 256 GB, per the runner).
- Qwen4-35B-A3B, Unsloth UD-Q6_K_XL, context 262,144, fp16 KV, one slot, picture reader off, MTP drafting, server default effort low, `STRATA_SPEC_COST=1`.
- Protocol `strata-qwen38-thinking-v1-draft.1`, track `custom`. The suite sends its own sampling with every request (temperature 1.0, top_p 0.95, top_k 20, reasoning_effort xhigh), so the server's effort default does not apply to the measured requests.

## Commands

```
strata launch --stop
STRATA_SPEC_COST=1 strata launch --data-dir ~/strata-models --family qwen4-35b-a3b --model ud-q6_k_xl --context 256k --kv fp16 --vision off --parallel 1 --mtp on --drafting mtp --effort low --loop off --tune skip --access local --port 8081 --gpu 1 --no-tui --yes --restart
strata bench run --url http://127.0.0.1:8081 --track custom --track-notes "..." --quantization UD-Q6_K_XL --background "Chrome open on the same card"
```

The server was stopped and started again before every run. The full `--track-notes` text is in each run's README.

## Results

Medians of three requests per case, with the minimum and maximum, as the runner printed them. Rates are the engine's own timings in tokens per second; first token is the client's time in seconds.

| Run | Conditions | short decode | 4K prompt read | 4K decode | 16K prompt read | 16K decode |
| --- | --- | --- | --- | --- | --- | --- |
| 0885c26e | first run; an embedding model was also loaded on the card (see below) | 119.2 (113.7-124.3) | 1498.9 (1469.3-1565.1) | 112.7 (110.2-125.1) | 1548.7 (1525.8-1599.9) | 105.1 (102.9-110.5) |
| 9657aac5 | embedding model stopped | 118.5 (113.3-124.7) | 1499.6 (1461.7-1558.4) | 112.0 (109.3-124.6) | 1548.7 (1531.8-1594.1) | 104.7 (102.8-110.4) |
| 3de104fd | started about two minutes after the run before it | 111.6 (103.3-116.0) | 1390.2 (1376.6-1478.1) | 103.9 (101.6-122.7) | 1487.9 (1455.9-1508.6) | 99.8 (92.7-104.1) |
| f5fbbd50 | started after at least ten minutes idle, card at 33 C | 117.9 (110.6-120.3) | 1432.2 (1400.6-1496.6) | 113.9 (110.1-124.8) | 1544.8 (1522.1-1582.5) | 105.3 (103.7-109.9) |

First token, medians: 0.36 to 0.41 s (short), 2.73 to 2.95 s (4K), 10.59 to 11.03 s (16K).

All nine measured requests of every run reached the 512-token cap, reasoning and answer together, as the suite's effort setting makes likely. Time after the model loaded was 1 min 59 s, 1 min 59 s and 2 min 7 s for the first three runs; the fourth is in its README.

### The slower run

Run 3de104fd was 4 to 8% below run 0885c26e on every median. It was the only run started about two minutes after another one. That fits heat, but it is not established: run f5fbbd50, logged every five seconds, peaked at 83 C and 204 W with the fan at 62% and still matched the first two runs on decode. Its 4K prompt read (1432.2) was also about 4% below theirs. Cause not established.

### Card readings

| Run | Reading right after the run |
| --- | --- |
| 0885c26e | 81 C, 120 W, 31,959 MiB in use |
| 9657aac5 | 81 C, 125 W, 31,432 MiB in use |
| 3de104fd | 82 C, 128 W, 31,535 MiB in use |
| f5fbbd50 | not taken; see `f5fbbd50-temps.csv` (peak 83 C, 203.8 W, fan 62%, 97% utilisation) |

These are core temperatures from `nvidia-smi`. The hotspot was not measured.

## Sanity checks: 10 of 12 in every run

Instruction 3 of 4, retrieval 3 of 4, tool calls 4 of 4. The two that did not pass, I2 and R4, failed with "the answer is not one strict JSON value (Expecting value: line 1 column 1 (char 0))".

In runs 0885c26e, 9657aac5 and 3de104fd I read both answers in `outputs.jsonl`: each is JSON wrapped in a Markdown code fence, which the checker does not accept. The answers were the same text in all three runs. I did not check the values inside the fences against the expected answers, and I did not read the two answers of run f5fbbd50, which failed with the same message.

## Things a reader should know

- **Embedding model in run 0885c26e.** Ollama had `nomic-embed-text` (336 MB) loaded on the same card during the first run. That run's README declares only Chrome as background work. It was stopped before the other three runs.
- **Chrome.** A browser was open on the same card for all four runs and left idle. It is declared in each run's README.
- **Locally changed Control files.** The runner reports a release build. On this PC the Control 0.1.79 Python files carried the first commit of [Strata PR #9718](https://github.com/Niko1221/Strata/pull/9718) (issue [#9717](https://github.com/Niko1221/Strata/issues/9717)), which changes which card the DFlash2 check judges. These launches asked for MTP. I did not repeat the benchmark on an unmodified install.
- **Power cap.** 225 W, below the card's default limit. Not varied.

## Not run

- The optional concurrency stage.
- DFlash2 drafting, other quantizations, other context sizes, int8 KV, or the default power limit on the standard benchmark.
- A run on an unmodified Strata install, or with the browser closed.
- More than three requests per case per run; these are small samples.

## Files

For each run ID: `<id>-README.md` (the runner's own report), `<id>-config.json`, `<id>-results.json` and `<id>-outputs.jsonl`, renamed with the run ID in front, so the links inside a run's README point at the files with that prefix. The runner's `provenance` folder is not published here. `f5fbbd50-temps.csv` is `nvidia-smi` sampled every five seconds from before the server start to the end of that run.

## How this was made

I ran every test on my own machine. The write-up was prepared with help from an AI assistant, which worked from the runner's terminal output; `check_report.py` in this folder confirms that every median and range in the table above appears in the runner's own README for that run. Where this report and a raw file disagree, the raw file is right.
