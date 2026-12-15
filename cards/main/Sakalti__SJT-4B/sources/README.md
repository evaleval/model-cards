---
base_model: Sakalti/Tara-3.8B-v1.1
tags:
- text-generation-inference
- transformers
- unsloth
- llama
- trl
- sft
license: mit
inference: true
language:
- en
library_name: transformers
datasets:
- yahma/alpaca-cleaned
- HachiML/Hachi-Alpaca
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
---
This models was using "yahma/alpaca-cleaned" This dataset is licensed under CC BY SA 4.0

Last Update : 2023-05-25
# Uploaded  model

- **Developed by:** Sakalti
- **License:** apache-2.0
- **Finetuned from model :** Sakalti/Tara-3.8B-v1.1

This llama model was trained 2x faster with [Unsloth](https://github.com/unslothai/unsloth) and Huggingface's TRL library.

[<img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png" width="200"/>](https://github.com/unslothai/unsloth)