---
base_model:
- nothingiisreal/MN-12B-Celeste-V1.9
- intervitens/mini-magnum-12b-v1.1
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# MN-12B-Starcannon-v2

> A star and a gun is all you need

It's a bit magnum-esque but more creative with less Claude slop also higher in verbosity. Try and find out lol.

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).
<br><br>
[Dynamic FP8](https://huggingface.co/aetherwiing/MN-12B-Starcannon-v2-fp8-dynamic) <br>
[Static GGUF (by Mradermacher)](https://huggingface.co/mradermacher/MN-12B-Starcannon-v2-GGUF) <br>
[EXL2 (by kingbri of RoyalLab)](https://huggingface.co/royallab/MN-12B-Starcannon-v2-exl2)
## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [nothingiisreal/MN-12B-Celeste-V1.9](https://huggingface.co/nothingiisreal/MN-12B-Celeste-V1.9) as a base.

### Merge fodder

The following models were included in the merge:
* [nothingiisreal/MN-12B-Celeste-V1.9](https://huggingface.co/nothingiisreal/MN-12B-Celeste-V1.9)
* [intervitens/mini-magnum-12b-v1.1](https://huggingface.co/intervitens/mini-magnum-12b-v1.1)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
    - model: intervitens/mini-magnum-12b-v1.1
      parameters:
        density: 0.3
        weight: 0.5
    - model: nothingiisreal/MN-12B-Celeste-V1.9
      parameters:
        density: 0.7
        weight: 0.5

merge_method: ties
base_model: nothingiisreal/MN-12B-Celeste-V1.9
parameters:
    normalize: true
    int8_mask: true
dtype: bfloat16

```