---
base_model:
- microsoft/Phi-3-mini-4k-instruct
- microsoft/Phi-3.5-mini-instruct
tags:
- merge
- mergekit
- lazymergekit
- microsoft/Phi-3-mini-4k-instruct
- microsoft/Phi-3.5-mini-instruct
license: apache-2.0
---

# 10PRYMMAL-3B-slerp

10PRYMMAL-3B-slerp is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):
* [microsoft/Phi-3-mini-4k-instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct)
* [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)

## 🧩 Configuration

```yaml
slices:
  - sources:
      - model: microsoft/Phi-3-mini-4k-instruct
        layer_range: [0, 32]
      - model: microsoft/Phi-3.5-mini-instruct
        layer_range: [0, 32]
merge_method: slerp
base_model: microsoft/Phi-3-mini-4k-instruct
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "LilRg/10PRYMMAL-3B-slerp"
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