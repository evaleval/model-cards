---
base_model:
- google/gemma-2-2b-jpn-it
lbrary_name: transformers
tags:
- unsloth
- trl
- sft
- gemma
pipeline_tag: text-generation
license: gemma
inference: true
language:
- en
- ja
widget:
- messages:
  - role: user
    content: こんにちは！
- messages:
  - role: user
    content: ドラゴンフルーツは何科ですか？
- messages:
  - role: user
    content: hello!
library_name: transformers
---

# Uploaded  model

- **Developed by:** Sakalti
- **License:** Gemma terms of use
- **Finetuned from model :** google/gemma-2-2b-jpn-it

This gemma2 model was trained 2x faster with [Unsloth](https://github.com/unslothai/unsloth) and Huggingface's TRL library.

[<img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png" width="200"/>](https://github.com/unslothai/unsloth)