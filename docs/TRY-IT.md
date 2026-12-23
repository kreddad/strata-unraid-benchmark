# Try it yourself on a GTX 1080 Ti

[← Back to the simple guide](../README.md)

This part needs some comfort with a command line. Set aside an afternoon for it.

## 1. Check your PC

| Part | What we used | What to know |
|---|---|---|
| Graphics card | GTX 1080 Ti, 11 GB | Older NVIDIA GTX 10 cards need **CUDA 12**, not CUDA 13 |
| PC memory | 125 GB | Our whole PC peaked at 39–55 GB with the smaller models, and 91 GB with ISTA Flash |
| Disk | SSD | Leave plenty of room. Our working folder for one model was about 56 GB |
| System | Unraid with Docker | Docker keeps the tests apart from your other apps |

## 2. Follow the steps

```mermaid
flowchart TD
    A[Check memory and disk space] --> B[Build Strata for your card]
    B --> C[Download and prepare one model]
    C --> D[Start it on a private test address]
    D --> E{Does a simple chat work?}
    E -- No --> F[Read the log, fix one thing] --> D
    E -- Yes --> G[Test speed and real tasks]
    G --> H{Better than what you have?}
    H -- Yes --> I[Switch, and keep the old setup as a backup]
    H -- No --> J[Keep your old setup]
```

1. **Build Strata.** Follow its [installation guide](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/SOURCE_INSTALL.md) and its [older graphics card notes](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/OLDER_GPUS.md). We used version 0.2.29.
2. **Prepare a model.** Follow the [Qwen4 guide](https://github.com/Niko1221/Strata/blob/v0.2.29/docs/QWEN4_35B.md). Model files must be converted first.
3. **Start small.** Use one chat and a 32K context. Raise it only after that works. On an 11 GB card, 128K was our limit for three chats ([why](LONG-DOCUMENTS-AND-CHATS.md)).
4. **Test your own tasks.** Your real work tells you more than our charts.

<details>
<summary><b>The exact build settings we used for Qwen4 on a GTX 1080 Ti</b></summary>

Built inside `nvidia/cuda:12.9.1-devel-ubuntu24.04`:

```text
-DSTRATA_BUILD_TESTS=OFF
-DSTRATA_ENABLE_CUDA=ON
-DSTRATA_NATIVE_EXPERTS=ON
-DSTRATA_EXPERIMENTAL_SM60=ON
-DCMAKE_CUDA_ARCHITECTURES=61
-DSTRATA_GEOMETRY=q4_lite
```

Start options. Replace each `/models/...` path with your own prepared files:

```text
--pack /models/pack
--native /models/trunk.gguf
--native-dense-gguf /models/trunk.gguf
--ple-gguf /models/model-shard-2.gguf
--expert-profile /models/profile.bin
--expert-cache auto
--prefill 4096
--max-context 32768
--kv int8
--spec 2
--vram-reserve-mib 512
--mtp /models/mtp/rt
```

Other models need a different build geometry.

Complete example files: [Local N0](../configs/local-n0.example.json), [Local XS](../configs/local-xs.example.json) and [Docker Compose](../configs/docker-compose.example.yml). They use 128K and three chats, so start with the smaller numbers above.

</details>

## 3. Stay safe

- Keep the test on `127.0.0.1`, so only your own PC can reach it.
- Save a copy of your settings before you change anything.
- Do not stop apps while they are working.
- Stop if the card passes 85 °C. Ours peaked at 69 °C.
- Keep the old setup until the new one has worked for several days.

## 4. If something goes wrong

| Problem | First thing to check |
|---|---|
| The graphics card is not used | Was Strata built for your card, with CUDA 12? |
| It runs out of memory | Close other apps, then lower the context |
| Long wait before the first word | Normal for a long document. See the [waiting chart](../README.md#-long-documents-make-you-wait) |
| It restarts while answering | Your health check may be too short. A busy engine took more than 3 seconds to reply on our PC, so we now wait 15 |
| A test says 0, but the answer looks right | The scoring may be too strict. Read the saved answer |

## 5. Optional: test long documents and several chats

[`context_probe.py`](../scripts/context_probe.py) hides three codes in filler text and asks for them back. It needs only Python 3 and works with any OpenAI-style server:

```sh
python scripts/context_probe.py --url http://127.0.0.1:18103 --model local-main --chats 3 --short
python scripts/context_probe.py --url http://127.0.0.1:18103 --model local-main --context 32768 --chats 1
```

A 256K test kept our card busy for about 7 minutes, so start small.

## 6. Optional: run a puzzle test

[`reasoning_probe.py`](../scripts/reasoning_probe.py) asks 24 puzzles, with thinking off and then on. It is an earlier version of the script behind our thinking chart: the puzzles are the same, but the final scoring was stricter.

Check the script without any AI:

```sh
python scripts/reasoning_probe.py check
```

Then, on Linux, with your AI server on port 18100:

```sh
mkdir output
docker run --rm --network host --read-only --cap-drop ALL \
  --security-opt no-new-privileges --memory 512m \
  -v "$PWD/scripts/reasoning_probe.py:/probe.py:ro" -v "$PWD/output:/out" \
  python:3.12-slim python -B /probe.py YOUR_MODEL_NAME
```

Use a new, empty `output` folder for each model.

To redraw the pictures after editing the results, run `python scripts/make_charts.py`.
