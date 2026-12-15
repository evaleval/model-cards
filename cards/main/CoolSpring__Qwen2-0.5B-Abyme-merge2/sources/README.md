---
license: apache-2.0
base_model:
- CoolSpring/Qwen2-0.5B-Abyme
- Qwen/Qwen2-0.5B-Instruct
tags:
- merge
- mergekit
- lazymergekit
---

# Qwen2-0.5B-Abyme-merge2

Qwen2-0.5B-Abyme-merge2 is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):

## 🧩 Configuration

```yaml
models:
    - model: CoolSpring/Qwen2-0.5B-Abyme
    - model: Qwen/Qwen2-0.5B-Instruct
merge_method: slerp
parameters:
  t:
    - value: [0, 0, 0.2, 0.3, 0.4, 0.5, 0.4, 0.3, 0.2, 0, 0]
  embed_slerp: true
base_model: CoolSpring/Qwen2-0.5B-Abyme
dtype: bfloat16
tokenizer_source: union
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "CoolSpring/Qwen2-0.5B-Abyme-merge2"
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