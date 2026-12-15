---
license: apache-2.0
base_model:
- CoolSpring/Qwen2-0.5B-Abyme
- Qwen/Qwen2-0.5B-Instruct
tags:
- merge
- mergekit
- lazymergekit
- Qwen/Qwen2-0.5B-Instruct
---

# Qwen2-0.5B-Abyme-merge3

Qwen2-0.5B-Abyme-merge3 is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):
* [Qwen/Qwen2-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2-0.5B-Instruct)

## 🧩 Configuration

```yaml
models:
  - model: CoolSpring/Qwen2-0.5B-Abyme
    # No parameters necessary for base model
  - model: Qwen/Qwen2-0.5B-Instruct
    parameters:
      density: 0.53
      weight: 0.6
merge_method: dare_ties
base_model: CoolSpring/Qwen2-0.5B-Abyme
tokenizer_source: union
parameters:
  int8_mask: true
dtype: bfloat16
random_seed: 0
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "CoolSpring/Qwen2-0.5B-Abyme-merge3"
messages = [{"role": "user", "content": "What is a large language model?"}]

tokenizer = AutoTokenizer.from_pretrained(model)
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
pipeline = transformers.pipeline(
    "text-generation",
    model=model,
    torch_dtype=torch.float16,
    device_map="auto",
)

outputs = pipeline(prompt, max_new_tokens=256, do_sample=True, temperature=0.7, top_k=50, top_p=0.95)
print(outputs[0]["generated_text"])
```