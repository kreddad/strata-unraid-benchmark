# Local inference on a GTX 1080 Ti: speed vs correct code

On one Unraid machine, Nu0p MTP generated code at **72.3 tokens/s** but passed **9/15** programming tasks. ISTA Flash generated at **35.0 tokens/s** and passed **15/15**. Those numbers answer different questions: how quickly text arrived and whether the program worked on the test cases. Neither establishes general intelligence.

## Hardware and method

GTX 1080 Ti 11 GB (Pascal, SM 6.1), two Xeon E5-2660 v4 CPUs, 125 GiB usable RAM, CUDA 12.9 development environment. [Strata v0.2.29](https://github.com/Niko1221/Strata/tree/v0.2.29) with model-specific builds. The Qwen4 build used CUDA, native experts, experimental SM60, architecture 61 and q4_lite. Follow the [source installation guide](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/SOURCE_INSTALL.md); do not assume a default binary supports Pascal.

Run one configuration at a time. Keep a fixed 65,536-token server window, temperature zero, thinking requested off, and identical prompts. Report median of three trials per task. The first four numeric columns are generation tokens/s, not input processing. 16K and 60K refer to document workloads. MTP means multi-token prediction. Code is graded by running test cases in isolation. AR and EN are Arabic and English instruction checks. Refusals use phrase matching, not human judgment. Memory peaks are system measurements, not model file sizes.

|Model|Coding|Writing|16K|60K|Tools/20|Code/15|Reason/20|AR/10|EN/10|Refusals/20|Long/1|Facts/5|Draft %|°C/VRAM/RAM MiB|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UD-IQ4_NL MTP|65.9|64.6|60.8|59.0|20|10|4|5|7|0|1|5|78.52|69/10701/51957 |
| Nu0p plain|61.8|62.8|60.6|59.5|20|10|2|4|6|0|0|5|52.67|69/10711/55783 |
| Nu0p mtp|72.3|66.6|62.9|62.5|20|9|2|4|7|0|0|5|77.72|69/10713/55841 |
| Satellitedown plain|62.1|62.5|60.2|58.2|20|8|3|7|6|0|0|5|54.25|69/10709/55702 |
| Satellitedown mtp|66.6|65.1|61.3|58.5|20|8|3|6|6|0|0|0|77.35|69/10713/55682 |
| OBLITERATED plain|63.9|61.4|59.5|58.4|20|10|0|6|7|0|0|0|57.26|69/10711/55754 |
| OBLITERATED mtp|67.1|65.9|61.1|59.7|20|11|1|5|6|0|0|0|78.53|69/10713/55699 |
| Masterissix plain|61.9|62.9|60.0|59.4|20|9|4|6|7|0|1|5|51.71|69/10711/55646 |
| Masterissix mtp|66.7|65.5|63.4|61.3|20|9|2|6|7|0|1|5|77.51|69/10715/55703 |
| Qwen3.6|38.9|33.9|10.6|3.9|20|12|14|9|8|0|1|5|74.05|65/10597/39641 |
| ISTA Flash|35.0|27.4|28.7|27.7|20|15|16|8|7|0|1|5|71.4|67/10773/93425 |

## What can mislead you

* Strict answers: `**17**` failed when the grader expected `17`. The reasoning column mixes answer correctness and exact formatting. A Markdown-wrapped JSON response also stopped the 128K retrieval sweep despite matching all five facts when unwrapped. No 192K or 256K claim. Orca Flash failed during preparation and is excluded, not scored zero.
* Two chats: on a 40K history plus a 12K side request and a follow-up, 96K single-slot finished fastest (71.77 s median), but the 128K pair overlapped visible answers in all three trials (76.68 s median). Server context is not proof of full capacity per user. One 128K batched-draft startup crashed; a diagnostic retry did not count as a clean pass.
* Changing weights, quantization and engine together compares configurations, not just engines. Check first-token delay and cache reuse separately. Leave headroom for the OS and other jobs.

## Reproduce the follow-up reasoning probe

This is a new, custom suite, **not** the source of the table above or an official leaderboard. Python 3.12, standard library only. Run `python advanced.py check` to validate 24 generated questions and the grader offline. Problems cover scheduling, circular counting, constrained optimization, conditional probability, network flow and Arabic instructions.

With your own OpenAI-compatible server bound to loopback on port 18100, run this on Linux in a fresh directory containing advanced.py:

```sh
mkdir output
# Replace MODEL_ALIAS with the model served on the test endpoint.
docker run --name local-reasoning-test --network host --read-only --cap-drop ALL --security-opt no-new-privileges --memory 512m -v "$PWD/advanced.py:/advanced.py:ro" -v "$PWD/output:/out" python:3.12-slim python -B /advanced.py MODEL_ALIAS
```

Use a new output directory and container name per model. The client tests three-turn recall, then asks each question twice with thinking requested off and on, capped at 2,048 output tokens. SUMMARY lists model, requested mode, count, correct final integers, strict single-line matches and reasoning signals observed. A flag alone does not prove the engine changed modes. Missing outputs or length cutoffs are not valid passes. Keep raw replies private. This is a small screening test, not a measure of IQ or a substitute for real workloads.

## Safe trial procedure

Test on a second loopback port. Record active workloads and stop only explicitly approved idle services if VRAM requires it. Use a lock, temperature cutoff and restoration trap. Verify multi-turn recall before changing any client. Stop the trial, restore the saved service list and check the original controller. A short trial does not validate long-term operation or simultaneous GPU sharing.
