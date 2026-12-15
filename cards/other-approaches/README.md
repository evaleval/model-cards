# Other approaches

This folder holds cards that other approaches produced, so that they can be compared with the cards of the pipeline under [`cards/main/`](../main/).

## Comparison runs

Six sets come from our own comparison runs of 15 December 2026. They cover 442 of the models that [`cards/main/index.csv`](../main/index.csv) marks as `unseen`, which are the models whose README was not seen while the pipeline was developed. These 442 are the unseen models that had a card when the runs were made. Every set was built from the same README, Hub record and `config.json` as the card of the model under `cards/main/`.

| Folder | How the cards were produced |
|---|---|
| `pipeline-second-run/` | The pipeline ran a second time with the same reading model. |
| `pipeline-gpt-6-luna/` | The pipeline ran with `openai/gpt-6-luna` as the reading model. |
| `single-request/readme-descriptions/` | One request gives a language model the README and every field of the schema with its one-line description, and the model returns the whole card. |
| `single-request/readme-definitions/` | The same request, in which the five fields that the pipeline reads carry a full definition. |
| `single-request/documents-descriptions/` | One request with the README, the Hub record and `config.json`, and with the one-line descriptions only. |
| `single-request/documents-rules/` | One request with the same three documents, the definitions, and the filling rule of every field that the pipeline copies by code. |

The single requests went to `deepseek/deepseek-v4.1-flash-1017`, which is also the reading model of the pipeline, and no code checked or corrected a reply.

A model folder of the two pipeline runs is built like a folder under `cards/main/`. A model folder of a single request holds `result.json`, which gives the reply of the model under `reply` and what the schema says about it, and `call/` with the request and the reply as they were sent and received. Each of the four single-request sets also has a file `summary.json`, which gives the counts of its run, such as how many replies are valid cards. A secret scanner flags a string in two replies, so the reply for LiquidAI/LFM2.5-1.2B-Instruct in `pipeline-gpt-6-luna/` and the reply for stabilityai/stablelm-3b-4e1t in `single-request/readme-definitions/` are left out.

Few replies of a single request are valid cards as they stand. From the README alone a model cannot know the revision of the repository, which the schema requires, so only 2 of the 442 replies are valid in each of these two sets. With the three documents, 307 and 52 replies are valid, and nearly all of the others fail only because they give an empty list where the schema wants `null`.

No person has reviewed the cards in this folder, and none of them is official documentation from the model developers.
