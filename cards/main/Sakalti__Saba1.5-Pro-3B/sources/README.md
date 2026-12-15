---
base_model:
- Sakalti/Saba1.5-Pro
library_name: transformers
tags:
- mergekit
- merge
license: apache-2.0
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Sakalti/Saba1.5-Pro](https://huggingface.co/Sakalti/Saba1.5-Pro)

### Configuration

The following YAML configuration was used to produce this model:

```yaml




merge_method: passthrough
slices:
- sources:
  - layer_range: [0, 2]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [1, 3]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [2, 4]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [3, 5]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [4, 6]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [5, 7]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [6, 8]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [7, 9]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [8, 10]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [9, 11]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [10, 12]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [11, 13]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [12, 14]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [13, 15]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [14, 16]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [16, 18]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [17, 19]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [18, 20]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [19, 21]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [20, 22]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [21, 23]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [22, 24]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [23, 25]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [24, 26]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [25, 27]
    model: Sakalti/Saba1.5-Pro
- sources:
  - layer_range: [26, 28]
    model: Sakalti/Saba1.5-Pro
merge_method: passthrough
dtype: bfloat16

```