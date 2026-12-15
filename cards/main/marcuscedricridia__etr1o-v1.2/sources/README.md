---
base_model:
- Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8
- YOYO-AI/Qwen2.5-14B-1M-YOYO-V3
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
* [Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8](https://huggingface.co/Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8)
* [YOYO-AI/Qwen2.5-14B-1M-YOYO-V3](https://huggingface.co/YOYO-AI/Qwen2.5-14B-1M-YOYO-V3)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: YOYO-AI/Qwen2.5-14B-1M-YOYO-V3
dtype: bfloat16
merge_method: slerp
parameters:
  t:
    - filter: self_attn
      value: [0.8, 0.7, 0.6, 0.5, 0.4]  # More weight to YOYO (IFEval is instruction following)
    - filter: mlp
      value: [0.4, 0.5, 0.6, 0.7, 0.8]  # More weight to MegaFusion (MuSR + GPQA need better reasoning)
    - filter: input_layernorm|post_attention_layernorm
      value: 0.6  
    - value: 0.5   
slices:
- sources:
  - layer_range: [0, 48]  # Early layers focused on IFEval
    model: YOYO-AI/Qwen2.5-14B-1M-YOYO-V3  
  - layer_range: [0, 48]  # Later layers focused on reasoning (MuSR + GPQA)
    model: Lunzima/NQLSG-Qwen2.5-14B-MegaFusion-v8

```
