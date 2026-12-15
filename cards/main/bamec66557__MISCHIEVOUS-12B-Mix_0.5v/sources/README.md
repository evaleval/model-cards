---
language:
- en
- ko
license: apache-2.0
library_name: transformers
tags:
- mergekit
- merge
- text-generation-inference
- not-for-all-audiences
base_model:
- bamec66557/MISCHIEVOUS-12B-Mix_0.4v
- bamec66557/MISCHIEVOUS-12B-Mix_0.3v
new_version: bamec66557/MISCHIEVOUS-12B-Mix_0.5v
model-index:
- name: MISCHIEVOUS-12B-Mix_0.5v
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
      value: 37.46
      name: strict accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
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
      value: 34.18
      name: normalized accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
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
      value: 12.69
      name: exact match
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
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
      value: 9.4
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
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
      value: 11.54
      name: acc_norm
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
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
      value: 29.57
      name: accuracy
    source:
      url: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard?query=bamec66557/MISCHIEVOUS-12B-Mix_0.5v
      name: Open LLM Leaderboard
---

<a href="#" target="_blank"><img src="https://huggingface.co/bamec66557/MISCHIEVOUS-12B/resolve/main/00001-321918068.gif"></a>

# [GGUF] 

* [ Q4_K_M.gguf ](https://huggingface.co/bamec66557/MISCHIEVOUS-12B-Mix_0.5v-Q4_K_M-GGUF)

# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details

* Description: Merging MISCHIEVOUS-12B-Mix models with sliced slerp

* Metadata and Rationale
  model_description: This configuration merges two versions of the MISCHIEVOUS-12B-Mix model: 0.4v and 0.3v. 0.3v was further fine-tuned on a specific dataset (ADD DATASET NAME HERE if known). The sliced slerp approach allows for layer-specific control over the merging process.

### Merge Method

This model was merged using the SLERP merge method.

### Models Merged

The following models were included in the merge:
* [bamec66557/MISCHIEVOUS-12B-Mix_0.4v](https://huggingface.co/bamec66557/MISCHIEVOUS-12B-Mix_0.4v)
* [bamec66557/MISCHIEVOUS-12B-Mix_0.3v](https://huggingface.co/bamec66557/MISCHIEVOUS-12B-Mix_0.3v)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
description: Merging MISCHIEVOUS-12B-Mix models with sliced slerp

# Metadata and Rationale
model_description: |
  This configuration merges two versions of the MISCHIEVOUS-12B-Mix model: 0.4v and 0.3v.
  0.3v was further fine-tuned on a specific dataset (ADD DATASET NAME HERE if known).
  The sliced slerp approach allows for layer-specific control over the merging process.

base_model: bamec66557/MISCHIEVOUS-12B-Mix_0.4v
dtype: bfloat16
merge_method: slerp
tokenizer_source: union

# Slices Configuration (Layer-Specific Merging)
slices:
  - sources:
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.4v
        layer_range: [0, 10]
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.3v
        layer_range: [0, 10]
    parameters:
      t:
        - name: self_attn
          value: [0.8, 0.85, 0.9, 0.95, 1.0]
        - name: mlp
          value: [0.9, 0.95, 1.0, 1.05, 1.1]
        - name: layer_norm
          value: [0.6, 0.65, 0.7, 0.75, 0.8]
        - name: embed_tokens
          value: [1.0]

  - sources:
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.4v
        layer_range: [10, 20]
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.3v
        layer_range: [10, 20]
    parameters:
      t:
        - name: self_attn
          value: [0.7, 0.75, 0.8, 0.85, 0.9]
        - name: mlp
          value: [1.0, 0.95, 0.9, 0.85, 0.8]
        - name: layer_norm
          value: [0.5, 0.55, 0.6, 0.65, 0.7]
        - name: embed_tokens
          value: [1.0]

  - sources:
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.4v
        layer_range: [20, 30]
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.3v
        layer_range: [20, 30]
    parameters:
      t:
        - name: self_attn
          value: [0.6, 0.65, 0.7, 0.75, 0.8]
        - name: mlp
          value: [0.8, 0.75, 0.7, 0.65, 0.6]
        - name: layer_norm
          value: [0.4, 0.45, 0.5, 0.55, 0.6]
        - name: embed_tokens
          value: [1.0]

  - sources:
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.4v
        layer_range: [30, 40]
      - model: bamec66557/MISCHIEVOUS-12B-Mix_0.3v
        layer_range: [30, 40]
    parameters:
      t:
        - name: self_attn
          value: [0.9, 1.0, 1.1, 1.2, 1.3]
        - name: mlp
          value: [0.7, 0.65, 0.6, 0.55, 0.5]
        - name: layer_norm
          value: [0.7, 0.75, 0.8, 0.85, 0.9]
        - name: embed_tokens
          value: [1.0]

# Regularization (Prevent Overfitting During Merging)
regularization:
  - method: weight_clipping
    clip_range: [-0.2, 0.2]
  - method: random_noise
    scale: 0.015
  - method: l2_norm
    scale: 0.01

# Postprocessing (Enhance Merged Model Quality)
postprocessing:
  - operation: random_noise
    scale: 0.0025
  - operation: non_linear_scaling
    parameters:
      function: tanh
  - operation: sharpening
    intensity: 0.3
  - operation: gaussian_smoothing
    sigma: 1.5
  - operation: smoothing
    parameters:
      adaptive: true
      range: [0.8, 1.2]
      kernel_size: 5
  - operation: normalize
  - operation: dynamic_scaling
    scale_range: [0.75, 1.25]

# Evaluation (Crucial for Assessing Merge Quality)
evaluation:
  metrics:
    - perplexity
    - accuracy # If applicable (e.g., classification tasks)
    - bleu # For translation tasks
    - rouge # For summarization tasks
  datasets:
    - wikitext # General language understanding
    - lambada # Long-range dependency modeling
    - (ADD RELEVANT TASK-SPECIFIC DATASETS HERE)
  prompts: # Example prompts – REPLACE WITH YOUR OWN
    - "The quick brown fox jumps over the lazy dog."
    - "Translate 'Thank you' to Spanish:"
    - "Write a short summary of the French Revolution."

# Logging and Output
logging:
  output_dir: ./merged_models
  log_level: INFO

# Optional: Ties Merging (Advanced Technique)
# ties:
#   enabled: true
#   method: greedy # Or "optimal", "random"
#   layers: [0, 10, 20, 30] # Example layers for ties merging
```

```toml
[2024-12-16 20:48:34] [INFO] Merge configuration saved in /tmp/tmpbiob0b1i/merged/config.yaml
[2024-12-16 20:48:34] [INFO] Creating repo MISCHIEVOUS-12B-Mix_0.5v
[2024-12-16 20:48:35] [INFO] Repo created: https://huggingface.co/bamec66557/MISCHIEVOUS-12B-Mix_0.5v
[2024-12-16 20:48:35] [INFO] Running mergekit-yaml config.yaml merge --copy-tokenizer --cuda --low-cpu-memory --allow-crimes --lora-merge-cache /tmp/tmpbiob0b1i/.lora_cache
[2024-12-16 20:48:38] [INFO] 
[2024-12-16 20:48:38] [INFO] 
[2024-12-16 20:49:01] [INFO] Warmup loader cache:   0%|          | 0/2 [00:00<?, ?it/s][A
[2024-12-16 20:49:01] [INFO] 
[2024-12-16 20:49:32] [INFO] Warmup loader cache:  50%|█████     | 1/2 [00:22<00:22, 22.91s/it][A
[2024-12-16 20:49:32] [INFO] 
[2024-12-16 20:49:32] [INFO] Warmup loader cache: 100%|██████████| 2/2 [00:54<00:00, 27.76s/it][A
[2024-12-16 20:49:32] [INFO] Warmup loader cache: 100%|██████████| 2/2 [00:54<00:00, 27.03s/it]
[2024-12-16 20:49:36] [INFO] 
[2024-12-16 20:49:36] [INFO] 
[2024-12-16 20:49:39] [INFO] Executing graph:   0%|          | 0/1820 [00:00<?, ?it/s][A
[2024-12-16 20:49:39] [INFO] 
[2024-12-16 20:49:39] [INFO] Building tokenizer permutations:   0%|          | 0/2 [00:00<?, ?it/s][A
[2024-12-16 20:49:39] [INFO] Building tokenizer permutations: 100%|██████████| 2/2 [00:00<00:00,  6.91it/s]
[2024-12-16 20:49:39] [INFO] 
[2024-12-16 20:49:39] [INFO] 
[2024-12-16 20:49:49] [INFO] Executing graph:   0%|          | 2/1820 [00:03<55:11,  1.82s/it][A
[2024-12-16 20:49:49] [INFO] 
[2024-12-16 20:50:00] [INFO] Executing graph:   0%|          | 6/1820 [00:13<1:10:05,  2.32s/it][A
[2024-12-16 20:50:00] [INFO] 
[2024-12-16 20:50:10] [INFO] Executing graph:   0%|          | 7/1820 [00:24<2:03:15,  4.08s/it][A
[2024-12-16 20:50:10] [INFO] 
[2024-12-16 20:50:20] [INFO] Executing graph:   1%|          | 12/1820 [00:34<1:24:27,  2.80s/it][A
[2024-12-16 20:50:20] [INFO] 
[2024-12-16 20:50:21] [INFO] Executing graph:   1%|          | 13/1820 [00:44<1:58:33,  3.94s/it][A
[2024-12-16 20:50:21] [INFO] 
[2024-12-16 20:50:23] [INFO] Executing graph:   1%|▏         | 23/1820 [00:45<40:35,  1.36s/it]  [A
[2024-12-16 20:50:23] [INFO] 
[2024-12-16 20:50:24] [INFO] Executing graph:   2%|▏         | 28/1820 [00:47<29:35,  1.01it/s][A
[2024-12-16 20:50:24] [INFO] 
[2024-12-16 20:50:26] [INFO] Executing graph:   2%|▏         | 33/1820 [00:48<22:21,  1.33it/s][A
[2024-12-16 20:50:26] [INFO] 
[2024-12-16 20:50:27] [INFO] Executing graph:   4%|▎         | 68/1820 [00:50<06:29,  4.50it/s][A
[2024-12-16 20:50:27] [INFO] 
[2024-12-16 20:50:28] [INFO] Executing graph:   4%|▍         | 77/1820 [00:51<05:55,  4.90it/s][A
[2024-12-16 20:50:28] [INFO] 
[2024-12-16 20:50:30] [INFO] Executing graph:   5%|▍         | 86/1820 [00:52<05:20,  5.40it/s][A
[2024-12-16 20:50:30] [INFO] 
[2024-12-16 20:50:32] [INFO] Executing graph:   6%|▌         | 113/1820 [00:54<03:39,  7.77it/s][A
[2024-12-16 20:50:32] [INFO] 
[2024-12-16 20:50:34] [INFO] Executing graph:   7%|▋         | 123/1820 [00:56<04:15,  6.64it/s][A
[2024-12-16 20:50:34] [INFO] 
[2024-12-16 20:50:37] [INFO] Executing graph:   9%|▊         | 158/1820 [00:58<02:50,  9.75it/s][A
[2024-12-16 20:50:37] [INFO] 
[2024-12-16 20:50:38] [INFO] Executing graph:   9%|▉         | 169/1820 [01:01<03:23,  8.12it/s][A
[2024-12-16 20:50:38] [INFO] 
[2024-12-16 20:50:49] [INFO] Executing graph:  11%|█         | 201/1820 [01:02<02:16, 11.84it/s][A
[2024-12-16 20:50:49] [INFO] 
[2024-12-16 20:50:50] [INFO] Executing graph:  11%|█         | 201/1820 [01:13<02:16, 11.84it/s][A
[2024-12-16 20:50:50] [INFO] 
[2024-12-16 20:50:52] [INFO] Executing graph:  12%|█▏        | 213/1820 [01:14<06:49,  3.93it/s][A
[2024-12-16 20:50:52] [INFO] 
[2024-12-16 20:50:54] [INFO] Executing graph:  14%|█▎        | 248/1820 [01:16<04:22,  5.98it/s][A
[2024-12-16 20:50:54] [INFO] 
[2024-12-16 20:50:56] [INFO] Executing graph:  15%|█▍        | 264/1820 [01:18<04:13,  6.15it/s][A
[2024-12-16 20:50:56] [INFO] 
[2024-12-16 20:50:58] [INFO] Executing graph:  16%|█▌        | 293/1820 [01:20<03:15,  7.80it/s][A
[2024-12-16 20:50:58] [INFO] 
[2024-12-16 20:51:00] [INFO] Executing graph:  17%|█▋        | 307/1820 [01:22<03:25,  7.35it/s][A
[2024-12-16 20:51:00] [INFO] 
[2024-12-16 20:51:03] [INFO] Executing graph:  19%|█▊        | 338/1820 [01:24<02:39,  9.27it/s][A
[2024-12-16 20:51:03] [INFO] 
[2024-12-16 20:51:05] [INFO] Executing graph:  19%|█▉        | 351/1820 [01:27<02:58,  8.23it/s][A
[2024-12-16 20:51:05] [INFO] 
[2024-12-16 20:51:07] [INFO] Executing graph:  21%|██        | 383/1820 [01:28<02:20, 10.26it/s][A
[2024-12-16 20:51:07] [INFO] 
[2024-12-16 20:51:09] [INFO] Executing graph:  22%|██▏       | 396/1820 [01:31<02:40,  8.86it/s][A
[2024-12-16 20:51:09] [INFO] 
[2024-12-16 20:51:11] [INFO] Executing graph:  24%|██▎       | 428/1820 [01:33<02:08, 10.84it/s][A
[2024-12-16 20:51:11] [INFO] 
[2024-12-16 20:51:13] [INFO] Executing graph:  24%|██▍       | 441/1820 [01:35<02:29,  9.21it/s][A
[2024-12-16 20:51:13] [INFO] 
[2024-12-16 20:51:15] [INFO] Executing graph:  26%|██▌       | 473/1820 [01:37<02:00, 11.15it/s][A
[2024-12-16 20:51:15] [INFO] 
[2024-12-16 20:51:17] [INFO] Executing graph:  27%|██▋       | 485/1820 [01:39<02:24,  9.26it/s][A
[2024-12-16 20:51:17] [INFO] 
[2024-12-16 20:51:20] [INFO] Executing graph:  28%|██▊       | 518/1820 [01:41<01:54, 11.36it/s][A
[2024-12-16 20:51:20] [INFO] 
[2024-12-16 20:51:22] [INFO] Executing graph:  29%|██▉       | 531/1820 [01:44<02:15,  9.52it/s][A
[2024-12-16 20:51:22] [INFO] 
[2024-12-16 20:51:24] [INFO] Executing graph:  31%|███       | 563/1820 [01:46<01:50, 11.42it/s][A
[2024-12-16 20:51:24] [INFO] 
[2024-12-16 20:51:25] [INFO] Executing graph:  32%|███▏      | 575/1820 [01:48<02:12,  9.43it/s][A
[2024-12-16 20:51:25] [INFO] 
[2024-12-16 20:51:36] [INFO] Executing graph:  33%|███▎      | 606/1820 [01:49<01:34, 12.81it/s][A
[2024-12-16 20:51:36] [INFO] 
[2024-12-16 20:51:38] [INFO] Executing graph:  34%|███▍      | 622/1820 [02:00<04:24,  4.54it/s][A
[2024-12-16 20:51:38] [INFO] 
[2024-12-16 20:51:41] [INFO] Executing graph:  36%|███▌      | 653/1820 [02:02<03:04,  6.34it/s][A
[2024-12-16 20:51:41] [INFO] 
[2024-12-16 20:51:42] [INFO] Executing graph:  37%|███▋      | 670/1820 [02:04<02:55,  6.54it/s][A
[2024-12-16 20:51:42] [INFO] 
[2024-12-16 20:51:45] [INFO] Executing graph:  38%|███▊      | 698/1820 [02:06<02:16,  8.20it/s][A
[2024-12-16 20:51:45] [INFO] 
[2024-12-16 20:51:47] [INFO] Executing graph:  39%|███▉      | 713/1820 [02:09<02:22,  7.74it/s][A
[2024-12-16 20:51:47] [INFO] 
[2024-12-16 20:51:49] [INFO] Executing graph:  41%|████      | 743/1820 [02:10<01:51,  9.66it/s][A
[2024-12-16 20:51:49] [INFO] 
[2024-12-16 20:51:51] [INFO] Executing graph:  42%|████▏     | 757/1820 [02:13<02:03,  8.61it/s][A
[2024-12-16 20:51:51] [INFO] 
[2024-12-16 20:51:53] [INFO] Executing graph:  43%|████▎     | 788/1820 [02:15<01:37, 10.57it/s][A
[2024-12-16 20:51:53] [INFO] 
[2024-12-16 20:51:55] [INFO] Executing graph:  44%|████▍     | 801/1820 [02:17<01:52,  9.04it/s][A
[2024-12-16 20:51:55] [INFO] 
[2024-12-16 20:51:57] [INFO] Executing graph:  46%|████▌     | 833/1820 [02:19<01:29, 11.00it/s][A
[2024-12-16 20:51:57] [INFO] 
[2024-12-16 20:51:59] [INFO] Executing graph:  46%|████▋     | 846/1820 [02:21<01:44,  9.31it/s][A
[2024-12-16 20:51:59] [INFO] 
[2024-12-16 20:52:02] [INFO] Executing graph:  48%|████▊     | 878/1820 [02:23<01:23, 11.22it/s][A
[2024-12-16 20:52:02] [INFO] 
[2024-12-16 20:52:04] [INFO] Executing graph:  49%|████▉     | 891/1820 [02:26<01:38,  9.44it/s][A
[2024-12-16 20:52:04] [INFO] 
[2024-12-16 20:52:06] [INFO] Executing graph:  51%|█████     | 923/1820 [02:28<01:19, 11.32it/s][A
[2024-12-16 20:52:06] [INFO] 
[2024-12-16 20:52:08] [INFO] Executing graph:  51%|█████▏    | 935/1820 [02:30<01:34,  9.36it/s][A
[2024-12-16 20:52:08] [INFO] 
[2024-12-16 20:52:10] [INFO] Executing graph:  53%|█████▎    | 968/1820 [02:32<01:14, 11.41it/s][A
[2024-12-16 20:52:10] [INFO] 
[2024-12-16 20:52:11] [INFO] Executing graph:  54%|█████▍    | 980/1820 [02:34<01:29,  9.41it/s][A
[2024-12-16 20:52:11] [INFO] 
[2024-12-16 20:52:23] [INFO] Executing graph:  56%|█████▌    | 1011/1820 [02:35<01:03, 12.76it/s][A
[2024-12-16 20:52:23] [INFO] 
[2024-12-16 20:52:24] [INFO] Executing graph:  56%|█████▋    | 1027/1820 [02:47<02:54,  4.56it/s][A
[2024-12-16 20:52:24] [INFO] 
[2024-12-16 20:52:27] [INFO] Executing graph:  58%|█████▊    | 1058/1820 [02:48<01:59,  6.36it/s][A
[2024-12-16 20:52:27] [INFO] 
[2024-12-16 20:52:29] [INFO] Executing graph:  59%|█████▉    | 1075/1820 [02:51<01:53,  6.55it/s][A
[2024-12-16 20:52:29] [INFO] 
[2024-12-16 20:52:31] [INFO] Executing graph:  61%|██████    | 1103/1820 [02:52<01:26,  8.25it/s][A
[2024-12-16 20:52:31] [INFO] 
[2024-12-16 20:52:33] [INFO] Executing graph:  61%|██████▏   | 1118/1820 [02:55<01:30,  7.77it/s][A
[2024-12-16 20:52:33] [INFO] 
[2024-12-16 20:52:35] [INFO] Executing graph:  63%|██████▎   | 1148/1820 [02:57<01:08,  9.75it/s][A
[2024-12-16 20:52:35] [INFO] 
[2024-12-16 20:52:37] [INFO] Executing graph:  64%|██████▍   | 1162/1820 [02:59<01:15,  8.66it/s][A
[2024-12-16 20:52:37] [INFO] 
[2024-12-16 20:52:39] [INFO] Executing graph:  66%|██████▌   | 1193/1820 [03:01<00:59, 10.54it/s][A
[2024-12-16 20:52:39] [INFO] 
[2024-12-16 20:52:41] [INFO] Executing graph:  66%|██████▋   | 1206/1820 [03:03<01:07,  9.03it/s][A
[2024-12-16 20:52:41] [INFO] 
[2024-12-16 20:52:44] [INFO] Executing graph:  68%|██████▊   | 1238/1820 [03:05<00:53, 10.98it/s][A
[2024-12-16 20:52:44] [INFO] 
[2024-12-16 20:52:46] [INFO] Executing graph:  69%|██████▊   | 1251/1820 [03:08<01:01,  9.28it/s][A
[2024-12-16 20:52:46] [INFO] 
[2024-12-16 20:52:48] [INFO] Executing graph:  70%|███████   | 1283/1820 [03:10<00:48, 11.17it/s][A
[2024-12-16 20:52:48] [INFO] 
[2024-12-16 20:52:50] [INFO] Executing graph:  71%|███████   | 1296/1820 [03:12<00:55,  9.39it/s][A
[2024-12-16 20:52:50] [INFO] 
[2024-12-16 20:52:52] [INFO] Executing graph:  73%|███████▎  | 1328/1820 [03:14<00:43, 11.27it/s][A
[2024-12-16 20:52:52] [INFO] 
[2024-12-16 20:52:54] [INFO] Executing graph:  74%|███████▎  | 1340/1820 [03:16<00:51,  9.32it/s][A
[2024-12-16 20:52:54] [INFO] 
[2024-12-16 20:52:57] [INFO] Executing graph:  75%|███████▌  | 1373/1820 [03:18<00:39, 11.36it/s][A
[2024-12-16 20:52:57] [INFO] 
[2024-12-16 20:52:58] [INFO] Executing graph:  76%|███████▌  | 1385/1820 [03:20<00:46,  9.38it/s][A
[2024-12-16 20:52:58] [INFO] 
[2024-12-16 20:53:09] [INFO] Executing graph:  78%|███████▊  | 1416/1820 [03:22<00:31, 12.73it/s][A
[2024-12-16 20:53:09] [INFO] 
[2024-12-16 20:53:11] [INFO] Executing graph:  79%|███████▊  | 1432/1820 [03:33<01:26,  4.50it/s][A
[2024-12-16 20:53:11] [INFO] 
[2024-12-16 20:53:13] [INFO] Executing graph:  80%|████████  | 1463/1820 [03:35<00:56,  6.30it/s][A
[2024-12-16 20:53:13] [INFO] 
[2024-12-16 20:53:15] [INFO] Executing graph:  81%|████████▏ | 1480/1820 [03:37<00:52,  6.49it/s][A
[2024-12-16 20:53:15] [INFO] 
[2024-12-16 20:53:17] [INFO] Executing graph:  83%|████████▎ | 1508/1820 [03:39<00:38,  8.20it/s][A
[2024-12-16 20:53:17] [INFO] 
[2024-12-16 20:53:19] [INFO] Executing graph:  84%|████████▎ | 1523/1820 [03:41<00:38,  7.74it/s][A
[2024-12-16 20:53:19] [INFO] 
[2024-12-16 20:53:21] [INFO] Executing graph:  85%|████████▌ | 1553/1820 [03:43<00:27,  9.73it/s][A
[2024-12-16 20:53:21] [INFO] 
[2024-12-16 20:53:23] [INFO] Executing graph:  86%|████████▌ | 1567/1820 [03:45<00:29,  8.65it/s][A
[2024-12-16 20:53:23] [INFO] 
[2024-12-16 20:53:26] [INFO] Executing graph:  88%|████████▊ | 1598/1820 [03:47<00:20, 10.78it/s][A
[2024-12-16 20:53:26] [INFO] 
[2024-12-16 20:53:27] [INFO] Executing graph:  89%|████████▊ | 1612/1820 [03:49<00:22,  9.28it/s][A
[2024-12-16 20:53:27] [INFO] 
[2024-12-16 20:53:30] [INFO] Executing graph:  90%|█████████ | 1643/1820 [03:51<00:15, 11.34it/s][A
[2024-12-16 20:53:30] [INFO] 
[2024-12-16 20:53:31] [INFO] Executing graph:  91%|█████████ | 1656/1820 [03:54<00:17,  9.48it/s][A
[2024-12-16 20:53:31] [INFO] 
[2024-12-16 20:53:34] [INFO] Executing graph:  93%|█████████▎| 1688/1820 [03:55<00:11, 11.69it/s][A
[2024-12-16 20:53:34] [INFO] 
[2024-12-16 20:53:36] [INFO] Executing graph:  93%|█████████▎| 1701/1820 [03:58<00:12,  9.69it/s][A
[2024-12-16 20:53:36] [INFO] 
[2024-12-16 20:53:38] [INFO] Executing graph:  95%|█████████▌| 1733/1820 [03:59<00:07, 11.85it/s][A
[2024-12-16 20:53:38] [INFO] 
[2024-12-16 20:53:40] [INFO] Executing graph:  96%|█████████▌| 1746/1820 [04:02<00:07,  9.78it/s][A
[2024-12-16 20:53:40] [INFO] 
[2024-12-16 20:53:42] [INFO] Executing graph:  98%|█████████▊| 1778/1820 [04:04<00:03, 11.94it/s][A
[2024-12-16 20:53:42] [INFO] 
[2024-12-16 20:53:50] [INFO] Executing graph:  98%|█████████▊| 1791/1820 [04:06<00:02,  9.83it/s][A
[2024-12-16 20:53:50] [INFO] 
[2024-12-16 20:53:50] [INFO] Executing graph: 100%|██████████| 1820/1820 [04:14<00:00,  5.87it/s][A
[2024-12-16 20:53:50] [INFO] Executing graph: 100%|██████████| 1820/1820 [04:14<00:00,  7.14it/s]
[2024-12-16 20:53:51] [INFO] Command exited successfully
[2024-12-16 20:53:51] [INFO] Model merged successfully. Uploading to HF.
[2024-12-16 20:53:51] [INFO] Running upload_folder(repo_id=bamec66557/MISCHIEVOUS-12B-Mix_0.5v, folder_path=/tmp/tmpbiob0b1i/merged/merge)
[2024-12-16 20:54:48] [INFO] 
[2024-12-16 20:54:48] [INFO] 
[2024-12-16 20:55:15] [INFO]   0%|          | 0/6 [00:00<?, ?it/s][A
[2024-12-16 20:55:15] [INFO] 
[2024-12-16 20:55:34] [INFO]  17%|#6        | 1/6 [00:20<01:40, 20.19s/it][A
[2024-12-16 20:55:34] [INFO] 
[2024-12-16 20:55:55] [INFO]  33%|###3      | 2/6 [00:41<01:22, 20.59s/it][A
[2024-12-16 20:55:55] [INFO] 
[2024-12-16 20:56:17] [INFO]  50%|#####     | 3/6 [01:01<01:01, 20.62s/it][A
[2024-12-16 20:56:17] [INFO] 
[2024-12-16 20:56:32] [INFO]  67%|######6   | 4/6 [01:22<00:41, 20.74s/it][A
[2024-12-16 20:56:32] [INFO] 
[2024-12-16 20:56:32] [INFO]  83%|########3 | 5/6 [01:43<00:20, 20.96s/it][A
[2024-12-16 20:56:32] [INFO] 100%|##########| 6/6 [01:44<00:00, 17.39s/it]
[2024-12-16 20:56:33] [INFO] Process completed successfully
[2024-12-16 20:56:33] [INFO] Model successfully uploaded to HF: bamec66557/MISCHIEVOUS-12B-Mix_0.5v
```
```toml
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   APPENDIX: How to apply the Apache License to your work.

      To apply the Apache License to your work, attach the following
      boilerplate notice, with the fields enclosed by brackets "[]"
      replaced with your own identifying information. (Don't include
      the brackets!)  The text should be enclosed in the appropriate
      comment syntax for the file format. We also recommend that a
      file or class name and description of purpose be included on the
      same "printed page" as the copyright notice for easier
      identification within third-party archives.

   Copyright [2024] [bamec66557|bamec nvodua]

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/bamec66557__MISCHIEVOUS-12B-Mix_0.5v-details)

|      Metric       |Value|
|-------------------|----:|
|Avg.               |22.47|
|IFEval (0-Shot)    |37.46|
|BBH (3-Shot)       |34.18|
|MATH Lvl 5 (4-Shot)|12.69|
|GPQA (0-shot)      | 9.40|
|MuSR (0-shot)      |11.54|
|MMLU-PRO (5-shot)  |29.57|

