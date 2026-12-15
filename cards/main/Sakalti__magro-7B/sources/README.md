---
base_model: HuggingfaceH4/zephyr-7b-beta
inference: true
tags:
- text-generation-inference
- transformers
- unsloth
- mistral
- trl
- sft
license: mit
language:
- en
- ja
library_name: transformers
widget:
- example_title: jp
  messages:
  - role: system
    content: あなたは日本語のチャットボットです。
  - role: user
    content: こんにちは！日本語話せますか？
pipeline_tag: text-generation
---

# Uploaded  model

- **Developed by:** Sakalti
- **License:** mit
- **Finetuned from model :** HuggingfaceH4/zephyr-7b-beta

This mistral model was trained 2x faster with [Unsloth](https://github.com/unslothai/unsloth) and Huggingface's TRL library.

[<img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png" width="200"/>](https://github.com/unslothai/unsloth)