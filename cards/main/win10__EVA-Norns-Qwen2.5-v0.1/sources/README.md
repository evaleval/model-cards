---
base_model:
- EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
- win10/Urdandi-Qwen2.5-7B
library_name: transformers
tags:
- mergekit
- merge

---

# donate: https://ko-fi.com/ogodwin10

# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1](https://huggingface.co/EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1) as a base.

### Models Merged

The following models were included in the merge:
* [win10/Urdandi-Qwen2.5-7B](https://huggingface.co/win10/Urdandi-Qwen2.5-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: win10/Urdandi-Qwen2.5-7B
    parameters:
      density: 1
      weight: 1 
      
  - model: EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
    parameters:
      density: 1
      weight: 1 
      
  - model: win10/Urdandi-Qwen2.5-7B
    parameters:
      density: 1
      weight: 1 
      
  - model: EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
    parameters:
      density: 1
      weight: 1 
      
  - model: win10/Urdandi-Qwen2.5-7B
    parameters:
      density: 1
      weight: 1 
      
  - model: EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
    parameters:
      density: 1
      weight: 1 
      
  - model: win10/Urdandi-Qwen2.5-7B
    parameters:
      density: 1
      weight: 1 
      
  - model: EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
    parameters:
      density: 1
      weight: 1
      
merge_method: ties
base_model: EVA-UNIT-01/EVA-Qwen2.5-7B-v0.1
parameters:
  normalize: false
  int8_mask: true
dtype: bfloat16

```
