---
license: apache-2.0
language:
- en
base_model:
- prithivMLmods/Viper-Coder-v1.6-r999
pipeline_tag: text-generation
library_name: transformers
tags:
- coder
- text-generation-inference
- viper
- StreamlinedMemory
- Qwen
- chemistry
- code
model-index:
- name: Viper-Coder-v1.7-Vsm6
  results:
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: IFEval (0-Shot)
      type: wis-k/instruction-following-eval
      split: train
      args:
        num_few_shot: 0
    metrics:
    - type: inst_level_strict_acc and prompt_level_strict_acc
      value: 50.04
      name: averaged accuracy
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: BBH (3-Shot)
      type: SaylorTwift/bbh
      split: test
      args:
        num_few_shot: 3
    metrics:
    - type: acc_norm
      value: 49.53
      name: normalized accuracy
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: MATH Lvl 5 (4-Shot)
      type: lighteval/MATH-Hard
      split: test
      args:
        num_few_shot: 4
    metrics:
    - type: exact_match
      value: 46.45
      name: exact match
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
      name: Open LLM Leaderboard
  - task:
      type: text-generation
      name: Text Generation
    dataset:
      name: GPQA (0-shot)
      type: Idavidrein/gpqa
      split: train
      args:
        num_few_shot: 0
    metrics:
    - type: acc_norm
      value: 19.57
      name: acc_norm
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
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
      value: 18.86
      name: acc_norm
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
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
      value: 47.64
      name: accuracy
    source:
      url: >-
        https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=prithivMLmods%2FViper-Coder-v1.7-Vsm6
      name: Open LLM Leaderboard
---
![aaaaaaaaaaaaa.png](https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/-cRvRllhl7ZgCEdfZdaxx.png)

# **Viper-Coder-v1.7-Vsm6**  

> Viper-Coder-v1.7-Vsm6 is based on the Qwen 2.5 14B modality architecture, designed to enhance coding efficiency and computational reasoning. This model is optimized for streamlined memory usage, avoiding unwanted textual token generation, and excelling in coding, explanatory reasoning, mathematical problem-solving, and technical tasks. It has been fine-tuned using specialized datasets to improve code generation, structured programming logic, and problem-solving capabilities.  

## **Key Improvements**  
1. **Optimized for Coding**: The model specializes in generating high-quality, structured code with minimal redundant tokens, ensuring efficient execution.  
2. **Enhanced Memory Utilization**: Implements streamlined memory optimization to reduce computational overhead and improve performance.  
3. **Superior Reasoning Capabilities**: Excels in solving complex mathematical and algorithmic problems with logical and structured explanations.  
4. **Long-Context Support**: Supports up to 128K tokens for input context and can generate up to 8K tokens in a single output, making it ideal for detailed coding responses.  
5. **Reduced Unwanted Textual Tokens**: Ensures a more focused output for coding tasks by minimizing excessive textual responses.  

## **Quickstart with transformers**  

Here is a code snippet with `apply_chat_template` to show you how to load the tokenizer and model and generate content:  

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "prithivMLmods/Viper-Coder-v1.7-Vsm6"

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype="auto",
    device_map="auto"
)
tokenizer = AutoTokenizer.from_pretrained(model_name)

prompt = "Write a Python function to find the Fibonacci sequence."
messages = [
    {"role": "system", "content": "You are an advanced coding assistant."},
    {"role": "user", "content": prompt}
]
text = tokenizer.apply_chat_template(
    messages,
    tokenize=False,
    add_generation_prompt=True
)
model_inputs = tokenizer([text], return_tensors="pt").to(model.device)

generated_ids = model.generate(
    **model_inputs,
    max_new_tokens=512
)
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]

response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
print(response)
```  

## **Intended Use**  
1. **Code Generation & Optimization**:  
   Designed for developers, assisting in writing, refactoring, and optimizing code across multiple programming languages.  

2. **Algorithm & Mathematical Problem Solving**:  
   Provides precise explanations and solutions for computational and mathematical problems.  

3. **Technical Explanations & Documentation**:  
   Generates clear and structured explanations for coding concepts, libraries, and APIs.  

4. **Debugging Assistance**:  
   Helps analyze code snippets, detect errors, and suggest corrections.  

5. **Educational Use**:  
   Assists students and learners by breaking down complex programming topics into easily understandable sections.  

6. **Structured Data Processing**:  
   Capable of analyzing and generating structured outputs, such as JSON, XML, and tables, making it ideal for data science applications.  

## **Limitations**  
1. **Hardware Requirements**:  
   Requires high-memory GPUs or TPUs due to its large parameter size and long-context support.  

2. **Potential Bias in Responses**:  
   While designed to be neutral, outputs may still reflect biases present in training data.  

3. **Inconsistent Outputs in Creative Tasks**:  
   May produce variable results in storytelling and non-technical topics.  

4. **Limited Real-World Awareness**:  
   Does not have access to real-time events beyond its training cutoff.  

5. **Error Propagation in Extended Outputs**:  
   Minor errors in early responses may affect overall coherence in long-form code outputs.  

6. **Prompt Sensitivity**:  
   The effectiveness of responses may depend on how well the input prompt is structured.
# [Open LLM Leaderboard Evaluation Results](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard)
Detailed results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/prithivMLmods__Viper-Coder-v1.7-Vsm6-details)!
Summarized results can be found [here](https://huggingface.co/datasets/open-llm-leaderboard/contents/viewer/default/train?q=prithivMLmods%2FViper-Coder-v1.7-Vsm6&sort[column]=Average%20%E2%AC%86%EF%B8%8F&sort[direction]=desc)!

|      Metric       |Value (%)|
|-------------------|--------:|
|**Average**        |    38.68|
|IFEval (0-Shot)    |    50.04|
|BBH (3-Shot)       |    49.53|
|MATH Lvl 5 (4-Shot)|    46.45|
|GPQA (0-shot)      |    19.57|
|MuSR (0-shot)      |    18.86|
|MMLU-PRO (5-shot)  |    47.64|