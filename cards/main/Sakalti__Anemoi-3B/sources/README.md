---
base_model:
- Qwen/Qwen2.5-3B-Instruct
- bunnycore/Qwen-2.5-3b-Rp-lora_model
tags:
- mergekit
- merge
license: other
license_name: qwen-research
inference: true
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
Built With Qwen
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method using [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) + [bunnycore/Qwen-2.5-3b-Rp-lora_model](https://huggingface.co/bunnycore/Qwen-2.5-3b-Rp-lora_model) as a base.

### Models Merged

The following models were included in the merge:


### Configuration

The following YAML configuration was used to produce this model:

```yaml

base_model: Qwen/Qwen2.5-3B-Instruct+bunnycore/Qwen-2.5-3b-Rp-lora_model
dtype: float16
merge_method: passthrough
models:
  - model: Qwen/Qwen2.5-3B-Instruct+bunnycore/Qwen-2.5-3b-Rp-lora_model
```