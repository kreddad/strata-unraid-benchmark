# How to help

**Share your GPU result.** Use the [result form](https://github.com/kreddad/strata-unraid-benchmark/issues/new?template=gpu-result.yml). Please tell us:

- your graphics card, processor and memory
- the model and the exact file, such as Q4_K_M
- the engine and its version
- the context size, and if MTP was on
- the speed, and how you measured it

A slow or failed result is useful too.

**Report a mistake.** [Open an issue](https://github.com/kreddad/strata-unraid-benchmark/issues/new) and point to the number or sentence.

**Change a chart.** Edit the file in `data/`, then run `python scripts/make_charts.py`. Please do not edit the pictures by hand.

**Our rules for numbers**

- Only add what you measured. Leave a missing value empty, never zero.
- Say so when two tests used different files or settings.
- Remove passwords, keys, home addresses, private IP addresses and personal files from logs before you post them.
