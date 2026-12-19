"""A small tool-using agent for an OpenAI-compatible chat completions endpoint.

`compose.py --backend openai` uses this in place of Claude Code. Claude Code
brings its own tools for reading and writing files and running commands; a
chat completions endpoint brings none, so this module gives the model six
tools and runs the loop: send the conversation, carry out the tool calls the
model asks for, send the results back, until it answers without asking for
a tool.

It works with any server that speaks `/v1/chat/completions` with tool
calling: OpenAI, OpenRouter, vLLM, llama.cpp's `llama-server`, Ollama, LM
Studio. The model must support tool (function) calling.

What the model may do, enforced here rather than left to the prompt:

- read files anywhere in the repository;
- write and edit files only inside one folder (the composition's);
- run only `./compose.py`, `./digitone.py`, `python3` and `ls`, from the
  repository root, with no shell.

`python3` can do anything the user can, as it can under Claude Code: it is
there so the agent can run its own measurement scripts. Use a model and an
endpoint you trust.

Standard library only.
"""
import json
import os
import re
import shlex
import subprocess
import time
import urllib.error
import urllib.request

MAX_TURNS = 300             # requests to the model in one run
MAX_OUTPUT = 20000          # characters of one tool result kept
CONTEXT_CHARS = 400000      # when the conversation grows past this, old tool results are dropped
COMMAND_TIMEOUT = 1200      # seconds for one command (a preview takes as long as its music)
REQUEST_TIMEOUT = 900       # seconds for one reply from the model
COMMANDS = ("./compose.py", "./digitone.py", "python3", "ls")

SYSTEM = """You are a careful agent working inside a software repository through tools.

You are given one task. Work through it with the tools until it is done: read what you need, write the files the \
task asks for, run the commands it tells you to run, and check your work. Do not stop to ask questions: nobody is \
there to answer. When the task is complete, reply with a short summary and no tool call; that ends the session.

Paths are relative to the repository root. You can read any file in the repository. You can write only inside \
`{write_dir}/`. `run` takes one command with no shell features (no pipes, `&&`, `;`, redirection or `cd`); the \
commands available are: {commands}.

Read a file before you change it. Prefer `edit_file` for small changes to a long file. Tool results longer than \
{max_output} characters are cut; read long files in parts with `offset` and `limit`."""


def tool(name, description, properties, required):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": required}}}


TOOLS = [
    tool("read_file", "Read a text file. Lines are numbered. Use offset and limit for a long file.",
         {"path": {"type": "string"}, "offset": {"type": "integer", "description": "first line, from 1"},
          "limit": {"type": "integer", "description": "number of lines"}}, ["path"]),
    tool("write_file", "Create a file, or replace its whole contents.",
         {"path": {"type": "string"}, "content": {"type": "string"}}, ["path", "content"]),
    tool("edit_file", "Replace one exact piece of text in a file. `old` must occur exactly once.",
         {"path": {"type": "string"}, "old": {"type": "string"}, "new": {"type": "string"}}, ["path", "old", "new"]),
    tool("list_dir", "List a folder.", {"path": {"type": "string"}}, ["path"]),
    tool("search", "Find lines matching a regular expression in a file or in all text files under a folder.",
         {"pattern": {"type": "string"}, "path": {"type": "string"}}, ["pattern", "path"]),
    tool("run", "Run one command from the repository root and return its output.",
         {"command": {"type": "string"}}, ["command"]),
]


class AgentError(Exception):
    pass


class Refused(Exception):
    """A tool call that is not allowed. The message goes back to the model."""


