---
license: apache-2.0
tags:
- merge
- mergekit
- lazymergekit
- Qwen/Qwen2.5-Math-7B
- Qwen/Qwen2.5-Math-7B-Instruct
---

# QAIMath-Qwen2.5-7B-TIES

QAIMath-Qwen2.5-7B-TIES is a merge of the following models using [mergekit](https://github.com/cg123/mergekit):
* [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)
* [Qwen/Qwen2.5-Math-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct)

## 🧩 Configuration

```yaml
models:
  - model: Qwen/Qwen2.5-Math-7B
    parameters:
      density: 0.5
      weight: 0.4
  - model: Qwen/Qwen2.5-Math-7B-Instruct
    parameters:
      density: 0.5
      weight: 0.3
merge_method: ties
base_model: Qwen/Qwen2.5-7B
parameters:
  normalize: true
dtype: float16
```