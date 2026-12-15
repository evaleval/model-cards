---
license: llama3.1
license_name: llama3.1-community-license
license_link: LICENSE
base_model:
- meta-llama/Llama-3.1-8B
---
# Model Card

**Built with Llama.** This model is a fine-tune of Meta Llama 3.1 8B.

## Model Description

This is a completely uncensored model that has been trained to excel at roleplaying and creative writing. It can utilize the full 131K context.

## Prompt Format

The model uses the following prompt format:

```
__SYSTEM__: system message here
__USER__: user message here
__ASSISTANT__: assistant message here
```

The model is capable of multi-turn conversations. A system message is not required, however, performance can improve if detailed instructions are provided in a system message.

**Important:** the recommended default temperature for this model is 0.7. Setting the temperature to 1.0 can sometimes result in nonsensical output.

## License

This model is a derivative work of Meta Llama 3.1 and is distributed under the [Llama 3.1 Community License](LICENSE). Use of the model is subject to Meta's [Acceptable Use Policy](USE_POLICY.md). If you redistribute this model or a derivative of it, the same license terms apply, including the attribution requirements in Section 1(b).

Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.
