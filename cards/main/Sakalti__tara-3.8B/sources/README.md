---
base_model: unsloth/Phi-3.5-mini-instruct
tags:
- text-generation-inference
- transformers
- unsloth
- llama
- trl
- sft
license: mit
license_link: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/resolve/main/LICENSE
language:
- en
- ja
library_name: transformers
inference: true
datasets:
- Lazycuber/alpaca-jp
pipeline_tag: text-generation
widget:
  - messages:
      - role: user
        content: こんにちは！
  - messages:
      - role: user
        content: ドラゴンフルーツは何科ですか？
  - messages:
      - role: user
        content: hello！
  - messages:
      - role: user
        content: مرحبًا
---
# Uploaded  model

- **Developed by:** Sakalti
- **License:** mit
- **Finetuned from model :** unsloth/Phi-3.5-mini-instruct

This llama model was trained 2x faster with [Unsloth](https://github.com/unslothai/unsloth) and Huggingface's TRL library.

[<img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png" width="200"/>](https://github.com/unslothai/unsloth)