---
base_model:
- rombodawg/Meta-Llama-3.1-8B-reuploaded
- Etherll/Herplete-LLM-Llama-3.1-8b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [TIES](https://arxiv.org/abs/2306.01708) merge method using [rombodawg/Meta-Llama-3.1-8B-reuploaded](https://huggingface.co/rombodawg/Meta-Llama-3.1-8B-reuploaded) as a base.

### Models Merged

The following models were included in the merge:
* [Etherll/Herplete-LLM-Llama-3.1-8b](https://huggingface.co/Etherll/Herplete-LLM-Llama-3.1-8b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

models:
  - model: Etherll/Herplete-LLM-Llama-3.1-8b
    parameters:
      weight: 1
merge_method: ties
base_model: rombodawg/Meta-Llama-3.1-8B-reuploaded
parameters:
  normalize: true
  int8_mask: true
dtype: bfloat16

```
