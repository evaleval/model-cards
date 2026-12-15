---
license: apache-2.0
library_name: transformers
tags:
- mergekit
- merge
base_model:
- jpacifico/Chocolatine-3B-Instruct-DPO-Revised
- microsoft/Phi-3.5-mini-instruct
model-index:
- name: 3Blareneg-ECE-PRYMMAL-Martial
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
      value: 28.76
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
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
      value: 35.45
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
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
      value: 2.95
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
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
      value: 11.3
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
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
      value: 15.43
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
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
      value: 33.51
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=brgx53/3Blareneg-ECE-PRYMMAL-Martial
      name: Open LLM Leaderboard
---
# my-output

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [jpacifico/Chocolatine-3B-Instruct-DPO-Revised](https://huggingface.co/jpacifico/Chocolatine-3B-Instruct-DPO-Revised)
* [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct)

### Configuration

The following YAML configuration was used to produce this model:

```yaml

slices:
  - sources:
      - model: jpacifico/Chocolatine-3B-Instruct-DPO-Revised
        layer_range: [0, 32]
      - model: microsoft/Phi-3.5-mini-instruct
        layer_range: [0, 32]
merge_method: slerp
base_model: microsoft/Phi-3.5-mini-instruct
parameters:
  t:
    - filter: self_attn
      value: [1, 0.75, 0.5, 0.25, 0]
    - filter: mlp
      value: [0, 0.25, 0.5, 0.75, 1]
    - value: 0.5
dtype: bfloat16


```
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/details_brgx53__3Blareneg-ECE-PRYMMAL-Martial)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |21.23|
|IFEval (0-Shot)    |28.76|
|BBH (3-Shot)       |35.45|
|MATH Lvl 5 (4-Shot)| 2.95|
|GPQA (0-shot)      |11.30|
|MuSR (0-shot)      |15.43|
|MMLU-PRO (5-shot)  |33.51|

