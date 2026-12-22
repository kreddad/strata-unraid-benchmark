<p align="center">
  <img src="images/banner.svg" alt="GTX 1080 Ti local AI benchmark: 72 tokens per second. 2.5x faster after changing the engine, 15 of 15 coding tasks solved by the best model, about 175 book pages read in one go">
</p>

<p align="center">
  <b><a href="#-how-it-works">How it works</a></b> &nbsp;•&nbsp;
  <b><a href="#-which-model-should-i-pick">Pick a model</a></b> &nbsp;•&nbsp;
  <b><a href="docs/TRY-IT.md">Try it yourself</a></b> &nbsp;•&nbsp;
  <b><a href="docs/RESULTS.md">All the numbers</a></b> &nbsp;•&nbsp;
  <b><a href="#-problems-we-hit-and-what-we-solved">Problems solved</a></b> &nbsp;•&nbsp;
  <b><a href="#-word-list">Word list</a></b>
</p>

# GTX 1080 Ti Local AI Benchmark: 72 tokens/s with Qwen4 35B on 11 GB

### Strata vs ik_llama.cpp on a 2017 graphics card: speed, correct code, memory and long documents

Can a GTX 1080 Ti still run a modern AI, at home, with no monthly fee? **Yes.** This page shows what we found, in plain language.

| Compare with your GPU | GTX 1080 Ti result |
|---|---|
| Card | 11 GB VRAM, Pascal (compute 6.1), 2017 |
| Best speed, Qwen4 35B (Nu0p, Q4_K_M, MTP) | **72.3 tokens/s** |
| Same model with a 60K-token document | **62.5 tokens/s** |
| Best code score, Qwen3.8 Flash Next (ISTA, IQ3_XXS) | **15 of 15** at 35.0 tokens/s |
| Card temperature at peak | 69 °C |
| Rest of the PC | 2 × Xeon E5-2660 v4, 125 GB usable memory |

These models are split between the card and PC memory, so your processor and memory change the result too. More GPUs: [Strata community benchmarks](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/COMMUNITY_BENCHMARKS.md).

> **New to this?** AI speed is counted in **tokens per second**. A token is a small piece of text, about ¾ of an English word.

## 🔧 How it works

![Diagram: a question goes to the graphics card, which works together with PC memory to produce the answer](images/how-it-works.svg)

