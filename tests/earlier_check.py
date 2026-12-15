"""The check of the first words as the earlier version of the pipeline made it. Tests compare the check of
today (modelcards.read.locate) with it."""
import re


def letters(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def locate(vis, n, starts):
    """The passage an answer points to: passage n if it begins with the words the model copied, else the
    one passage that does. Before the copied words there may stand what models leave out: a label that
    ends in a colon, the line of a code fence, the mark of a table header."""
    want = letters(starts)[:40]

    def begins(s):
        if not want:                                   # only symbols were copied, for example a code fence
            return len(starts.strip()) >= 3 and s.shown.lstrip().startswith(starts.strip())
        heads = (s.shown, s.shown.split(":", 1)[-1], s.shown.split("\n", 1)[-1], s.shown.replace("(table header)", "", 1))
        return any(letters(h).startswith(want) for h in heads)

    if n in vis and begins(vis[n]):
        return n
    hits = [k for k, s in vis.items() if begins(s)] if len(want) >= 8 else []
    return hits[0] if len(hits) == 1 else None
