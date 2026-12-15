---
base_model:
- CultriX/MergeStage1v3
- suayptalha/Lamarckvergence-14B
- CultriX/MergeStage2v3
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
language:
- en
---
# Qwen2.5-14B-HyperMarck

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Linear DELLA](https://arxiv.org/abs/2406.11617) merge method using [suayptalha/Lamarckvergence-14B](https://huggingface.co/suayptalha/Lamarckvergence-14B) as a base.

### Models Merged

The following models were included in the merge:
* [CultriX/MergeStage1v3](https://huggingface.co/CultriX/MergeStage1v3)
* [CultriX/MergeStage2v3](https://huggingface.co/CultriX/MergeStage2v3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: della_linear
dtype: float32
out_dtype: bfloat16
parameters:
  epsilon: 0.04
  lambda: 1.05
  normalize: true
base_model: suayptalha/Lamarckvergence-14B
tokenizer_source: 
models:
  - model: CultriX/MergeStage2v3
    parameters:
      weight: 18
      density: 1.5
  - model: CultriX/MergeStage1v3
    parameters:
      weight: 12
      density: 1.25

```