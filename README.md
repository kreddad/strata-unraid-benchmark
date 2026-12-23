<p align="center">
  <img src="images/banner.svg" alt="GTX 1080 Ti in 2026: a 35B AI at 72 tokens per second. 2.5x faster after changing the engine, 15 of 15 coding tasks solved by the best model, 256K tokens read in one go, 3 chats answered together">
</p>

<p align="center">
  <b><a href="#-how-it-works">How it works</a></b> &nbsp;•&nbsp;
  <b><a href="#-which-model-should-i-pick">Pick a model</a></b> &nbsp;•&nbsp;
  <b><a href="docs/TRY-IT.md">Try it yourself</a></b> &nbsp;•&nbsp;
  <b><a href="docs/RESULTS.md">All the numbers</a></b> &nbsp;•&nbsp;
  <b><a href="docs/LONG-DOCUMENTS-AND-CHATS.md">Long documents</a></b> &nbsp;•&nbsp;
  <b><a href="docs/OUR-SERVER.md">Our server</a></b> &nbsp;•&nbsp;
  <b><a href="#-problems-we-hit-and-what-we-solved">Problems solved</a></b> &nbsp;•&nbsp;
  <b><a href="#-word-list">Word list</a></b>
</p>

# GTX 1080 Ti in 2026: This 2017 GPU Runs a 35B AI at 72 Tokens/s 🔥

### 2.5x faster on the same 11 GB card: real tests of Qwen4 35B, 256K documents and three chats at once

Can a GTX 1080 Ti still run a modern AI, at home, with no monthly fee? **Yes.** This page shows what we found, in plain language.

| Compare with your GPU | GTX 1080 Ti result |
|---|---|
| Card | 11 GB VRAM, Pascal (compute 6.1), 2017 |
| Best speed, Qwen4 35B (Nu0p, Q4_K_M, MTP) | **72.3 tokens/s** |
| Same model with a 60K-token document | **62.5 tokens/s** |
| Best code score, Qwen3.8 Flash Next (ISTA, IQ3_XXS) | **15 of 15** at 35.0 tokens/s |
| Longest text it read in one go | **261,703 tokens** (about 390 book pages), first word after 6 min 49 s |
| Chats answered at the same time | **3**, with up to 128K tokens of context |
| Card temperature at peak, speed tests | 69 °C |
| Rest of the PC | Two older server processors, 125 GB usable memory |

These models are split between the card and PC memory, so your processor and memory change the result too. More GPUs: [Strata community benchmarks](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/COMMUNITY_BENCHMARKS.md).

> **New to this?** AI speed is counted in **tokens per second**. A token is a small piece of text, about ¾ of an English word.

![Animated table of four models. Nu0p: 72.3 tokens per second, 9 of 15 code tasks, 43 of 60 puzzle tries, 55 GiB of PC memory. Original Qwen4: 65.9, 10, 30, 51. Qwen3.6: 38.9, 12, 43, 39. ISTA Flash: 35.0, 15, 47, 91](images/models-compared.gif)

<details>
<summary><b>🔬 Show the full details for these four models</b></summary>

| | Nu0p | Original Qwen4 | Qwen3.6 | ISTA Flash |
|---|---:|---:|---:|---:|
| Coding, tokens/s | **72.3** | 65.9 | 38.9 | 35.0 |
| Writing, tokens/s | **66.6** | 64.6 | 33.9 | 27.4 |
| With a 16K-token document, tokens/s | **62.9** | 60.8 | 10.6 | 28.7 |
| With a 60K-token document, tokens/s | **62.5** | 59.0 | 3.9 | 27.7 |
| Code tasks solved, of 15 | 9 | 10 | 12 | **15** |
| Tool calls right, of 20 | 20 | 20 | 20 | 20 |
| Puzzle tries right, of 60 (extra words allowed) | 43 | 30 | 43 | **47** |
| Good MTP guesses | 78% | 79% | 74% | 71% |
| Card memory used, GiB | 10.5 | 10.5 | 10.3 | 10.5 |
| PC memory used, GiB | 54.5 | 50.7 | **38.7** | 91.2 |
| Hottest card temperature | 69 °C | 69 °C | 65 °C | 67 °C |

**How we tested:** one model at a time, the same questions, temperature 0, a 65,536-token window, thinking off, Strata v0.2.29. Every program the AI wrote was run against test cases. All 11 setups are in [All the numbers](docs/RESULTS.md).

</details>

## 🔧 How it works

![Diagram: a question goes to the graphics card, which works together with PC memory to produce the answer](images/how-it-works.svg)

