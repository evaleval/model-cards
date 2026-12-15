---
base_model: HuggingFaceTB/SmolLM2-360M
datasets:
- SmallDoge/SmallThoughts
library_name: transformers
model_name: HuggingFaceTB/SmolLM2-360M
tags:
- generated_from_trainer
- SmallDoge/SmallThoughts
- trl
- sft
licence: license
---

# Model Card for HuggingFaceTB/SmolLM2-360M

This model is a fine-tuned version of [HuggingFaceTB/SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M) on the [['SmallDoge/SmallThoughts']](https://huggingface.co/datasets/['SmallDoge/SmallThoughts']) dataset.
It has been trained using [TRL](https://github.com/huggingface/trl).

## Quick start

```python
from transformers import pipeline

question = "If you had a time machine, but could only go to the past or the future once and never return, which would you choose and why?"
generator = pipeline("text-generation", model="assskelad/smollm2-360M-sft_SmallThoughts", device="cuda")
output = generator([{"role": "user", "content": question}], max_new_tokens=128, return_full_text=False)[0]
print(output["generated_text"])
```

## Training procedure

 


This model was trained with SFT.

### Framework versions

- TRL: 0.15.2
- Transformers: 4.49.0
- Pytorch: 2.6.0+cu126
- Datasets: 3.3.2
- Tokenizers: 0.21.0

## Citations



Cite TRL as:
    
```bibtex
@misc{vonwerra2022trl,
	title        = {{TRL: Transformer Reinforcement Learning}},
	author       = {Leandro von Werra and Younes Belkada and Lewis Tunstall and Edward Beeching and Tristan Thrush and Nathan Lambert and Shengyi Huang and Kashif Rasul and Quentin GallouГ©dec},
	year         = 2020,
	journal      = {GitHub repository},
	publisher    = {GitHub},
	howpublished = {\url{https://github.com/huggingface/trl}}
}
```