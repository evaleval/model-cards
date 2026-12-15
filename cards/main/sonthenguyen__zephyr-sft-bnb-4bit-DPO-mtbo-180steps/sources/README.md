---
license: apache-2.0
pipeline_tag: text-generation
library_name: transformers
---
TrainOutput(global_step=180, training_loss=0.06880439353962547, metrics={'train_runtime': 1644.0348, 'train_samples_per_second': 1.749, 'train_steps_per_second': 0.109, 'total_flos': 0.0, 'train_loss': 0.06880439353962547, 'epoch': 0.5006954102920723})
---
base_model: unsloth/zephyr-sft-bnb-4bit
language:
- en
license: apache-2.0
tags:
- text-generation-inference
- transformers
- unsloth
- mistral
- trl
- dpo
---

# Uploaded  model

- **Developed by:** sonthenguyen
- **License:** apache-2.0
- **Finetuned from model :** unsloth/zephyr-sft-bnb-4bit

This mistral model was trained 2x faster with [Unsloth](https://github.com/unslothai/unsloth) and Huggingface's TRL library.

[<img src="https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png" width="200"/>](https://github.com/unslothai/unsloth)