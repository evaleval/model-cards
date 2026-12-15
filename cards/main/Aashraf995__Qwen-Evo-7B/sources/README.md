---
base_model:
- fblgit/cybertron-v4-qw7B-UNAMGS
- suayptalha/HomerCreativeAnvita-Mix-Qw7B
- jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5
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

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [suayptalha/HomerCreativeAnvita-Mix-Qw7B](https://huggingface.co/suayptalha/HomerCreativeAnvita-Mix-Qw7B) as a base.

### Models Merged

The following models were included in the merge:
* [fblgit/cybertron-v4-qw7B-UNAMGS](https://huggingface.co/fblgit/cybertron-v4-qw7B-UNAMGS)
* [jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5](https://huggingface.co/jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: suayptalha/HomerCreativeAnvita-Mix-Qw7B
  - model: fblgit/cybertron-v4-qw7B-UNAMGS
  - model: jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.5
merge_method: model_stock
base_model: suayptalha/HomerCreativeAnvita-Mix-Qw7B
normalize: false
int8_mask: true
dtype: bfloat16

```