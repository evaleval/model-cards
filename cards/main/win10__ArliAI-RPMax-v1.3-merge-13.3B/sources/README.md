---
base_model:
- win10/ArliAI-RPMax-v1.3-merge-8B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [win10/ArliAI-RPMax-v1.3-merge-8B](https://huggingface.co/win10/ArliAI-RPMax-v1.3-merge-8B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
dtype: bfloat16
merge_method: passthrough
slices:
- sources:
  - layer_range: [0, 8]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [4, 12]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [8, 16]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [12, 20]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [16, 24]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [20, 28]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
- sources:
  - layer_range: [24, 32]
    model: win10/ArliAI-RPMax-v1.3-merge-8B
```
