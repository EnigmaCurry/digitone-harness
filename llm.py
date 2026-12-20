"""One answer from an LLM, for barseq.py and kit.py.

Backends: `claude` (Claude Code with no tools), `opencode` (its configured
model, as the tool-less `answer` agent), or `http` (an OpenAI-compatible
/v1/chat/completions server such as llama.cpp: a URL, or $BARSEQ_URL;
$OPENAI_API_KEY is sent if set).
"""
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
TIMEOUT = 10 * 60       # seconds for one answer
BACKENDS = ("claude", "opencode", "http")


class LLMError(Exception):
    pass


def ask(cfg, text, logdir, label, title=""):
    """Ask once and return the answer as text. cfg: backend, model, url.
    The prompt and the answer are written to `logdir`."""
    os.makedirs(logdir, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(logdir, f"{stamp}-{label}.prompt.md"), "w") as f:
        f.write(text)
    backend, model = cfg.get("backend") or "claude", cfg.get("model")
    if backend == "http":
        answer = ask_http(cfg.get("url"), text, model)
    elif backend == "opencode":
        import compose
        try:
            answer = compose.opencode(title or label, label, text, model, logdir, stamp, agent="answer")
        except compose.Failed as e:
            raise LLMError(str(e))
    else:
        answer = ask_claude(text, model)
    with open(os.path.join(logdir, f"{stamp}-{label}.answer.txt"), "w") as f:
        f.write(answer)
    return answer


def ask_claude(text, model):
    cmd = ["claude", "-p", "--tools", "", "--output-format", "json"]
    if model:
        cmd += ["--model", model]
    try:
        r = subprocess.run(cmd, input=text, capture_output=True, text=True, cwd=ROOT, timeout=TIMEOUT)
    except FileNotFoundError:
        raise LLMError("claude is not installed (or not on PATH)")
    except subprocess.TimeoutExpired:
        raise LLMError(f"Claude Code did not answer in {TIMEOUT // 60} minutes")
    try:
        out = json.loads(r.stdout)
    except ValueError:
        raise LLMError(f"Claude Code failed: {(r.stderr or r.stdout).strip()[-400:]}")
    if out.get("is_error"):
        raise LLMError(f"Claude Code reported an error: {str(out.get('result'))[-400:]}")
    return out.get("result", "")


def ask_http(url, text, model):
    url = (url or os.environ.get("BARSEQ_URL") or "").rstrip("/")
    if not url:
        raise LLMError("the http backend needs --url http://HOST:PORT/v1 (or $BARSEQ_URL)")
    body = {"messages": [{"role": "user", "content": text}], "temperature": 0.9}
    if model:
        body["model"] = model
    headers = {"Content-Type": "application/json"}
    if os.environ.get("OPENAI_API_KEY"):
        headers["Authorization"] = f"Bearer {os.environ['OPENAI_API_KEY']}"
    req = urllib.request.Request(url + "/chat/completions", data=json.dumps(body).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            out = json.load(r)
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise LLMError(f"{url}: {e}")
    try:
        return out["choices"][0]["message"]["content"] or ""
    except (KeyError, IndexError, TypeError):
        raise LLMError(f"{url}: unexpected answer {json.dumps(out)[:300]}")


def parse_answer(text):
    """The JSON object in an answer, which may come with a code fence, a
    thinking block or words around it."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise LLMError("the answer has no JSON object in it")
    try:
        return json.loads(text[start:end + 1])
    except ValueError as e:
        raise LLMError(f"the answer is not valid JSON: {e}")