class Tools:
    def __init__(self, root, write_dir):
        self.root = os.path.realpath(root)
        self.write_dir = os.path.realpath(os.path.join(root, write_dir))

    def _path(self, path, write=False):
        full = os.path.realpath(os.path.join(self.root, path))
        inside = lambda base: full == base or full.startswith(base + os.sep)
        if not inside(self.root):
            raise Refused(f"{path}: outside the repository")
        if write and not inside(self.write_dir):
            raise Refused(f"{path}: you can write only inside {os.path.relpath(self.write_dir, self.root)}/")
        return full

    def read_file(self, path, offset=1, limit=None):
        with open(self._path(path), errors="replace") as f:
            lines = f.read().split("\n")
        start = max(1, int(offset or 1))
        chunk = lines[start - 1:start - 1 + int(limit)] if limit else lines[start - 1:]
        out = "\n".join(f"{start + i}\t{line}" for i, line in enumerate(chunk))
        return out + (f"\n({len(lines)} lines in all)" if len(chunk) < len(lines) else "")

    def write_file(self, path, content):
        full = self._path(path, write=True)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as f:
            f.write(content)
        return f"wrote {path} ({len(content)} characters)"

    def edit_file(self, path, old, new):
        full = self._path(path, write=True)
        with open(full) as f:
            text = f.read()
        count = text.count(old)
        if count != 1:
            raise Refused(f"`old` occurs {count} times in {path}; it must occur exactly once. "
                          + ("Read the file again and copy the text exactly." if not count else "Include more of the surrounding text."))
        with open(full, "w") as f:
            f.write(text.replace(old, new))
        return f"edited {path}"

    def list_dir(self, path):
        full = self._path(path)
        return "\n".join(sorted(n + ("/" if os.path.isdir(os.path.join(full, n)) else "") for n in os.listdir(full))) or "(empty)"

    def search(self, pattern, path):
        try:
            rx = re.compile(pattern)
        except re.error as e:
            raise Refused(f"bad regular expression: {e}")
        full = self._path(path)
        files = [full] if os.path.isfile(full) else [
            os.path.join(d, f) for d, dirs, fs in os.walk(full) for f in fs
            if not any(p in d for p in ("/.git", "/__pycache__", "/logs", "/.claude"))
            and f.endswith((".py", ".md", ".toml", ".json", ".txt"))]
        out = []
        for f in sorted(files):
            try:
                with open(f, errors="replace") as fh:
                    for i, line in enumerate(fh, 1):
                        if rx.search(line):
                            out.append(f"{os.path.relpath(f, self.root)}:{i}: {line.rstrip()[:300]}")
                            if len(out) >= 200:
                                return "\n".join(out) + "\n(more matches not shown)"
            except OSError:
                pass
        return "\n".join(out) or "no matches"

    def run(self, command):
        try:
            argv = shlex.split(command)
        except ValueError as e:
            raise Refused(f"could not read the command: {e}")
        if not argv or argv[0] not in COMMANDS:
            raise Refused(f"only these commands are available: {', '.join(COMMANDS)}")
        if any(a in ("|", "&&", "||", ";", ">", ">>", "<", "&") for a in argv):
            raise Refused("no shell features: run one command at a time, without pipes or redirection")
        try:
            r = subprocess.run(argv, capture_output=True, text=True, cwd=self.root, timeout=COMMAND_TIMEOUT)
        except subprocess.TimeoutExpired:
            return f"the command did not finish in {COMMAND_TIMEOUT} seconds and was stopped"
        except OSError as e:
            return f"could not run it: {e}"
        out = (r.stdout + ("\n" + r.stderr if r.stderr.strip() else "")).strip()
        return (out or "(no output)") + (f"\n(exit code {r.returncode})" if r.returncode else "")

    def call(self, name, arguments):
        """Carry out one tool call and return the text to give back to the model."""
        try:
            args = json.loads(arguments) if isinstance(arguments, str) else (arguments or {})
            if not isinstance(args, dict):
                raise ValueError("arguments must be a JSON object")
        except ValueError as e:
            return f"error: the arguments were not valid JSON ({e})"
        fn = getattr(self, name, None) if name in {t["function"]["name"] for t in TOOLS} else None
        if fn is None:
            return f"error: there is no tool called {name!r}"
        try:
            out = fn(**args)
        except Refused as e:
            return f"refused: {e}"
        except TypeError as e:
            return f"error: wrong arguments for {name}: {e}"
        except (OSError, UnicodeError) as e:
            return f"error: {e}"
        if len(out) > MAX_OUTPUT:
            out = out[:MAX_OUTPUT] + f"\n... (cut: {len(out)} characters in all)"
        return out


