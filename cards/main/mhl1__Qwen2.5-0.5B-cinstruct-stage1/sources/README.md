---
license: apache-2.0
language:
- en
base_model:
- Qwen/Qwen2.5-0.5B-Instruct
tags:
- chat
- conversational
---

[Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) fine-tuned with mix of synthetic and real data.

- **1 epoch of SFT (5000 samples)**
- **Optimizer:** PagedAdamW8bit
- **Learning rate:** 2e-5
- **Batch size:** 16
- **Sample length:** 1024 tokens