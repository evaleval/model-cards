---
base_model:
- nvidia/AceMath-7B-Instruct
- Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2
- jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0
- Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview
- Aashraf995/Qwen-Evo-7B
- jeffmeloy/Qwen2.5-7B-olm-v1.0
- Krystalan/DRT-o1-7B
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview](https://huggingface.co/Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview) as a base.

### Models Merged

The following models were included in the merge:
* [nvidia/AceMath-7B-Instruct](https://huggingface.co/nvidia/AceMath-7B-Instruct)
* [Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2](https://huggingface.co/Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2)
* [jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0](https://huggingface.co/jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0)
* [Aashraf995/Qwen-Evo-7B](https://huggingface.co/Aashraf995/Qwen-Evo-7B)
* [jeffmeloy/Qwen2.5-7B-olm-v1.0](https://huggingface.co/jeffmeloy/Qwen2.5-7B-olm-v1.0)
* [Krystalan/DRT-o1-7B](https://huggingface.co/Krystalan/DRT-o1-7B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
models:
  - model: Goekdeniz-Guelmez/Josiefied-Qwen2.5-7B-Instruct-abliterated-v2  # Best for Benchmark 1 (emphasized)
    parameters:
      density: 0.2
      weight: 0.2  # Increased weight for more influence
  - model: Aashraf995/Qwen-Evo-7B  # Best for Benchmark 2
    parameters:
      density: 0.2
      weight: 0.2
  - model: nvidia/AceMath-7B-Instruct  # Best for Benchmark 3 (math focus)
    parameters:
      density: 0.2
      weight: 0.2 # Increased weight for better math performance
  - model: Krystalan/DRT-o1-7B  # Best for Benchmark 4
    parameters:
      density: 0.2
      weight: 0.2
  - model: jeffmeloy/Qwen2.5-7B-nerd-uncensored-v1.0  # Best for Benchmark 5
    parameters:
      density: 0.2
      weight: 0.2
  - model: jeffmeloy/Qwen2.5-7B-olm-v1.0  # Best for Benchmark 6
    parameters:
      density: 0.2
      weight: 0.2

merge_method: model_stock
base_model: Xiaojian9992024/Qwen2.5-Dyanka-7B-Preview  # Replace if using a different base model
parameters:
  normalize: false
  int8_mask: true
  filter_wise: false
dtype: bfloat16
allow_crimes: true
```
