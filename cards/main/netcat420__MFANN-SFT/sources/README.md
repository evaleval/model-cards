---
base_model:
- netcat420/MFANN-Llama3.1-Abliterated-SLERP-V5
- netcat420/MFANN-SFT-precursor-2
- mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated](https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated) as a base.

### Models Merged

The following models were included in the merge:
* [netcat420/MFANN-Llama3.1-Abliterated-SLERP-V5](https://huggingface.co/netcat420/MFANN-Llama3.1-Abliterated-SLERP-V5)
* [netcat420/MFANN-SFT-precursor-2](https://huggingface.co/netcat420/MFANN-SFT-precursor-2)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
    # no parameters necessary for base model
  - model: netcat420/MFANN-Llama3.1-Abliterated-SLERP-V5
    parameters:
      density: 0.5
      weight: 0.5
  - model: netcat420/MFANN-SFT-precursor-2
    parameters:
      density: 0.5
      weight: 0.3
merge_method: ties
base_model: mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
parameters:
  normalize: true
dtype: float16
```