The model is too big for the graphics card alone. A program called [Strata](https://github.com/Niko1221/Strata) keeps the busiest parts on the card and the rest in normal PC memory.

**Our PC:** GTX 1080 Ti with 11 GB, two older Xeon processors, 125 GB of memory, running Unraid (a home server system).

## ⚡ The same PC got much faster

![Bar chart: old engine 27, Strata 58, Strata with MTP 69 tokens per second](images/engine-speed.svg)

We bought no new parts. We changed the engine, then turned on **MTP**, a trick where the AI guesses several words ahead and keeps the good guesses.

## 🎯 Fast is not the same as right

![Two bar charts. Speed: Nu0p 72.3, Original Qwen4 65.9, Qwen3.6 38.9, ISTA Flash 35.0 tokens per second. Working code: Nu0p 9, Original Qwen4 10, Qwen3.6 12, ISTA Flash 15 out of 15](images/speed-vs-correct.svg)

## 🧠 Smarter can need more memory

![Bar chart of peak memory: Nu0p 55, Original Qwen4 51, Qwen3.6 39, ISTA Flash 91 GB, on a PC with 125 GB](images/memory.svg)

ISTA Flash leaves little room for other apps. These are readings for the whole PC, not only the AI.

## 🤖 Which model should I pick?

![Four cards. Nu0p: 72 tokens per second, 9 of 15 code tasks, 55 GB. ISTA Flash: 35, 15 of 15, 91 GB. Qwen3.6: 39, 12 of 15, 39 GB. Original Qwen4: 66, 10 of 15, 51 GB](images/which-model.svg)

Nu0p is an "uncensored" version made by the community: it is changed to refuse less. Check its answers and use it with care.

All four picked the right tool in 20 of 20 tests, which matters if you want an AI that uses other apps.

## 📖 Long documents make you wait

![Line chart: the wait before the first word grows from 33 seconds at 30K tokens to 2 minutes 37 seconds at 118K tokens](images/waiting.svg)

The AI must read the whole document before it answers. After that it is quick: in our chat test with a 40,000-token history, the next reply started in under one second.

## 💭 Does "thinking" help?

![Bar chart of right answers out of 24, thinking off then on: Nu0p 11 and 14, Original Qwen4 11 and 12, Qwen3.6 3 and 1, ISTA Flash 3 and 17](images/thinking.svg)

Some models can work through a problem before they answer. ISTA Flash improved a lot. Low scores here do not always mean a weak model, because many replies hit our length limit before the final answer.

## 🔍 A mistake we learned from

![Stacked bar chart of 60 puzzle answers per model, split into right in the exact format, right with extra words, cut off, and wrong](images/reasoning.svg)

Our first scoring wanted only a number, such as `17`. If a model wrote `**17**` or added an explanation, it got zero. We checked the saved replies again, and many "failures" were right answers with extra words.

The same thing happened with long documents: three setups first scored 0 of 5, but they **had found all the facts**. **Lesson: read the answers, not only the score.**

## ⚠️ What to watch out for

- This is **one PC**. Yours will give different numbers.
- The tests are small and home-made. They are not an IQ test or an official ranking.
- We tested documents up to about 118,000 tokens. We make no claim beyond that.
- Two chats at once worked, but each one ran slower.
- One experimental setting (batched MTP with a 128K window) crashed at its first start. We do not recommend it.

## 🧩 Problems we hit, and what we solved

| Problem | Result | What we did |
|---|---|---|
| The old engine wrote only 27 tokens/s | ✅ Solved | Moved to Strata with MTP: 69 tokens/s in the same kind of test |
| CUDA 13 dropped GTX 10 cards | ✅ Solved | Built Strata with CUDA 12.9 for compute 6.1 ([settings](docs/TRY-IT.md)) |
| Right answers were scored as wrong | ✅ Solved | Checked the saved replies again and published both scores |
| The older engine kept restarting while busy | ✅ Solved | Our 3-second health check was too short. It now waits 15 seconds |
| A second chat was very slow | 🟡 Better | The same two-chat test went from 319 to 72 seconds, one chat at a time |
| Long wait on a big document | 🟡 Better | The first read of 118K tokens still takes 2 min 37 s. Follow-ups are quick |
| Many "thinking" replies were cut off | ❌ Open | The test needs a higher limit than 2,048 tokens |
| Batched MTP crashed at 128K | ❌ Open | Cause unknown. We leave it off |
| Orca Flash could not be tested | ❌ Open | Its download failed our file check |
| 192K and 256K documents | ❌ Not tested | No claim yet |

**Did it work overall?** Yes. The same PC is about 2.5x faster than before. The main trade-off is still open: the fastest model is not the most correct one, and the most correct one needs much more memory.

## 📚 Word list

| Word | Meaning |
|---|---|
| **Model** | The AI's "brain", stored as a very large file |
| **Token** | A small piece of text, about ¾ of a word |
| **Tokens per second** | How fast the AI writes |
| **Graphics card memory (VRAM)** | Small, very fast memory on the graphics card |
| **PC memory (RAM)** | The computer's normal, larger memory |
| **Context** | How much text the AI can keep in mind at once |
| **Engine** | The program that runs the model |
| **MTP** | Guessing several tokens ahead to write faster |
| **Uncensored / abliterated** | A model changed so that it refuses less |

## 🔗 Software and models we used

Thank you to the people who made these. If they help you, give their projects a ⭐.

| Software | What it did here |
|---|---|
| [Strata](https://github.com/Niko1221/Strata/tree/v0.2.29) v0.2.29 (MIT) | The fast engine in most of these tests |
| [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) (MIT) | The old engine we compared with |
| [CUDA 12.9 container](https://hub.docker.com/r/nvidia/cuda) | Building Strata for the GTX 1080 Ti |
| [Unraid](https://unraid.net) and [Docker](https://www.docker.com) | Running the server and the tests |

| Model in our tests | Download page |
|---|---|
| Original Qwen4 (UD-IQ4_NL) | [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), made from [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| Nu0p | [Nu0p/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/Nu0p/Qwen4-35B-A3B-abliterated-GGUF) |
| Satellitedown | [satellitedown/Qwen4-35B-A3B-Abliterated-GGUF](https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF) |
| OBLITERATED | [dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF](https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF) |
| Masterissix | We could not find its page when we wrote this |
| Qwen3.6 | [Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B), files by [Unsloth](https://huggingface.co/unsloth) |
| ISTA Flash (IQ3_XXS) | [ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |

**Also useful:** [another Strata test with two GTX 1080 Ti cards](https://github.com/Niko1221/Strata/issues/8938).

**Our other GTX 1080 Ti post:** [48 local models, plus image, video and 3D](https://github.com/kreddad/home-ai-server-benchmarks), measured before we moved to Strata.

## 💬 We want your feedback

- **Have another GPU?** [Post your result](https://github.com/kreddad/strata-unraid-benchmark/issues/new?template=gpu-result.yml), so people can compare cards.
- **Found a mistake, or know a fix for an open problem?** [Tell us](https://github.com/kreddad/strata-unraid-benchmark/issues/new).
- **What should we test next?** Longer documents, longer thinking, or another model?

**More:** [Try it yourself](docs/TRY-IT.md) · [All the numbers](docs/RESULTS.md) · [Results file for Excel](data/results.csv)
