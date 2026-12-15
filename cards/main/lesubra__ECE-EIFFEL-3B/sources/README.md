---
license: apache-2.0
tags:
- merge
- mergekit
- lazymergekit
- lesubra/merge-test
- jpacifico/Chocolatine-3B-Instruct-DPO-v1.0
---

# ECE-EIFFEL-3B

ECE-EIFFEL-3B is a merge of the following models using [mergekit](https://github.com/cg123/mergekit):
* [lesubra/merge-test](https://huggingface.co/lesubra/merge-test)
* [jpacifico/Chocolatine-3B-Instruct-DPO-v1.0](https://huggingface.co/jpacifico/Chocolatine-3B-Instruct-DPO-v1.0)

## 🧩 Configuration

```yaml
slices:
  - sources:
      - model: lesubra/merge-test
        layer_range: [0, 32]
      - model: jpacifico/Chocolatine-3B-Instruct-DPO-v1.0
        layer_range: [0, 32]
merge_method: slerp
base_model: lesubra/merge-test
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16

```