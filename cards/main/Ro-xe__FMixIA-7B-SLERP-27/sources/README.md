
---
license: apache-2.0
tags:
- merge
- mergekit
- slerp
- 7B
- eren23/OGNO-7b-dpo-truthful
- Kquant03/NeuralTrix-7B-dpo-laser
---

# FMixIA-7B-SLERP-27

FMixIA-7B-SLERP-27 est une fusion des deux premiers modèles 7B du leaderboard utilisant [mergekit](https://github.com/cg123/mergekit):
* [eren23/OGNO-7b-dpo-truthful](https://huggingface.co/eren23/OGNO-7b-dpo-truthful)
* [Kquant03/NeuralTrix-7B-dpo-laser](https://huggingface.co/Kquant03/NeuralTrix-7B-dpo-laser)

## 🔧 Configuration

```yaml

merge_method: slerp
slices:
            - sources:
                - model: eren23/OGNO-7b-dpo-truthful
                  layer_range: [0, 32]
                - model: Kquant03/NeuralTrix-7B-dpo-laser
                  layer_range: [0, 32]
              merge_method: slerp
              base_model: eren23/OGNO-7b-dpo-truthful
              parameters:
                t:
                  - filter: self_attn
                    value: [0, 0.5, 0.3, 0.7, 1]
                  - filter: mlp
                    value: [1, 0.5, 0.7, 0.3, 0]
                  - value: 0.5
              dtype: bfloat16
```