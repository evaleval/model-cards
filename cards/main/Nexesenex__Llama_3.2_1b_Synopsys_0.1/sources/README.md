---
license: llama3.2
library_name: transformers
tags:
- mergekit
- merge
base_model:
- artificialguybr/LLAMA3.2-1B-Synthia-II-Redmond
- artificialguybr/LLAMA-3.2-1B-OpenHermes2.5
- hyunseoki/llama3.2-1b-Open-R1-GRPO-test0
model-index:
- name: Llama_3.2_1b_Synopsys_0.1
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
      value: 17.64
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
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
      value: 4.97
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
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
      value: 1.66
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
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
      value: 0.0
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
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
      value: 2.93
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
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
      value: 2.57
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Nexesenex/Llama_3.2_1b_Synopsys_0.1
      name: Open LLM Leaderboard
---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the [Model Stock](https://arxiv.org/abs/2403.19522) merge method using [artificialguybr/LLAMA3.2-1B-Synthia-II-Redmond](https://huggingface.co/artificialguybr/LLAMA3.2-1B-Synthia-II-Redmond) as a base.

### Models Merged

The following models were included in the merge:
* [artificialguybr/LLAMA-3.2-1B-OpenHermes2.5](https://huggingface.co/artificialguybr/LLAMA-3.2-1B-OpenHermes2.5)
* [hyunseoki/llama3.2-1b-Open-R1-GRPO-test0](https://huggingface.co/hyunseoki/llama3.2-1b-Open-R1-GRPO-test0)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
merge_method: model_stock
models:
  - model: hyunseoki/llama3.2-1b-Open-R1-GRPO-test0
    parameters:
      weight: 1.0
  - model: artificialguybr/LLAMA-3.2-1B-OpenHermes2.5
    parameters:
      weight: 1.0
base_model: artificialguybr/LLAMA3.2-1B-Synthia-II-Redmond
dtype: bfloat16
normalize: true
```
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/Nexesenex__Llama_3.2_1b_Synopsys_0.1-details)

|      Metric       |Value|
|-------------------|----:|
|Avg.               | 4.96|
|IFEval (0-Shot)    |17.64|
|BBH (3-Shot)       | 4.97|
|MATH Lvl 5 (4-Shot)| 1.66|
|GPQA (0-shot)      | 0.00|
|MuSR (0-shot)      | 2.93|
|MMLU-PRO (5-shot)  | 2.57|

