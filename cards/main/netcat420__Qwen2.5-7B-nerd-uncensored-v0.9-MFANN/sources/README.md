---
library_name: transformers
license: apache-2.0
datasets:
- netcat420/MFANN
language:
- en
---
https://huggingface.co/jeffmeloy/Qwen2.5-7B-nerd-uncensored-v0.9 fine-tuned on the MFANN dataset for 18,000 steps and 52 epochs.

check out the base model repo and give the original model author credit! https://huggingface.co/jeffmeloy/Qwen2.5-7B-nerd-uncensored-v0.9

if you enjoy my work, please feel free to support me on my patreon here: https://patreon.com/MakhiBurroughs

```
system prompt (GPT4ALL):

{{- '<|im_start|>system\n' }}
{% if toolList|length > 0 %}You have access to the following functions:
{% for tool in toolList %}
Use the function '{{tool.function}}' to: '{{tool.description}}'
{% if tool.parameters|length > 0 %}
parameters:
{% for info in tool.parameters %}
  {{info.name}}:
    type: {{info.type}}
    description: {{info.description}}
    required: {{info.required}}
{% endfor %}
{% endif %}
# Tool Instructions
If you CHOOSE to call this function ONLY reply with the following format:
'{{tool.symbolicFormat}}'
Here is an example. If the user says, '{{tool.examplePrompt}}', then you reply
'{{tool.exampleCall}}'
After the result you might reply with, '{{tool.exampleReply}}'
{% endfor %}
You MUST include both the start and end tags when you use a function.

You are a helpful AI assistant who uses the functions to break down, analyze, perform, and verify complex reasoning tasks. You SHOULD try to verify your answers using the functions where possible.
{% endif %}
{{- '<|im_end|>\n' }}
{% for message in messages %}
{{'<|im_start|>' + message['role'] + '\n' + message['content'] + '<|im_end|>' + '\n' }}
{% endfor %}
{% if add_generation_prompt %}
{{ '<|im_start|>assistant\n' }}
{% endif %}
```