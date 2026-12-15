---
base_model:
- 01-ai/Yi-1.5-6B-Chat
- 01-ai/Yi-1.5-6B
tags:
- merge
- mergekit
- lazymergekit
- 01-ai/Yi-1.5-6B-Chat
- 01-ai/Yi-1.5-6B
license: apache-2.0
---

# PRYMMAL-6B-slerp

PRYMMAL-6B-slerp is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):
* [01-ai/Yi-1.5-6B-Chat](https://huggingface.co/01-ai/Yi-1.5-6B-Chat)
* [01-ai/Yi-1.5-6B](https://huggingface.co/01-ai/Yi-1.5-6B)

## 🧩 Configuration

```yaml
slices:
  - sources:
      - model: 01-ai/Yi-1.5-6B-Chat
        layer_range: [0, 16]
      - model: 01-ai/Yi-1.5-6B
        layer_range: [16, 32]    
merge_method: slerp
base_model: 01-ai/Yi-1.5-6B-Chat
parameters:
  t:
    - filter: self_attn
      value: [0, 0.25, 0.5, 0.75, 1]
    - filter: mlp
      value: [1, 0.75, 0.5, 0.25, 0]
    - value: 0.5
dtype: bfloat16
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "LilRg/PRYMMAL-6B-slerp"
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