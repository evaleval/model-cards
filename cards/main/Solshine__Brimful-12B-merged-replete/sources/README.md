---
base_model:
- Replete-AI/Replete-LLM-V2.5-Qwen-7b
library_name: transformers
tags:
- mergekit
- merge

---
# merge

CURRENTLY UNTESTED PASSTHROUGH MERGE.

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [Replete-AI/Replete-LLM-V2.5-Qwen-7b](https://huggingface.co/Replete-AI/Replete-LLM-V2.5-Qwen-7b)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [0, 1]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [1, 2]
  # ... (This pattern continues for layers 2 through 26, each repeated 16 times)
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
  - sources:
      - model: Replete-AI/Replete-LLM-V2.5-Qwen-7b
        layer_range: [27, 28]
merge_method: passthrough
dtype: float16
```
