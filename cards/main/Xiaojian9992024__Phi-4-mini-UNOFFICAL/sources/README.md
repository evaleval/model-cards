---
base_model:
- microsoft/phi-4
library_name: transformers
tags:
- mergekit
- merge

---
# merge

This is a merge of pre-trained language models created using [mergekit](https://github.com/cg123/mergekit).

## Merge Details
### Merge Method

This model was merged using the passthrough merge method.

### Models Merged

The following models were included in the merge:
* [microsoft/phi-4](https://huggingface.co/microsoft/phi-4)

### Configuration

The following YAML configuration was used to produce this model:

```yaml
slices:
  - sources:
      - model: microsoft/phi-4
        layer_range: [0, 8]  # Keep only the first 8 layers, creating about 3.7B parameters
merge_method: passthrough  # Directly pass through the selected layers
```
