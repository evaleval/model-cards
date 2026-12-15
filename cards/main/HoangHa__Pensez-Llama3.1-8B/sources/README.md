---
library_name: transformers
license: llama3.1
datasets:
- HoangHa/Pensez
language:
- en
- fr
---

# Results

lm harness with French bench

|             Tasks             |Version|Filter|n-shot|  Metric   |   |Value |   |Stderr|
|-------------------------------|-------|------|-----:|-----------|---|-----:|---|------|
|french_bench_arc_challenge     |Yaml   |none  |     5|acc        |↑  |0.4482|±  |0.0146|
|                               |       |none  |     5|acc_norm   |↑  |0.4816|±  |0.0146|
|french_bench_boolqa            |Yaml   |none  |     5|acc        |↑  |0.8371|±  |0.0278|
|                               |       |none  |     5|acc_norm   |↑  |0.8371|±  |0.0278|
|french_bench_fquadv2           |Yaml   |none  |     5|exact      |↑  |0.3100|±  |0.0164|
|                               |       |none  |     5|f1         |↑  |0.4392|±  |0.0161|
|french_bench_fquadv2_bool      |Yaml   |none  |     5|acc        |↑  |0.7462|±  |0.0154|
|                               |       |none  |     5|acc_norm   |↑  |0.7462|±  |0.0154|
|french_bench_fquadv2_genq      |Yaml   |none  |     5|f1         |↑  |0.3451|±  |0.0113|
|                               |       |none  |     5|rouge1     |↑  |0.3746|±  |   N/A|
|french_bench_fquadv2_hasAns    |Yaml   |none  |     5|exact      |↑  |0.5300|±  |0.0250|
|                               |       |none  |     5|f1         |↑  |0.7827|±  |0.0154|
|                               |       |none  |     5|rouge1     |↑  |0.7889|±  |   N/A|
|french_bench_grammar           |Yaml   |none  |     5|acc        |↑  |0.7647|±  |0.0390|
|french_bench_hellaswag         |Yaml   |none  |     5|acc        |↑  |0.4900|±  |0.0052|
|                               |       |none  |     5|acc_norm   |↑  |0.6423|±  |0.0050|
|french_bench_multifquad        |Yaml   |none  |     5|exact      |↑  |0.2000|±  |0.0200|
|                               |       |none  |     5|f1         |↑  |0.6739|±  |0.0141|
|                               |       |none  |     5|rouge1     |↑  |0.6822|±  |   N/A|
|french_bench_orangesum_abstract|Yaml   |none  |     5|rouge1     |↑  |0.3021|±  |   N/A|
|french_bench_orangesum_title   |Yaml   |none  |     5|rouge1     |↑  |0.3716|±  |   N/A|
|french_bench_reading_comp      |Yaml   |none  |     5|acc        |↑  |0.6620|±  |0.0565|
|french_bench_topic_based_nli   |Yaml   |none  |     5|acc        |↑  |0.6767|±  |0.0191|
|                               |       |none  |     5|acc_norm   |↑  |0.6767|±  |0.0191|
|french_bench_trivia            |Yaml   |none  |     5|exact      |↑  |0.5421|±  |0.0256|
|                               |       |none  |     5|f1         |↑  |0.6887|±  |0.0205|
|                               |       |none  |     5|is_included|↑  |0.5684|±  |0.0254|
|                               |       |none  |     5|rouge1     |↑  |0.6992|±  |   N/A|
|french_bench_vocab             |Yaml   |none  |     5|acc        |↑  |0.7731|±  |0.0386|
|french_bench_xnli              |Yaml   |none  |     5|acc        |↑  |0.4529|±  |0.0070|

# Model Card for Model ID

<!-- Provide a quick summary of what the model is/does. -->



## Model Details

### Model Description

<!-- Provide a longer summary of what this model is. -->

This is the model card of a 🤗 transformers model that has been pushed on the Hub. This model card has been automatically generated.

