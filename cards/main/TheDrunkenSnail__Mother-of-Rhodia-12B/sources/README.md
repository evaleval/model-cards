---
base_model:
- ToastyPigeon/Sto-vo-kor-12B
- TheDrunkenSnail/Son-of-Rhodia
library_name: transformers
tags:
- mergekit
- merge
license: other
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [ToastyPigeon/Sto-vo-kor-12B](https://huggingface.co/ToastyPigeon/Sto-vo-kor-12B)
* [TheDrunkenSnail/Son-of-Rhodia](https://huggingface.co/TheDrunkenSnail/Son-of-Rhodia)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
- sources:
  - model: TheDrunkenSnail/Son-of-Rhodia
    layer_range:
    - 0
    - 40
  - model: ToastyPigeon/Sto-vo-kor-12B
    layer_range:
    - 0
    - 40
merge_method: slerp
base_model: TheDrunkenSnail/Son-of-Rhodia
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