---
library_name: transformers
tags:
- mergekit
- merge
base_model:
- Nexesenex/Nemotron_W_4b_MagLight_0.1
- bunnycore/LLama-3.1-4B-TitanFusion
- FourOhFour/Maelstrom_4B
model-index:
- name: Nemotron_W_4b_Halo_0.1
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
      value: 36.27
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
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
      value: 18.55
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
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
      value: 4.23
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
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
      value: 4.03
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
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
      value: 10.76
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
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
      value: 16.72
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Nemotron_W_4b_Halo_0.1
      name: Open LLM Leaderboard
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [bunnycore/LLama-3.1-4B-TitanFusion](https://huggingface.co/bunnycore/LLama-3.1-4B-TitanFusion) as a base.

### Models Merged

The following models were included in the merge:
* [Nexesenex/Nemotron_W_4b_MagLight_0.1](https://huggingface.co/Nexesenex/Nemotron_W_4b_MagLight_0.1)
* [FourOhFour/Maelstrom_4B](https://huggingface.co/FourOhFour/Maelstrom_4B)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: Nexesenex/Nemotron_W_4b_MagLight_0.1
    parameters:
      weight: 1.0
  - model: FourOhFour/Maelstrom_4B
    parameters:
      weight: 1.0
base_model: bunnycore/LLama-3.1-4B-TitanFusion
dtype: bfloat16
normalize: true
```

# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/Nexesenex__Nemotron_W_4b_Halo_0.1-details)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |15.09|
|IFEval (0-Shot)    |36.27|
|BBH (3-Shot)       |18.55|
|MATH Lvl 5 (4-Shot)| 4.23|
|GPQA (0-shot)      | 4.03|
|MuSR (0-shot)      |10.76|
|MMLU-PRO (5-shot)  |16.72|

