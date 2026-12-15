---
base_model:
- netcat420/MFANN-phigments-slerp-1b
- liminerity/Phigments12
- netcat420/MFANN-Phigments12-slerp
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [liminerity/Phigments12](https://huggingface.co/liminerity/Phigments12) as a base.

### Models Merged

The following models were included in the merge:
* [netcat420/MFANN-phigments-slerp-1b](https://huggingface.co/netcat420/MFANN-phigments-slerp-1b)
* [netcat420/MFANN-Phigments12-slerp](https://huggingface.co/netcat420/MFANN-Phigments12-slerp)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: liminerity/Phigments12
    # no parameters necessary for base model
  - model: netcat420/MFANN-phigments-slerp-1b
    parameters:
      density: 1
      weight: 1
  - model: netcat420/MFANN-Phigments12-slerp
    parameters:
      density: 1
      weight: 1
merge_method: ties
base_model: liminerity/Phigments12
parameters:
  normalize: true
dtype: float16
```