The model is too big for the graphics card alone. A program called [Strata](https://github.com/Niko1221/Strata) keeps the busiest parts on the card and the rest in normal PC memory.

**Our PC:** GTX 1080 Ti with 11 GB, two older server processors, 125 GB of memory, running Unraid (a home server system).

## ⚡ The same PC got much faster

![Animation of three engines writing a 500-token answer, drawn from their measured average speeds. The old engine needs 18.5 seconds, Strata 8.7 seconds and Strata with MTP 7.3 seconds](images/engine-race.gif)

We bought no new parts. We changed the engine, then turned on **MTP**, a trick where the AI guesses several words ahead and keeps the good guesses.

| Tokens per second | Coding | Writing | Document | Average | Compared with before |
|---|---:|---:|---:|---:|---:|
| Old engine (ik_llama.cpp, IQ4_XS file) | 28.8 | 28.9 | 23.8 | 27.1 | 1.0x |
| Strata (UD-IQ4_NL file) | 58.1 | 58.1 | 56.8 | 57.7 | 2.1x |
| **Strata + MTP** (UD-IQ4_NL file) | **72.0** | **67.6** | **66.4** | **68.6** | **2.5x** |

The model files were slightly different, so part of the gain may come from the file. We want to test this again with one file.

<details>
<summary>Show it as a simple chart</summary>

![Bar chart: old engine 27, Strata 58, Strata with MTP 69 tokens per second](images/engine-speed.svg)

</details>

![Bar chart of coding speed without and with MTP: Nu0p 61.8 to 72.3, Masterissix 61.9 to 66.7, Satellitedown 62.1 to 66.6, OBLITERATED 63.9 to 67.1 tokens per second](images/mtp.svg)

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

**How big can it go?** We filled the memory almost to the top and hid three codes in the text. Both models found all three.

![Bar chart of the wait before the first word. At 128K: Unsloth XS 4 min 4 s, Nu0p 4 min 14 s. At 256K: Nu0p 6 min 49 s, Unsloth XS 8 min 7 s](images/longest-read.svg)

**The surprise:** 256K worked, but the smaller 160K and 192K settings failed. The reason is how the card's memory is shared:

![Diagram of graphics card memory. 128K: three chats fit and 2.1 GB is free, works. 160K: three chats leave 0.6 GB, did not start. 192K: two chats leave 1.4 GB, failed. 256K: one chat leaves 2.2 GB, works one at a time](images/context-memory.svg)

We use **128K** every day. The 256K setup was a test, with one chat at a time and picture reading turned off. [More about long documents](docs/LONG-DOCUMENTS-AND-CHATS.md)

## 👥 Three chats at once

![Animated replay of three chats at once. First words arrive after 1.3, 2.7 and 4.2 seconds and all three finish after about 13.5 seconds. One chat alone finishes after 5.7 seconds](images/three-chats-live.gif)

With three short questions, everyone saw the first words within about 4 seconds. Long documents are different: the card reads them one after another, so the third person waited over 4 minutes.

| Test (Nu0p, 128K context) | First word | Last answer done |
|---|---:|---:|
| 1 short question | 1.2 s | 5.7 s |
| 2 short questions together | 1.3 to 2.8 s | 10.3 s |
| 3 short questions together | 1.3 to 4.2 s | 13.5 s |
| 3 long documents together (about 43,000 tokens each, on a test copy) | 1 min 19 s to 4 min 10 s | 4 min 14 s |

<details>
<summary>Show the one, two and three chat timeline</summary>

![Timeline of one, two and three chats at once. Three chats start answering after 1.3, 2.7 and 4.2 seconds and all finish after about 13.5 seconds](images/three-chats.svg)

</details>

## 💭 Does "thinking" help?

![Bar chart of right answers out of 24, thinking off then on: ISTA Flash 3 and 17, Unsloth XS 18 and 19, Nu0p 12 and 19, Original Qwen4 11 and 12, Qwen3.6 3 and 1. Unsloth XS and Nu0p include a second try](images/thinking.svg)

Some models can work through a problem before they answer. ISTA Flash improved a lot. Many other replies hit our length limit before the final answer, so we gave two models a second try with more room. Nu0p went from 14 to 19, and Unsloth XS from 15 to 19. The other three did not get a second try, so do not compare the totals directly.

## 🐣 Can a tiny AI on the processor help?

![Stacked bar chart of 16 server messages. Qwen3 4B: 10 right, 0 missed problems, 4 false alarms. Qwen3 1.7B: 9 right, 3 missed. LFM2.5 1.2B: 7 right, 5 missed. Gemma 3 1B: 7 right, 4 missed](images/cpu-helper.svg)

A little, for small jobs. The best one still gave false alarms, and it needed over 8 minutes to read a 7,800-token text. We keep simple rules for the important warnings. [All the small-model tests](docs/MORE-MODELS.md)

## 🏠 How our server is put together

![Diagram: your apps talk to a front door, which sends up to three chats to Local N0 or Local XS on the graphics card. A small CPU helper runs separately](images/our-server.svg)

[See the details and example settings](docs/OUR-SERVER.md)

## 🔍 A mistake we learned from

![Stacked bar chart of 60 puzzle answers per model, split into right in the exact format, right with extra words, cut off, and wrong](images/reasoning.svg)

Our first scoring wanted only a number, such as `17`. If a model wrote `**17**` or added an explanation, it got zero. We checked the saved replies again, and many "failures" were right answers with extra words.

The same thing happened with long documents: three setups first scored 0 of 5, but they **had found all the facts**. **Lesson: read the answers, not only the score.**

## ⚠️ What to watch out for

- This is **one PC**. Yours will give different numbers.
- The tests are small and home-made. They are not an IQ test or an official ranking.
- The long-document test checks if the AI can **find** three codes in simple filler text. It does not prove that it understands a real book.
- One long test gave a wrong answer: Nu0p, with two 65,000-token documents at the same time, got one of the two wrong.
- More chats at once means each one runs slower.
- We tested three chats with documents of 43,000 tokens each at 128K. We did not test three full 128K documents together.

## 🧩 Problems we hit, and what we solved

| Problem | Result | What we did |
|---|---|---|
| The old engine wrote only 27 tokens/s | ✅ Solved | Moved to Strata with MTP: 69 tokens/s in the same kind of test |
| CUDA 13 dropped GTX 10 cards | ✅ Solved | Built Strata with CUDA 12.9 for compute 6.1 ([settings](docs/TRY-IT.md)) |
| Right answers were scored as wrong | ✅ Solved | Checked the saved replies again and published both scores |
| The older engine kept restarting while busy | ✅ Solved | Our 3-second health check was too short. It now waits 15 seconds |
| A second chat was very slow | 🟡 Better | The same two-chat test went from 319 to 72 seconds, one chat at a time |
| Long wait on a big document | 🟡 Better | The first read of 118K tokens still takes 2 min 37 s. Follow-ups are quick |
| The front door let only one chat in | ✅ Solved | It stayed locked for the whole answer. Now it locks only while picking a model, so 3 chats can run |
| 160K did not start | ✅ Explained | Three chats left too little room for the model. Use 128K, or 256K with one chat |
| 192K started, but every request failed | ✅ Explained | The same cause: no room left to read the text |
| Many "thinking" replies were cut off | 🟡 Better | We retried 28 of them with a 4,096 limit. Only 3 were still cut off |
| Three chats with MTP crashed at 128K in our first try | 🟡 Works now | A later setup passed all its short-chat tests. We never found the cause of the first crash |
| One wrong answer with two long documents (Nu0p) | ❌ Open | It happened once. We have not repeated the test |
| Orca Flash could not be tested | ❌ Open | Its download failed our file check |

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
| [llama.cpp](https://github.com/ggml-org/llama.cpp) (MIT) | The small-model and quick speed tests |
| [CUDA 12.9 container](https://hub.docker.com/r/nvidia/cuda) | Building Strata for the GTX 1080 Ti |
| [Unraid](https://unraid.net) and [Docker](https://www.docker.com) | Running the server and the tests |

| Model in our tests | Download page |
|---|---|
| Original Qwen4 (UD-IQ4_NL) | [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), made from [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| Unsloth XS (UD-IQ4_XS) | The same Unsloth page, a slightly different file size |
| Nu0p | [Nu0p/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/Nu0p/Qwen4-35B-A3B-abliterated-GGUF) |
| Satellitedown | [satellitedown/Qwen4-35B-A3B-Abliterated-GGUF](https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF) |
| OBLITERATED | [dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF](https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF) |
| Masterissix | We could not find its page when we wrote this |
| Qwen3.6 | [Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B), files by [Unsloth](https://huggingface.co/unsloth) |
| ISTA Flash (IQ3_XXS) | [ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |

**Also useful:** [another Strata test with two GTX 1080 Ti cards](https://github.com/Niko1221/Strata/issues/8938).

**Our other GTX 1080 Ti post:** [48 local models, plus image, video and 3D](https://github.com/kreddad/home-ai-server-benchmarks), measured before we moved to Strata.

## 🚀 What is next

<img align="right" width="260" src="images/robot-idea.gif" alt="Animation of a small robot waving, with the words: my next idea, an AI robot. Only an idea for now">

This is a spare-time project, and there is more to discover.

- 🏠 **Goal:** make the Home Assistant AI at home 100% local and independent.
- 🤖 **Next idea:** build a small robot with local AI, as an experiment. It is only an idea for now.

What should the robot do first? [Tell us](https://github.com/kreddad/strata-unraid-benchmark/issues/new).

<br clear="right">

## 💬 We want your feedback

- **Have another GPU?** [Post your result](https://github.com/kreddad/strata-unraid-benchmark/issues/new?template=gpu-result.yml), so people can compare cards.
- **Found a mistake, or know a fix for an open problem?** [Tell us](https://github.com/kreddad/strata-unraid-benchmark/issues/new).
- **Want to help?** Read [how to contribute](CONTRIBUTING.md).

**What we want to test next:** the old and new engine with the same model file, three full-size documents together, 256K with real books, and a longer thinking limit for every model.

**More:** [Try it yourself](docs/TRY-IT.md) · [All the numbers](docs/RESULTS.md) · [More models](docs/MORE-MODELS.md) · [Data files](data) · [What changed](CHANGELOG.md)

**License:** [MIT](LICENSE) for this page, its charts, data and scripts. The software and models we link to have their own licenses.
