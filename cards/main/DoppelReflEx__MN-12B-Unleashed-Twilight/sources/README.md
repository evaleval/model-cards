---
base_model:
- MarinaraSpaghetti/NemoMix-Unleashed-12B
- Epiculous/Violet_Twilight-v0.2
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
* [MarinaraSpaghetti/NemoMix-Unleashed-12B](https://huggingface.co/MarinaraSpaghetti/NemoMix-Unleashed-12B)
* [Epiculous/Violet_Twilight-v0.2](https://huggingface.co/Epiculous/Violet_Twilight-v0.2)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: MarinaraSpaghetti/NemoMix-Unleashed-12B
  - model: Epiculous/Violet_Twilight-v0.2
merge_method: slerp
base_model: MarinaraSpaghetti/NemoMix-Unleashed-12B
parameters:
  t: [0.1, 0.2, 0.4, 0.6, 0.6, 0.4, 0.2, 0.1]
dtype: bfloat16
tokenizer_source: base

```