def post(base_url, key, body, sleep=time.sleep):
    """One chat completions request, retried when the server is busy."""
    url = base_url.rstrip("/") + "/chat/completions"
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(body).encode()
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=REQUEST_TIMEOUT) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code in (408, 409, 429, 500, 502, 503, 504, 529) and attempt < 4:
                sleep(min(60, 5 * 2 ** attempt))
                continue
            raise AgentError(f"{url} answered {e.code}: {detail}")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < 4:
                sleep(min(60, 5 * 2 ** attempt))
                continue
            raise AgentError(f"could not reach {url}: {e}")
        except ValueError as e:
            raise AgentError(f"{url} did not answer with JSON: {e}")


def trim(messages):
    """Keep the conversation within CONTEXT_CHARS by emptying the oldest tool results."""
    size = lambda: sum(len(m.get("content") or "") for m in messages)
    for m in messages:
        if size() <= CONTEXT_CHARS:
            break
        if m["role"] == "tool" and len(m["content"]) > 200:
            m["content"] = "(an earlier result, dropped to save space; run the tool again if you need it)"


def run(prompt, base_url, model, root, write_dir, key=None, log=None, on_step=None, seconds=None):
    """Run the agent on one task. Returns (final message, usage dict).

    seconds: give up (AgentError) when the run has taken this long."""
    started = time.time()
    tools = Tools(root, write_dir)
    messages = [
        {"role": "system", "content": SYSTEM.format(write_dir=write_dir, commands=", ".join(COMMANDS), max_output=MAX_OUTPUT)},
        {"role": "user", "content": prompt},
    ]
    usage = {"requests": 0, "prompt_tokens": 0, "completion_tokens": 0, "tool_calls": 0}

    def save():
        if log:
            with open(log, "w") as f:
                json.dump({"model": model, "base_url": base_url, "usage": usage, "messages": messages}, f, indent=1)

    nudged = False
    for _ in range(MAX_TURNS):
        if seconds and time.time() - started > seconds:
            save()
            raise AgentError(f"the model was still working after {seconds // 60} minutes")
        trim(messages)
        reply = post(base_url, key, {"model": model, "messages": messages, "tools": TOOLS, "tool_choice": "auto"})
        usage["requests"] += 1
        for k in ("prompt_tokens", "completion_tokens"):
            usage[k] += (reply.get("usage") or {}).get(k) or 0
        try:
            msg = reply["choices"][0]["message"]
        except (KeyError, IndexError, TypeError):
            raise AgentError(f"unexpected answer from the endpoint: {json.dumps(reply)[:400]}")
        calls = msg.get("tool_calls") or []
        keep = {"role": "assistant", "content": msg.get("content") or ""}
        if calls:
            keep["tool_calls"] = calls
        messages.append(keep)
        if not calls:
            # A model that stops before using any tool has usually not understood that it must act.
            if usage["tool_calls"] == 0 and not nudged:
                nudged = True
                messages.append({"role": "user", "content": "You have not used any tool yet. Do the task now with "
                                 "the tools; reply without a tool call only when the work is finished."})
                continue
            save()
            return keep["content"], usage
        for c in calls:
            fn = c.get("function") or {}
            if on_step:
                on_step(fn.get("name"), fn.get("arguments"))
            messages.append({"role": "tool", "tool_call_id": c.get("id"), "content": tools.call(fn.get("name"), fn.get("arguments"))})
            usage["tool_calls"] += 1
        save()
    save()
    raise AgentError(f"the model was still working after {MAX_TURNS} requests")
