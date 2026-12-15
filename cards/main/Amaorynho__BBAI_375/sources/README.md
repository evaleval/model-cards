---
base_model:
- lkoenig/BBAI_145_
- lkoenig/BBAI_230_Xiaqwen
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
* [lkoenig/BBAI_145_](https://huggingface.co/lkoenig/BBAI_145_)
* [lkoenig/BBAI_230_Xiaqwen](https://huggingface.co/lkoenig/BBAI_230_Xiaqwen)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: lkoenig/BBAI_230_Xiaqwen
        layer_range: [0, -1]
        weight: 0.5
      - model: lkoenig/BBAI_145_
        layer_range: [0, -1]
        weight: 0.5

merge_method: slerp

base_model: lkoenig/BBAI_230_Xiaqwen

dtype: float16

parameters:
  t: 0.5  # Ajout du paramètre t requis par SLERP
  normalize_weights: True

output_path: ./merged_model
```
