---
license: llama3.1
tags:
- merge
- mergekit
- lazymergekit
- Yuma42/Llama3.1-SuperHawk-8B
- nbeerbower/llama3.1-gutenberg-8B
base_model:
- Yuma42/Llama3.1-SuperHawk-8B
- nbeerbower/llama3.1-gutenberg-8B
model-index:
- name: Llama3.1-IgneousIguana-8B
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
      value: 81.33
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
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
      value: 31.99
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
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
      value: 21.98
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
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
      value: 8.05
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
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
      value: 12.47
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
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
      value: 33.04
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=Yuma42/Llama3.1-IgneousIguana-8B
      name: Open LLM Leaderboard
---

# Llama3.1-IgneousIguana-8B

Llama3.1-IgneousIguana-8B is a merge of the following models using [LazyMergekit](https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing):
* [Yuma42/Llama3.1-SuperHawk-8B](https://huggingface.co/Yuma42/Llama3.1-SuperHawk-8B)
* [nbeerbower/llama3.1-gutenberg-8B](https://huggingface.co/nbeerbower/llama3.1-gutenberg-8B)

## 🧩 Configuration

```yaml
slices:
  - sources:
      - model: Yuma42/Llama3.1-SuperHawk-8B
        layer_range: [0, 32]
      - model: nbeerbower/llama3.1-gutenberg-8B
        layer_range: [0, 32]
merge_method: slerp
base_model: Yuma42/Llama3.1-SuperHawk-8B
parameters:
  t:
    - value: 0.2
dtype: bfloat16
```

## 💻 Usage

```python
!pip install -qU transformers accelerate

from transformers import AutoTokenizer
import transformers
import torch

model = "Yuma42/Llama3.1-IgneousIguana-8B"
messages = [{"role": "user", "content": "What is a large language model?"}]

tokenizer = AutoTokenizer.from_pretrained(model)
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
pipeline = transformers.pipeline(
    "text-generation",
    model=model,
    torch_dtype=torch.float16,
    device_map="auto",
)

outputs = pipeline(prompt, max_new_tokens=256, do_sample=True, temperature=0.7, top_k=50, top_p=0.95)
print(outputs[0]["generated_text"])
```
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/Yuma42__Llama3.1-IgneousIguana-8B-details)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |31.48|
|IFEval (0-Shot)    |81.33|
|BBH (3-Shot)       |31.99|
|MATH Lvl 5 (4-Shot)|21.98|
|GPQA (0-shot)      | 8.05|
|MuSR (0-shot)      |12.47|
|MMLU-PRO (5-shot)  |33.04|

