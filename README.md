<p align="center">
  <img src="images/banner.svg" alt="Big AI. Old graphics card. 2.5x faster after changing the engine, 15 of 15 coding tasks solved by the best model, about 175 book pages read in one go">
</p>

<p align="center">
  <b><a href="#-how-it-works">How it works</a></b> &nbsp;•&nbsp;
  <b><a href="#-which-model-should-i-pick">Pick a model</a></b> &nbsp;•&nbsp;
  <b><a href="docs/TRY-IT.md">Try it yourself</a></b> &nbsp;•&nbsp;
  <b><a href="docs/RESULTS.md">All the numbers</a></b> &nbsp;•&nbsp;
  <b><a href="#-word-list">Word list</a></b>
</p>

# Run a big AI at home on an old graphics card

Can a 2017 graphics card still run a modern AI, at home, with no monthly fee? **Yes.** This page shows what we found, in plain language.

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

## 🚀 Next steps

- 🛠️ [Try it yourself](docs/TRY-IT.md): what you need and the steps
- 📊 [All the numbers](docs/RESULTS.md): 11 setups, test method and limits
- 📄 [Results file](data/results.csv): opens in Excel
- 💬 Tested another old card? [Share your results](https://github.com/kreddad/strata-unraid-benchmark/issues)
