---
base_model:
- netcat420/MFANN3bv1.1
- M1LL1X/microsoft-phi-2-trained-abliterated-QA-1960-all-modules-merged
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [netcat420/MFANN3bv1.1](https://huggingface.co/netcat420/MFANN3bv1.1)
* [M1LL1X/microsoft-phi-2-trained-abliterated-QA-1960-all-modules-merged](https://huggingface.co/M1LL1X/microsoft-phi-2-trained-abliterated-QA-1960-all-modules-merged)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: M1LL1X/microsoft-phi-2-trained-abliterated-QA-1960-all-modules-merged
        layer_range: [0, 32]
      - model: netcat420/MFANN3bv1.1
        layer_range: [0, 32]
merge_method: slerp
base_model: M1LL1X/microsoft-phi-2-trained-abliterated-QA-1960-all-modules-merged
parameters:
  t:
    - filter: self_attn
      value: [0, 0.5, 0.3, 0.7, 1]
    - filter: mlp
      value: [1, 0.5, 0.7, 0.3, 0]
    - value: 0.5 # fallback for rest of tensors
dtype: float16
```
