# engine-tunes

Benchmark and tuning runs of local AI inference engines on my own hardware. Each run is published with the script that produced it and the raw results, so anyone can check the numbers or repeat the test on their own machine.

## Runs

| Folder | Test | Result |
| --- | --- | --- |
| [strata-titan-rtx](strata-titan-rtx/REPORT.md) | [Strata](https://github.com/Niko1221/Strata) 0.2.16 (engine 0.1.62), `STRATA_SM75_PERF=1` on one NVIDIA TITAN RTX, Windows 11, ready-made package, Q2_0 pack. Written for [Strata #2197](https://github.com/Niko1221/Strata/issues/2197). | Identical answers with the expert tier frozen (36/36); 17/30 identical in setup's config; decode +2 to +9 % |
| [strata-2x5060ti](strata-2x5060ti/REPORT.md) | [Strata](https://github.com/Niko1221/Strata) 0.2.20 (engine 0.1.65), standard benchmark on two NVIDIA RTX 5060 Ti 16 GB against one, Windows, ready-made package, Q2_0 pack, MTP drafter. | Two cards: prompt read about 2.1x, decode about 1.5x to 1.8x; six runs, each 21/21 requests and 12/12 sanity checks |
| [strata-rtx8000](strata-rtx8000/REPORT.md) | [Strata](https://github.com/Niko1221/Strata) 0.2.30 (engine 0.1.79), standard benchmark on one NVIDIA Quadro RTX 8000 48 GB at a 225 W cap, Linux, Qwen4-35B-A3B Unsloth UD-Q6_K_XL, 256K context, MTP drafter. | Decode 112 to 119 tok/s on a short prompt and 100 to 105 after a 16K prompt, prompt read about 1,390 to 1,550 tok/s; four runs, each 21/21 requests and 10/12 sanity checks |


Start with the folder's `REPORT.md`. It has the environment, the method, the tables, what was not run, and the limits.

## Repeating the TITAN RTX run

You need Strata installed and set up with a model, a Turing card (compute capability 7.5: RTX 20 series, TITAN RTX, Quadro RTX, T4), and `nvidia-smi` on the path. The script uses only Python's standard library and changes nothing in the Strata folder.

1. Copy `turing_ab.py` and `compare_outputs.py` to a folder outside the Strata folder.
2. Close other programs that use the GPU.
3. Check the setup first, then run it, with Strata's own Python:

```text
C:\Strata\terminal\.venv\Scripts\python.exe turing_ab.py --strata C:\Strata --dry-run
C:\Strata\terminal\.venv\Scripts\python.exe turing_ab.py --strata C:\Strata
C:\Strata\terminal\.venv\Scripts\python.exe compare_outputs.py
```

The full run took about 40 minutes here. Results land in a `results` folder next to the script; open its `summary.md` first. `compare_outputs.py` shows where any differing answers split. The exact commands for the two extra identity lanes are in the report.

The logs and configs a run writes are not scrubbed. Read them before you post them anywhere.

## How this was made

The harness and the write-up were prepared with help from an AI assistant. I ran every test on my own machine. A second AI assistant, which took no part in the runs, recomputed the main run's numbers from the raw files. A third, separate AI session checked the citations against the thread, the docs and the issues.

## License

MIT. See [LICENSE](LICENSE).
