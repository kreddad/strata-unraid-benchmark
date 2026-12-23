# GTX 1080 Ti: all the numbers

[← Back to the simple guide](../README.md) · [Long documents and chats](LONG-DOCUMENTS-AND-CHATS.md) · [More models](MORE-MODELS.md) · [Data files](../data)

"Plain" means MTP is off. In the simple guide, "Original Qwen4" is **UD-IQ4_NL MTP** and "Nu0p" is **Nu0p mtp**. Speeds and scores are the middle result (median) of three runs. Memory and temperature are the highest reading.

## Speed, in tokens per second

This is writing speed. It does not include the wait before the first word.

![Colour table of speed for 11 setups. Nu0p with MTP is fastest at coding, writing and the 60K document](../images/all-speeds.svg)

|Setup|Coding|Writing|16K document|60K document|
|---|---:|---:|---:|---:|
|UD-IQ4_NL MTP|65.9|64.6|60.8|59.0|
|Nu0p plain|61.8|62.8|60.6|59.5|
|Nu0p mtp|72.3|66.6|62.9|62.5|
|Satellitedown plain|62.1|62.5|60.2|58.2|
|Satellitedown mtp|66.6|65.1|61.3|58.5|
|OBLITERATED plain|63.9|61.4|59.5|58.4|
|OBLITERATED mtp|67.1|65.9|61.1|59.7|
|Masterissix plain|61.9|62.9|60.0|59.4|
|Masterissix mtp|66.7|65.5|63.4|61.3|
|Qwen3.6|38.9|33.9|10.6|3.9|
|ISTA Flash|35.0|27.4|28.7|27.7|

**Unsloth XS (UD-IQ4_XS, MTP)** was measured later, one run each: 64.7 coding, 61.3 writing, 59.6 with a 16K document and 57.6 with a 60K document. It also passed 10/10 tool, 5/5 fact and one picture check.

## First scores, with strict formatting

|Setup|Tools /20|Code /15|Strict puzzles /20|Arabic /10|English /10|Strict facts /5|
|---|---:|---:|---:|---:|---:|---:|
|UD-IQ4_NL MTP|20|10|4|5|7|5|
|Nu0p plain|20|10|2|4|6|5|
|Nu0p mtp|20|9|2|4|7|5|
|Satellitedown plain|20|8|3|7|6|5|
|Satellitedown mtp|20|8|3|6|6|0|
|OBLITERATED plain|20|10|0|6|7|0|
|OBLITERATED mtp|20|11|1|5|6|0|
|Masterissix plain|20|9|4|6|7|5|
|Masterissix mtp|20|9|2|6|7|5|
|Qwen3.6|20|12|14|9|8|5|
|ISTA Flash|20|15|16|8|7|5|

Read the puzzle and facts columns together with the next table. "Strict" means that an answer with extra words or a code box around it scored zero.

![Colour table of right answers for 11 setups. ISTA Flash is best at code, Qwen3.6 at Arabic and English](../images/all-scores.svg)

## Second look at the saved answers

Puzzles: 20 questions x 3 tries = 60 answers. Facts: 5 facts x 3 tries = 15.

|Setup|Right, exact|Right, extra words|Cut off|Wrong|Facts found /15|
|---|---:|---:|---:|---:|---:|
|UD-IQ4_NL MTP|12|18|18|12|15|
|Nu0p plain|6|33|2|19|15|
|Nu0p mtp|6|37|0|17|15|
|Satellitedown plain|8|30|5|17|15|
|Satellitedown mtp|8|34|5|13|15|
|OBLITERATED plain|0|30|19|11|15|
|OBLITERATED mtp|2|33|18|7|15|
|Masterissix plain|11|24|7|18|15|
|Masterissix mtp|6|29|10|15|15|
|Qwen3.6|43|0|0|17|14|
|ISTA Flash|47|0|0|13|15|

- "Cut off" means the reply hit its limit, or the saved text was too short to judge. We count it as unknown, not wrong.
- Satellitedown MTP and both OBLITERATED setups first scored 0 of 5 for facts. All of them had found 15 of 15. The code box around the answer caused the zeros.

## Memory and heat

|Setup|Card memory, MiB|PC memory, MiB|Peak °C|
|---|---:|---:|---:|
|UD-IQ4_NL MTP|10,701|51,957|69|
|Nu0p plain|10,711|55,783|69|
|Nu0p mtp|10,713|55,841|69|
|Satellitedown plain|10,709|55,702|69|
|Satellitedown mtp|10,713|55,682|69|
|OBLITERATED plain|10,711|55,754|69|
|OBLITERATED mtp|10,713|55,699|69|
|Masterissix plain|10,711|55,646|69|
|Masterissix mtp|10,715|55,703|69|
|Qwen3.6|10,597|39,641|65|
|ISTA Flash|10,773|93,425|67|

