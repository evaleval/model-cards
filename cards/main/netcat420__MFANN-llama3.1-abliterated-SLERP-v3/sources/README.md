---
base_model:
- mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- netcat420/MFANNv0.22.1
library_name: transformers
tags:
- mergekit
- merge
license: llama3.1
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated](https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated)
* [netcat420/MFANNv0.22.1](https://huggingface.co/netcat420/MFANNv0.22.1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
        layer_range: [0, 32]
      - model: netcat420/MFANNv0.22.1
        layer_range: [0, 32]
merge_method: slerp
base_model: mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5
dtype: bfloat16
```