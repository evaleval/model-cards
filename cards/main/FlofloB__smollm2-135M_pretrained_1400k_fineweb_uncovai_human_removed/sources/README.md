---
library_name: transformers
license: apache-2.0
base_model: FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_human_removed
tags:
- generated_from_trainer
model-index:
- name: smollm2-135M_pretrained_1400k_fineweb_uncovai_human_removed
  results: []
---

<!-- This model card has been generated automatically according to the information the Trainer had access to. You
should probably proofread and complete it, then remove this comment. -->

# smollm2-135M_pretrained_1400k_fineweb_uncovai_human_removed

This model is a fine-tuned version of [FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_human_removed](https://huggingface.co/FlofloB/smollm2-135M_pretrained_1200k_fineweb_uncovai_human_removed) on an unknown dataset.

## Model description

More information needed

## Intended uses & limitations

More information needed

## Training and evaluation data

More information needed

## Training procedure

### Training hyperparameters

The following hyperparameters were used during training:
- learning_rate: 0.0005
- train_batch_size: 16
- eval_batch_size: 8
- seed: 42
- gradient_accumulation_steps: 8
- total_train_batch_size: 128
- optimizer: Use adamw_torch with betas=(0.9,0.999) and epsilon=1e-08 and optimizer_args=No additional optimizer arguments
- lr_scheduler_type: linear
- num_epochs: 1
- mixed_precision_training: Native AMP

### Training results



### Framework versions

- Transformers 4.47.0
- Pytorch 2.5.1+cu121
- Datasets 3.2.0
- Tokenizers 0.21.0
