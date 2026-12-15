---
license: bsd-3-clause-clear
---

# Nova: Generative Language Models for Assembly Code with Hierarchical Attention and Contrastive Learning

<!-- ## Abstract
Binary code analysis is the foundation of crucial tasks in the security domain; thus building effective binary analysis techniques is more important than ever. Large language models (LLMs) although have brought impressive improvement to source code tasks, do not directly generalize to assembly code due to the unique challenges of assembly: (1) the low information density of assembly and (2) the diverse optimizations in assembly code. To overcome these challenges, this work proposes a hierarchical attention mechanism that builds attention summaries to capture the semantics more effectively and designs contrastive learning objectives to train LLMs to learn assembly optimization. Equipped with these techniques, this work develops Nova, a generative LLM for assembly code. Nova outperforms existing techniques on binary code decompilation by up to 14.84 -- 21.58% higher Pass@1 and Pass@10, and outperforms the latest binary code similarity detection techniques by up to 6.17% Recall@1, showing promising abilities on both assembly generation and understanding tasks.
 -->

Model artifact for paper, Nova: Generative Language Models for Assembly Code with Hierarchical Attention and Contrastive Learning (ICLR 2025)

## Citation
```
@inproceedings{nova,
    title = {{Nova: Generative Language Models for Assembly Code with Hierarchical Attention and Contrastive Learning}},
    author = {Jiang, Nan and Wang, Chengxiao and Liu, Kevin and Xu, Xiangzhe and Tan, Lin and Zhang, Xiangyu and Babkin, Petr},
    booktitle = {The Thirteenth International Conference on Learning Representations},
    year = {2025},
    url = {https://openreview.net/forum?id=4ytRL3HJrq}
}
```

## Introduction of Nova
Nova is pre-trained with the language modeling objective starting from DeepSeek-Coder checkpoints, using the disassembly code from [AnghaBench](https://github.com/albertan017/LLM4Decompile) and C/C++ program compiled from [The-Stack](https://huggingface.co/datasets/bigcode/the-stack).

This is the repository of the foundation model of Nova, with 1.3B parameters.
The other models in this series:
- [Nova-1.3b-bcr](https://huggingface.co/lt-asset/nova-1.3b-bcr): Nova-1.3b model further instruction-tuned for binary code recovery.
- [Nova-6.7b](https://huggingface.co/lt-asset/nova-6.7b): Foundation model for binary code with 6.7B parameters.
- [Nova-6.7b-bcr](https://huggingface.co/lt-asset/nova-6.7b-bcr): Nova-6.7b model further instruction-tuned for binary code recovery.

## Environment
```bash
conda create -n nova python=3.10
conda activate nova
pip install -r requirements.txt
```

Or use a docker image:
```bash
docker pull jiang719/nova
docker run --gpus all -it jiang719/nova
```