These are readings for the whole PC, so other apps are included. Divide MiB by 1,024 for the GB figures in the charts.

## Old engine and new engine

| Setup | Coding | Writing | Document | Average |
|---|---:|---:|---:|---:|
| ik_llama.cpp, IQ4_XS | 28.82 | 28.89 | 23.84 | 27.07 |
| Strata, UD-IQ4_NL | 58.14 | 58.10 | 56.78 | 57.67 |
| Strata + MTP, UD-IQ4_NL | 71.98 | 67.59 | 66.35 | 68.60 |

Tokens per second at a 32K context. The average is a geometric mean. All three passed 10/10 tool, 3/3 fact and 5/5 code checks. The model files differ, so this compares whole setups, not only engines. A separate test day explains the small differences from the first table.

## Longer documents (UD-IQ4_NL MTP)

| Context | Document tokens | Wait for first word | Writing speed | Facts |
|---|---:|---:|---:|---:|
| 32K | 29,527 | 33.5 s | 63.1 | 3/3 |
| 48K | 44,267 | 51.0 s | 62.2 | 3/3 |
| 64K | 59,017 | 69.0 s | 61.9 | 3/3 |
| 80K | 73,757 | 89.1 s | 59.3 | 3/3 |
| 96K | 88,507 | 110.6 s | 61.1 | 3/3 |
| 112K | 103,247 | 132.3 s | 57.3 | 3/3 |
| 128K | 117,997 | 156.7 s | 55.5 | 3/3 |

A stricter 128K test ran twice with about 117,900 tokens. The first run found 5/5 facts at 56.9 tokens/s: 161.2 s for the first word, then 0.48 s for a follow-up. The second run scored 0/5 because the reply was inside a code box, the same scoring problem as before.

Later tests went up to 256K: [long documents and chats](LONG-DOCUMENTS-AND-CHATS.md).

## Two chats at once (UD-IQ4_NL)

A chat with a 40K history, a 12K side request, then a follow-up:

| Setup | Total time | Main chat speed | Next reply starts after |
|---|---:|---:|---:|
| Old engine | 319.1 s | 3.5 | 1.65 s |
| 96K, one at a time | **71.8 s** | 57.9 | 0.68 s |
| 96K, two at once | 104.5 s | 13.3 | 0.76 s |
| 128K, one at a time | 71.9 s | 53.9 | 0.70 s |
| 128K, two at once | 76.7 s | 17.0 | 0.45 s |

"One at a time" finished sooner. "Two at once" let both answers appear together. Batched MTP was slower, and its first 128K start crashed. A later setup ran three chats with MTP at 128K without a crash: [see the tests](LONG-DOCUMENTS-AND-CHATS.md).

## Harder puzzles, thinking off and on

24 puzzles, one try each, with a limit of 2,048 tokens per reply:

| Model | Right, off | Cut off, off | Right, on | Cut off, on |
|---|---:|---:|---:|---:|
| Nu0p MTP | 11 | 6 | 14 | 8 |
| UD-IQ4_NL MTP | 11 | 7 | 12 | 11 |
| Qwen3.6 | 3 | 21 | 1 | 18 |
| ISTA Flash | 3 | 21 | 17 | 2 |

Many replies ran out of room, above all for Qwen3.6. This is an early result, not a ranking.

We then retried the cut-off replies of two models with a limit of 4,096 tokens:

| Model | Thinking | Right at first | Retried | Right on retry | Total | Still cut off |
|---|---|---:|---:|---:|---:|---:|
| Nu0p MTP | off | 11 | 6 | 1 | 12 | 2 |
| Nu0p MTP | on | 14 | 8 | 5 | 19 | 1 |
| Unsloth XS | off | 14 | 7 | 4 | 18 | 0 |
| Unsloth XS | on | 15 | 7 | 4 | 19 | 0 |

## How we tested

- **PC:** GTX 1080 Ti 11 GB, two older server processors, 125 GiB usable memory, CUDA 12.9, Unraid.
- **Engine:** [Strata v0.2.29](https://github.com/Niko1221/Strata/tree/v0.2.29), built separately for each model type.
- **Settings:** one setup at a time, the same questions, temperature 0, a 65,536-token window and thinking off, unless a section says otherwise.
- **Code:** each program was run against test cases in an isolated space.
- **Not tested:** Orca Flash failed while being prepared, so it has no score.
