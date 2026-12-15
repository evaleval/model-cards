---
base_model:
- allknowingroger/QwenSlerp6-14B
- sometimesanotion/Qwen2.5-14B-Vimarckoso
- sometimesanotion/lamarck-14b-prose-model_stock
- CultriX/Qwen2.5-14B-Wernicke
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

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [allknowingroger/QwenSlerp6-14B](https://huggingface.co/allknowingroger/QwenSlerp6-14B) as a base.

### Models Merged

The following models were included in the merge:
* [sometimesanotion/Qwen2.5-14B-Vimarckoso](https://huggingface.co/sometimesanotion/Qwen2.5-14B-Vimarckoso)
* [sometimesanotion/lamarck-14b-prose-model_stock](https://huggingface.co/sometimesanotion/lamarck-14b-prose-model_stock)
* [CultriX/Qwen2.5-14B-Wernicke](https://huggingface.co/CultriX/Qwen2.5-14B-Wernicke)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: CultriX/Qwen2.5-14B-Wernicke
  - model: sometimesanotion/Qwen2.5-14B-Vimarckoso
  - model: sometimesanotion/lamarck-14b-prose-model_stock
  - model: sometimesanotion/lamarck-14b-prose-model_stock
  - model: allknowingroger/QwenSlerp6-14B
merge_method: model_stock
base_model: allknowingroger/QwenSlerp6-14B
normalize: false
int8_mask: true
dtype: bfloat16

```