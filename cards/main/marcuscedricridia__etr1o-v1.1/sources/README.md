---
base_model:
- marcuscedricridia/pre-cursa-o1-v1.2
- deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- ehristoforu/fq2.5-7b-it-normalize_false
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [DELLA](https://arxiv.org/abs/2406.11617) merge method using [marcuscedricridia/pre-cursa-o1-v1.2](https://huggingface.co/marcuscedricridia/pre-cursa-o1-v1.2) as a base.

### Models Merged

The following models were included in the merge:
* [deepseek-ai/DeepSeek-R1-Distill-Qwen-7B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B)
* [ehristoforu/fq2.5-7b-it-normalize_false](https://huggingface.co/ehristoforu/fq2.5-7b-it-normalize_false)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: marcuscedricridia/pre-cursa-o1-v1.2
    #no parameters necessary for base model
  - model: deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
    parameters:
      density: 0.5
      weight: 0.5
  - model: ehristoforu/fq2.5-7b-it-normalize_false
    parameters:
      density: 0.5
      weight: 0.5

merge_method: della
base_model: marcuscedricridia/pre-cursa-o1-v1.2
parameters:
  normalize: false
  int8_mask: true
dtype: bfloat16
```
