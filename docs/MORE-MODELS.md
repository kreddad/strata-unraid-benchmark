# GTX 1080 Ti: small processor models and a quick check of ten more

[← Back to the simple guide](../README.md) · [Data: processor models](../data/cpu_models.csv) · [Data: quick check](../data/screening.csv)

## Tiny models on the processor

We wanted a small AI to read server messages, such as "GPU 87 °C", and give each one a label. It must run on the processor, so the graphics card stays free.

![Stacked bar chart of 16 server messages for four small models](../images/cpu-helper.svg)

| Model | Threads | Tokens/s | Right /16 | Exact format /16 | Missed problems | False alarms | Hard puzzles /24 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 4B | 8 | 7.5 | **10** | 5 | **0** | 4 | 3 |
| Qwen3 1.7B | 4 | 14.8 | 9 | 3 | 3 | 1 | 0 |
| Qwen3 1.7B | 8 | 17.7 | 9 | 3 | 3 | 1 | 1 |
| LFM2.5 1.2B | 4 | 23.1 | 7 | 0 | 5 | 0 | 0 |
| LFM2.5 1.2B | 8 | 32.1 | 7 | 0 | 5 | 0 | 0 |
| Gemma 3 1B | 4 | 16.7 | 7 | 0 | 4 | 3 | 0 |
| Gemma 3 1B | 8 | 17.5 | 7 | 0 | 4 | 3 | 0 |

"Right" accepts extra words after the label. "Exact format" needs the label alone.

<details>
<summary><b>First round, with exact scoring only (4 threads)</b></summary>

| Model | Tokens/s | Exact format /16 | Missed problems | False alarms | Hard puzzles /24 |
|---|---:|---:|---:|---:|---:|
| Qwen3 0.6B | 42.5 | 0 | 8 | 4 | 0 |
| Qwen2.5 0.5B | 32.3 | 5 | 7 | 0 | 0 |
| Qwen2.5 1.5B | 21.8 | 4 | 6 | 4 | 0 |
| Qwen3 4B | 7.7 | 5 | 5 | 4 | 2 |

Do not compare the missed problems here with the table above. The scoring was different.

</details>

**What we learned**

- Going from 4 to 8 threads helped LFM2.5 by 39%, but Gemma 3 by only 5%.
- Tiny models are bad at hard puzzles. Use them for simple labels or short summaries.
- We chose Qwen3 4B as our helper. It is slow with long text: a 7,833-token prompt took 503 seconds and the answer failed our check.
- **Do not let a tiny AI be your only alarm.** Fixed rules, such as "warn above 85 °C", do the real watching.

## Ten more models, a quick speed check

![Bar chart of writing speed for ten models with a limit line at 10 tokens per second](../images/screening.svg)

| Model | File | Tokens/s | Simple checks | Tools | Result |
|---|---|---:|---:|---:|---|
| Qwen3 4B Instruct | Q4_K_M, fits on the card | 79.1 | 3/3 | 10/10 | Finished |
| Gemma 4 12B | local copy | 30.0 | 3/3 | 10/10 | Finished |
| Gemma 4 26B | q4_0 | 26.2 | 3/3 | 10/10 | Finished |
| Flint v1.1 | UD-Q4_K_XL | 9.6 | – | – | Stopped, too slow |
| Nemotron 3.5 Lightning 30B | UD-Q4_K_XL | 7.7 | – | – | Stopped, too slow |
| K2 Horizon MoVA 36B | Q4_K_M | 5.6 | – | – | Stopped, too slow |
| MiMo V2.6 Flash | IQ2_XXS | 3.5 | 2/3 | 0/10 | Finished |
| Qwen3 Coder Next | UD-Q4_K_XL | 2.4 | – | – | Stopped, too slow |
| Inkling 2 Mini | UD-Q4_K_XL | 2.2 | – | – | Stopped, too slow |
| GLM 5.3 Flash | UD-IQ4_XS | 0.07 | – | – | Timed out |

"–" means we did not run that test. It does not mean zero.

**Please read this before you judge a model.** The seven slow ones ran in llama.cpp with only 2 or 3 layers on the graphics card. For most of them, the speed comes from one short warm-up answer. Better settings may be much faster. This check only told us what was worth more of our time.

A 9B Qwen model stopped with an error. We downloaded DeepSeek V4 Flash 0731 and checked the files, but we have **no speed result** for it.
