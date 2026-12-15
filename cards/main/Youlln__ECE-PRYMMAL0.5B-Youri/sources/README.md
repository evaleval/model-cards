---
base_model:
- Qwen/Qwen2.5-0.5B
- Qwen/Qwen2-0.5B
tags:
- merge
- mergekit
- lazymergekit
- Qwen/Qwen2.5-0.5B
- Qwen/Qwen2-0.5B
---

# ECE-PRYMMAL0.5B-Youri

ECE-PRYMMAL0.5B-Youri is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):
* [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
* [Qwen/Qwen2-0.5B](https://huggingface.co/Qwen/Qwen2-0.5B)

## 🧩 Configuration

```yaml
slices:
  - sources:
      - model: Qwen/Qwen2.5-0.5B
        layer_range: [0, 24]
      - model: Qwen/Qwen2-0.5B
        layer_range: [0, 24]
merge_method: slerp
base_model: Qwen/Qwen2-0.5B
parameters:
  t:
    - value: 0.4
dtype: bfloat16
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "Youlln/ECE-PRYMMAL0.5B-Youri"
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