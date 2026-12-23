# How our home AI server is put together

[← Back to the simple guide](../README.md) · [Try it yourself](TRY-IT.md)

![Diagram: apps, front door, two big models and a small helper](../images/our-server.svg)

## The parts

| Part | Job |
|---|---|
| **Your apps** | A chat page or coding helper. They all use one address |
| **Front door** | A small program that picks the model, lets in up to 3 chats and makes the rest wait |
| **Local N0** | Nu0p Q4_K_M. Our fastest model, changed to refuse less |
| **Local XS** | Unsloth UD-IQ4_XS. The standard model, made smaller |
| **CPU helper** | Qwen3 4B on the processor, for small jobs |

Both big models use 128K, three chats, MTP, and can read pictures. Only one is loaded at a time, because they share one graphics card.

## What happens to a question

```mermaid
flowchart TD
    A[An app sends a question] --> B{Is the right model loaded?}
    B -- Yes --> C{Fewer than 3 chats running?}
    B -- No --> D[Wait until running chats finish] --> E[Swap the model] --> C
    C -- Yes --> F[Answer now]
    C -- No --> G[Wait in line] --> C
```

**The bug we fixed:** the front door first kept its lock during the whole answer, so a second chat could not start. Now it holds the lock only while it picks, starts or cleans up a model.

## How a model gets ready

```mermaid
flowchart LR
    A[Download the model] --> B[Check the files are complete] --> C[Convert it for Strata] --> D[Test it on a private address] --> E{Good?}
    E -- Yes --> F[Switch, keep the old setup]
    E -- No --> G[Keep the old setup]
```

## How we ran the tests safely

1. Wait until nobody has used the AI for five minutes.
2. Check that enough memory is free.
3. Run one test at a time on a private address. Stop if the card passes 85 °C.
4. Save every answer, not only the score.
5. Start the normal server again, even if the test failed.

## Example files

| File | What it is |
|---|---|
| [local-n0.example.json](../configs/local-n0.example.json) | Settings for the Nu0p model |
| [local-xs.example.json](../configs/local-xs.example.json) | Settings for the Unsloth XS model |
| [docker-compose.example.yml](../configs/docker-compose.example.yml) | One way to start it with Docker Compose |

The settings match our server, with example folder names. We start our containers with `docker run`, so we checked that the Compose file is valid but have **not started a server with it**.

## What do names like Q4_K_M mean?

They say how strongly a model was squeezed to fit into less memory. A smaller number is usually a smaller file, with more risk of mistakes.

| Name | Model here | In plain words |
|---|---|---|
| **Q4_K_M** | Nu0p | About 4 bits per number, a common middle choice |
| **UD-IQ4_NL**, **UD-IQ4_XS** | Unsloth Qwen4 | Also about 4 bits. "UD" is Unsloth's own mix. XS is a little smaller than NL |
| **IQ3_XXS** | ISTA Flash | About 3 bits, to fit a much bigger model |

Different squeezing changes both speed and answers. So when two models here use different files, the test compares the whole setup, not only the model.
