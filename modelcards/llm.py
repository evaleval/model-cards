"""One function that calls the reading model through OpenRouter and stores the call whole.

Every request body and every raw response is written to disk before anything is parsed, so a card
can be audited against the exact bytes the model saw and returned. The provider is pinned: with
free routing the same model name is served by dozens of providers at different quantizations.
"""
import json
import os
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = os.environ.get("MODELCARDS_MODEL", "deepseek/deepseek-v4.1-flash-1017")
# DeepSeek's own endpoint is excluded by the account's setting against providers that train on
# paid traffic. DeepInfra serves the same snapshot at fp8 and accepts a temperature and a seed.
PROVIDER = os.environ.get("MODELCARDS_PROVIDER", "deepinfra/fp8")
REASONING = os.environ.get("MODELCARDS_REASONING", "low")
MAX_USD = float(os.environ.get("MODELCARDS_MAX_USD", "5"))      # for one run of the program
LEDGER = os.path.join(ROOT, "cache", "spend.jsonl")             # every call ever made, for the record
spent_this_run = 0.0


class LLMError(RuntimeError):
    pass


class SpendingLimit(LLMError):
    pass


def _key():
    key = os.environ.get("OPENROUTER_API_KEY")
    env = os.path.join(ROOT, ".env")
    if not key and os.path.exists(env):
        for line in open(env):
            if line.startswith("OPENROUTER_API_KEY="):
                key = line.split("=", 1)[1].strip()
    if not key:
        raise LLMError("no OPENROUTER_API_KEY in the environment or in .env")
    return key


def call(system, user, log_dir, max_tokens=20000):
    """Returns {'text', 'finish', 'usage'}. Raises LLMError when no reply could be obtained."""
    global spent_this_run
    if spent_this_run >= MAX_USD:
        raise SpendingLimit("spending limit of %.2f USD for one run reached (MODELCARDS_MAX_USD)" % MAX_USD)
    body = {
        "model": MODEL,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "temperature": 0,
        "seed": 7,
        "max_tokens": max_tokens,
        "provider": {"order": [PROVIDER], "allow_fallbacks": False},
        "reasoning": {"effort": REASONING} if REASONING != "none" else {"enabled": False},
        "usage": {"include": True},
    }
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "request.json"), "w") as f:
        json.dump(body, f, indent=1, ensure_ascii=False)
    request = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST", headers={
        "Authorization": "Bearer " + _key(), "Content-Type": "application/json"})
    raw, error = None, None
    for wait in (0, 5, 30, 90):                       # the provider is asked again only when it could not answer
        time.sleep(wait)
        try:
            with urllib.request.urlopen(request, timeout=900) as response:
                raw = response.read().decode("utf-8", "replace")
            data = json.loads(raw)
            if data.get("choices") and (data["choices"][0].get("message") or {}).get("content"):
                break
            error = "empty reply: " + raw[:300]
        except urllib.error.HTTPError as e:
            error = "HTTP %s: %s" % (e.code, e.read().decode("utf-8", "replace")[:300])
            if e.code not in (408, 429, 500, 502, 503, 504, 524, 529):
                break
        except (urllib.error.URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as e:
            error = "%s: %s" % (type(e).__name__, e)
        raw = None
    if raw is None:
        with open(os.path.join(log_dir, "error.txt"), "w") as f:
            f.write(error or "unknown error")
        raise LLMError(error or "unknown error")
    with open(os.path.join(log_dir, "response.json"), "w") as f:
        f.write(raw)
    choice, usage = data["choices"][0], data.get("usage") or {}
    spent_this_run += usage.get("cost") or 0
    with open(LEDGER, "a") as f:
        f.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "log": os.path.relpath(log_dir, ROOT),
                            "model": data.get("model"), "provider": data.get("provider"),
                            "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": usage.get("completion_tokens"),
                            "cost": usage.get("cost")}) + "\n")
    return {"text": choice["message"]["content"], "finish": choice.get("finish_reason"), "usage": usage}


def spent_ever():
    if not os.path.exists(LEDGER):
        return 0.0
    return sum(json.loads(line).get("cost") or 0 for line in open(LEDGER) if line.strip())
