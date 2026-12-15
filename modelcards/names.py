"""When does a text name a model. Two rules, both built on the repo name and on nothing else.

names_model   used for papers: does a text mention the model's name
model_label   used for tables: is this row or column label the model's own, among all labels of the table
"""
import re

MIN_LETTERS = 5      # a shorter name ("phi-2", "gpt2") matches too much text to be searched for


def parts(name):
    return [p for p in re.split(r"[\s\-_/]+", name.lower()) if p]


def searchable(repo_id):
    return len(re.sub(r"[^A-Za-z0-9]", "", repo_id.split("/")[-1])) >= MIN_LETTERS


def names_model(text, repo_id):
    """Where a text names the model: the repo name, with any of space, hyphen or underscore between its
    parts, and not as the first part of a longer hyphenated name. Returns (start, end) or None.

    'Qwen2-72B' is found in 'Qwen2-72B achieves' and in 'Qwen272B', not in 'Qwen2-72B-Instruct'."""
    if not searchable(repo_id):
        return None
    pattern = r"(?<![A-Za-z0-9])" + r"[\s\-_]*".join(re.escape(p) for p in re.split(r"[-_\s]+", repo_id.split("/")[-1]) if p) \
              + r"(?![-_.]?[A-Za-z0-9])"
    m = re.search(pattern, text, re.I)
    return (m.start(), m.end()) if m else None


def model_label(labels, index, repo_id):
    """Is labels[index] this model's label in a table that holds several models?

    Yes if it carries every part of the model's name, and no different label that also does has fewer
    parts of its own left over. Parts of the repo name that only repeat the organisation do not have to
    appear ('Llama 3.1 8B' is the label of meta-llama/Meta-Llama-3.1-8B).

    'Tiny-7B' is the label of Tiny-7B, 'Tiny-7B-SFT' is not. 'Qwen3-8B' is not the label of
    Qwen3-8B-Base: a table that does not hold the model has no label for it."""
    org, _, name = repo_id.rpartition("/")
    name_parts = set(parts(name))
    required = name_parts - set(parts(org))
    if not required:
        return False

    def read(label):
        mine = parts(re.sub(r"[*`()\[\]:,]", " ", label))
        return required <= set(mine), sum(1 for p in mine if p not in name_parts), " ".join(mine)

    carries, left_over, text = read(labels[index])
    if not carries:
        return False
    for k, other in enumerate(labels):
        other_carries, other_left, other_text = read(other)
        if k != index and other_carries and other_text != text and other_left <= left_over:
            return False
    return True