- **Developed by:** [More Information Needed]
- **Funded by [optional]:** [More Information Needed]
- **Shared by [optional]:** [More Information Needed]
- **Model type:** [More Information Needed]
- **Language(s) (NLP):** [More Information Needed]
- **License:** [More Information Needed]
- **Finetuned from model [optional]:** [More Information Needed]

### Model Sources [optional]

<!-- Provide the basic links for the model. -->

- **Repository:** [More Information Needed]
- **Paper [optional]:** [More Information Needed]
- **Demo [optional]:** [More Information Needed]

## Uses

<!-- Address questions around how the model is intended to be used, including the foreseeable users of the model and those affected by the model. -->

### Direct Use

<!-- This section is for the model use without fine-tuning or plugging into a larger ecosystem/app. -->

[More Information Needed]

### Downstream Use [optional]

<!-- This section is for the model use when fine-tuned for a task, or when plugged into a larger ecosystem/app -->

[More Information Needed]

### Out-of-Scope Use

<!-- This section addresses misuse, malicious use, and uses that the model will not work well for. -->

[More Information Needed]

## Bias, Risks, and Limitations

<!-- This section is meant to convey both technical and sociotechnical limitations. -->

[More Information Needed]

### Recommendations

<!-- This section is meant to convey recommendations with respect to the bias, risk, and technical limitations. -->

Users (both direct and downstream) should be made aware of the risks, biases and limitations of the model. More information needed for further recommendations.

## How to Get Started with the Model

Use the code below to get started with the model.

[More Information Needed]

## Training Details

### Training Data

<!-- This should link to a Dataset Card, perhaps with a short stub of information on what the training data is all about as well as documentation related to data pre-processing or additional filtering. -->

[More Information Needed]

### Training Procedure

<!-- This relates heavily to the Technical Specifications. Content here should link to that section when it is relevant to the training procedure. -->

#### Preprocessing [optional]

[More Information Needed]


#### Training Hyperparameters

- **Training regime:** [More Information Needed] <!--fp32, fp16 mixed precision, bf16 mixed precision, bf16 non-mixed precision, fp16 non-mixed precision, fp8 mixed precision -->

#### Speeds, Sizes, Times [optional]

<!-- This section provides information about throughput, start/end time, checkpoint size if relevant, etc. -->

[More Information Needed]

## Evaluation

<!-- This section describes the evaluation protocols and provides the results. -->

### Testing Data, Factors & Metrics

#### Testing Data

<!-- This should link to a Dataset Card if possible. -->

[More Information Needed]

#### Factors

<!-- These are the things the evaluation is disaggregating by, e.g., subpopulations or domains. -->

[More Information Needed]

#### Metrics

<!-- These are the evaluation metrics being used, ideally with a description of why. -->

[More Information Needed]

### Results

[More Information Needed]

#### Summary



## Model Examination [optional]

<!-- Relevant interpretability work for the model goes here -->

[More Information Needed]

## Environmental Impact

<!-- Total emissions (in grams of CO2eq) and additional considerations, such as electricity usage, go here. Edit the suggested text below accordingly -->

Carbon emissions can be estimated using the [Machine Learning Impact calculator](https://mlco2.github.io/impact#compute) presented in [Lacoste et al. (2019)](https://arxiv.org/abs/1910.09700).

- **Hardware Type:** [More Information Needed]
- **Hours used:** [More Information Needed]
- **Cloud Provider:** [More Information Needed]
- **Compute Region:** [More Information Needed]
- **Carbon Emitted:** [More Information Needed]

## Technical Specifications [optional]

### Model Architecture and Objective

[More Information Needed]

### Compute Infrastructure

[More Information Needed]

#### Hardware

[More Information Needed]

#### Software

[More Information Needed]

## Citation [optional]

<!-- If there is a paper or blog post introducing the model, the APA and Bibtex information for that should go in this section. -->

**BibTeX:**

[More Information Needed]

**APA:**

[More Information Needed]

## Glossary [optional]

<!-- If relevant, include terms and calculations in this section that can help readers understand the model or model card. -->

[More Information Needed]

## More Information [optional]

[More Information Needed]

## Model Card Authors [optional]

[More Information Needed]

## Model Card Contact

[More Information Needed]