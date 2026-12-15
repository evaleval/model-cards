---
base_model:
- NickyNicky/Llama-1B-GRPO_Final
- bunnycore/FuseChat-3.2-1B-Creative-RP
library_name: transformers
tags:
- mergekit
- merge
language:
- en
- es
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [SLERP](https://en.wikipedia.org/wiki/Slerp) merge method.

### Models Merged

The following models were included in the merge:
* [NickyNicky/Llama-1B-GRPO_Final](https://huggingface.co/NickyNicky/Llama-1B-GRPO_Final)
* [bunnycore/FuseChat-3.2-1B-Creative-RP](https://huggingface.co/bunnycore/FuseChat-3.2-1B-Creative-RP)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: bunnycore/FuseChat-3.2-1B-Creative-RP
  - model: NickyNicky/Llama-1B-GRPO_Final
merge_method: slerp
base_model: bunnycore/FuseChat-3.2-1B-Creative-RP
dtype: bfloat16
parameters:
  t: [0, 0.5, 1, 0.5, 0]

```