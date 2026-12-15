---
base_model:
- bunnycore/Qwen2.5-7B-CyberRombos
- bunnycore/Qwen-2.5-7B-Deep-Stock-v4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [bunnycore/Qwen2.5-7B-CyberRombos](https://huggingface.co/bunnycore/Qwen2.5-7B-CyberRombos)
* [bunnycore/Qwen-2.5-7B-Deep-Stock-v4](https://huggingface.co/bunnycore/Qwen-2.5-7B-Deep-Stock-v4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: bunnycore/Qwen2.5-7B-CyberRombos
    layer_range:
    - 0
    - 28
  - model: bunnycore/Qwen-2.5-7B-Deep-Stock-v4
    layer_range:
    - 0
    - 28
merge_method: slerp
base_model: bunnycore/Qwen-2.5-7B-Deep-Stock-v4
parameters:
  t:
  - filter: self_attn
    value:
    - 0
    - 0.5
    - 0.3
    - 0.7
    - 1
  - filter: mlp
    value:
    - 1
    - 0.5
    - 0.7
    - 0.3
    - 0
  - value: 0.5
dtype: bfloat16
```
