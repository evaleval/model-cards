---
license: llama3.1
language:
- ko
base_model:
- meta-llama/Llama-3.1-8B-Instruct
---

## Prompt
```
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

You are a helpful assistant.<|eot_id|><|start_header_id|>user<|end_header_id|>

안녕<|eot_id|><|start_header_id|>assistant<|end_header_id|>
```

## Training
#### Epoch: 1
#### GPU: H100
#### Pad Token: <|finetune_right_pad_id|>