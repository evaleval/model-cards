---
base_model:
- jsgreenawalt/gemma-2-9B-it-advanced-v2.1
- unsloth/gemma-2-9b-it
- lemon07r/Gemma-2-Ataraxy-9B
- ifable/gemma-2-Ifable-9B
library_name: transformers
tags:
- mergekit
- merge

---
# Gemma-2-Ataraxy-v2a-9B

Test/alternate version. Ignore for now. Or you can try it. May end up deleted. Will see what I want to do from here. 

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the della merge method using [unsloth/gemma-2-9b-it](https://huggingface.co/unsloth/gemma-2-9b-it) as a base.

### Models Merged

The following models were included in the merge:
* [jsgreenawalt/gemma-2-9B-it-advanced-v2.1](https://huggingface.co/jsgreenawalt/gemma-2-9B-it-advanced-v2.1)
* [lemon07r/Gemma-2-Ataraxy-9B](https://huggingface.co/lemon07r/Gemma-2-Ataraxy-9B)
* [ifable/gemma-2-Ifable-9B](https://huggingface.co/ifable/gemma-2-Ifable-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: unsloth/gemma-2-9b-it
dtype: bfloat16
merge_method: della
parameters:
  epsilon: 0.1
  int8_mask: 1.0
  lambda: 1.0
  normalize: 1.0
slices:
- sources:
  - layer_range: [0, 42]
    model: unsloth/gemma-2-9b-it
  - layer_range: [0, 42]
    model: jsgreenawalt/gemma-2-9B-it-advanced-v2.1
    parameters:
      density: 0.55
      weight: 0.6
  - layer_range: [0, 42]
    model: ifable/gemma-2-Ifable-9B
    parameters:
      density: 0.35
      weight: 0.6
  - layer_range: [0, 42]
    model: lemon07r/Gemma-2-Ataraxy-9B
    parameters:
      density: 0.25
      weight: 0.4
```
