---
base_model:
- Gryphe/Pantheon-RP-1.0-8b-Llama-3
- jaspionjader/Kosmos-EVAA-mix-v35-8B
- Youlln/1PARAMMYL-8B-ModelStock
- T145/ZEUS-8B-V17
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
* [Gryphe/Pantheon-RP-1.0-8b-Llama-3](https://huggingface.co/Gryphe/Pantheon-RP-1.0-8b-Llama-3)
* [jaspionjader/Kosmos-EVAA-mix-v35-8B](https://huggingface.co/jaspionjader/Kosmos-EVAA-mix-v35-8B)
* [Youlln/1PARAMMYL-8B-ModelStock](https://huggingface.co/Youlln/1PARAMMYL-8B-ModelStock)
* [T145/ZEUS-8B-V17](https://huggingface.co/T145/ZEUS-8B-V17)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
    - model: jaspionjader/Kosmos-EVAA-mix-v35-8B
      layer_range: [0, 4]
  - sources:
    - model: Youlln/1PARAMMYL-8B-ModelStock
      layer_range: [4, 12]
  - sources:
    - model: T145/ZEUS-8B-V17
      layer_range: [12, 20]
  - sources:
    - model: Gryphe/Pantheon-RP-1.0-8b-Llama-3
      layer_range: [20, 28]
  - sources:
    - model: jaspionjader/Kosmos-EVAA-mix-v35-8B
      layer_range: [28, 32]
merge_method: passthrough
dtype: bfloat16
```
