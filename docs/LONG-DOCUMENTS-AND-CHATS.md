# GTX 1080 Ti: long documents and several chats

[← Back to the simple guide](../README.md) · [Data: every request](../data/chats.csv) · [Data: card memory](../data/context_memory.csv)

**Short answer:** use 128K. It ran three chats at once. Use 256K only if you need one huge document at a time.

| | 128K | 160K | 192K | 256K |
|---|---|---|---|---|
| Does it run on 11 GB? | ✅ Yes | ❌ Did not start | ❌ Requests failed | ✅ Yes |
| Chats answered together | 3 | – | – | 1, others wait |
| Longest text that passed | 130,631 tokens | – | – | 261,703 tokens |
| Do we use it every day? | ✅ Yes | No | No | No, test only |

## Why 160K and 192K failed

![Diagram of graphics card memory at 128K, 160K, 192K and 256K](../images/context-memory.svg)

Every chat gets its own space on the card, sized for the full context. We asked for three chats each time.

- **160K:** three chats took 5.75 GB. The engine then had only 0.10 GB for the busiest parts of the model and reported that it needed about 925 MiB more.
- **192K:** only two chats fit. The engine started, but it ran out of memory when it tried to read a prompt.
- **256K:** only one chat fits, so the engine turned sharing off by itself. That left enough room.

160K or 192K might work with a single chat. **We did not test that.** All these tests had picture reading turned off.

## Reading one huge document

![Bar chart of the wait for the first word at 128K and 256K](../images/longest-read.svg)

| Model | Setting | Tokens read | First word | Finished | Found all 3 codes |
|---|---|---:|---:|---:|---|
| Nu0p | 128K | 130,630 | 253.6 s | 256.6 s | ✅ |
| Unsloth XS | 128K | 130,631 | 243.6 s | 246.4 s | ✅ |
| Nu0p | 256K | 261,703 | 409.0 s | 412.1 s | ✅ |
| Unsloth XS | 256K | 261,699 | 486.9 s | 490.0 s | ✅ |

At 256K, each token was read faster than at 128K. One likely reason is that only one chat was using card memory. We have not proved it.

## Short chats together

![Timeline of one, two and three chats](../images/three-chats.svg)

Measured on our everyday server at 128K, with questions of about 135 tokens:

| Chats | Nu0p: first words | Nu0p: all done | Unsloth XS: first words | Unsloth XS: all done |
|---:|---|---:|---|---:|
| 1 | 1.2 s | 5.7 s | 1.1 s | 3.7 s |
| 2 | 1.3 and 2.8 s | 10.3 s | 1.1 and 2.3 s | 8.5 s |
| 3 | 1.3, 2.7 and 4.2 s | 13.5 s | 1.2, 2.4 and 3.7 s | 12.0 s |

All answers were right. The benefit is that nobody stares at an empty screen. The total work does not get faster.

## Long documents together

![Timeline of three long documents waiting in line](../images/long-queue.svg)

| Setting | Documents | Nu0p: right | Unsloth XS: right |
|---|---|---|---|
| 128K | 2 × 65,000 tokens | ⚠️ 1 of 2 | 2 of 2 |
| 128K | 3 × 43,000 tokens | 3 of 3 | 3 of 3 |
| 256K | 2 × 131,000 tokens | 2 of 2 | 2 of 2 |
| 256K | 3 × 87,000 tokens | 3 of 3 | 3 of 3 |

The answers did not overlap in any of these runs. An earlier test used three 31,000-token texts and asked for one code repeated exactly 12 times. Nu0p passed 3 of 3 and Unsloth XS 0 of 3. That test did not save the replies, so we cannot tell a lost code from a wrong count. **Check important answers yourself.**

## A simple rule for sharing

| People using it | Keep each document under |
|---:|---:|
| 1 | about 128K tokens |
| 2 | about 64K tokens |
| 3 | about 42K tokens |

This is our advice to keep the wait short, based on the sizes we tested. The server does not enforce it.

## What this test does not show

The text was simple filler with three hidden codes. Finding them is easier than understanding a long report. Run it yourself with [`context_probe.py`](../scripts/context_probe.py).
