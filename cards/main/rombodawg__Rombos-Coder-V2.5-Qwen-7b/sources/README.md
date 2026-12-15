---
license: apache-2.0
license_link: https://huggingface.co/Qwen/Qwen2.5-Coder-14B/blob/main/LICENSE
language:
- en
base_model:
- Qwen/Qwen2.5-Coder-7B-Instruct
pipeline_tag: text-generation
library_name: transformers
tags:
- code
- qwen
- qwen-coder
- codeqwen
---
# Rombos-Coder-V2.5-Qwen-7b

![image/jpeg](https://cdn-uploads.huggingface.co/production/uploads/642cc1c253e76b4c2286c58e/QErypCEKD5OZLxUcSmYaR.jpeg)

Rombos-Coder-V2.5-Qwen-7b is a continues finetuned version of Qwen2.5-Coder-7B-Instruct. I took it upon myself to merge the instruct model with the base model myself using the *
Ties* merge method as demonstrated in my own "Continuous Finetuning" method (Linked bellow).

https://docs.google.com/document/d/1OjbjU5AOz4Ftn9xHQrX3oFQGhQ6RDUuXQipnQ9gn6tU/edit?usp=sharing

 
This version of the model shows higher performance than the original instruct and base models. 

Quants: (Coming soon)

GGUF: 

- https://huggingface.co/bartowski/Rombos-Coder-V2.5-Qwen-7b-GGUF

- https://huggingface.co/mradermacher/Rombos-Coder-V2.5-Qwen-7b-i1-GGUF

EXL2: 

Benchmarks: (Coming soon)