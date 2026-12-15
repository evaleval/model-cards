---
base_model:
- unsloth/Llama-3.2-1B
- PJMixers-Dev/diabolic6045_ELN-AOC-CAIN-QLoRA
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
* [unsloth/Llama-3.2-1B](https://huggingface.co/unsloth/Llama-3.2-1B) + [PJMixers-Dev/diabolic6045_ELN-AOC-CAIN-QLoRA](https://huggingface.co/PJMixers-Dev/diabolic6045_ELN-AOC-CAIN-QLoRA)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
dtype: float32
out_dtype: bfloat16
merge_method: passthrough
models:
  - model: unsloth/Llama-3.2-1B+PJMixers-Dev/diabolic6045_ELN-AOC-CAIN-QLoRA

```
