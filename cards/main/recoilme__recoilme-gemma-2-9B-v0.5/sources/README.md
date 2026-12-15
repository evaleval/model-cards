---
library_name: transformers
tags:
- mergekit
- merge
base_model:
- TheDrummer/Gemmasutra-9B-v1
- lemon07r/Gemma-2-Ataraxy-9B
model-index:
- name: recoilme-gemma-2-9B-v0.5
  results:
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: IFEval (0-Shot)
      type: HuggingFaceH4/ifeval
      args:
        num_few_shot: 0
    metrics:
    - type: inst_level_strict_acc and prompt_level_strict_acc
      value: 76.64
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: BBH (3-Shot)
      type: BBH
      args:
        num_few_shot: 3
    metrics:
    - type: acc_norm
      value: 42.35
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MATH Lvl 5 (4-Shot)
      type: hendrycks/competition_math
      args:
        num_few_shot: 4
    metrics:
    - type: exact_match
      value: 2.11
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: GPQA (0-shot)
      type: Idavidrein/gpqa
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 11.52
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MuSR (0-shot)
      type: TAUR-Lab/MuSR
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 12.16
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MMLU-PRO (5-shot)
      type: TIGER-Lab/MMLU-Pro
      config: main
      split: test
      args:
        num_few_shot: 5
    metrics:
    - type: acc
      value: 35.55
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=recoilme/recoilme-gemma-2-9B-v0.5
      name: Open LLM Leaderboard
---
fun creative uncensored model for chat and roleplay. good prompt follow.

try it online: [https://t.me/charsaibot](https://t.me/charsaibot)
ollama: https://ollama.com/recoilme/recoilme-gemma2-9b-v0.5-q8_0.gguf

Use with low temp, ~0.4

# merged

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [TheDrummer/Gemmasutra-9B-v1](https://huggingface.co/TheDrummer/Gemmasutra-9B-v1)
* [lemon07r/Gemma-2-Ataraxy-9B](https://huggingface.co/lemon07r/Gemma-2-Ataraxy-9B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
base_model: lemon07r/Gemma-2-Ataraxy-9B
dtype: bfloat16
merge_method: slerp
parameters:
  t:
  - filter: self_attn
    value: [0.0, 0.5, 0.3, 0.7, 1.0]
  - filter: mlp
    value: [1.0, 0.5, 0.7, 0.3, 0.0]
  - value: 0.25
slices:
- sources:
  - layer_range: [0, 42]
    model: lemon07r/Gemma-2-Ataraxy-9B
  - layer_range: [0, 42]
    model: TheDrummer/Gemmasutra-9B-v1
```

# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/details_recoilme__recoilme-gemma-2-9B-v0.5)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |30.06|
|IFEval (0-Shot)    |76.64|
|BBH (3-Shot)       |42.35|
|MATH Lvl 5 (4-Shot)| 2.11|
|GPQA (0-shot)      |11.52|
|MuSR (0-shot)      |12.16|
|MMLU-PRO (5-shot)  |35.55|

