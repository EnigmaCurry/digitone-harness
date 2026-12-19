import http.server
import json
import os
import tempfile
import threading
import unittest

import agent


def call(name, **args):
    return {"id": f"c{name}", "type": "function", "function": {"name": name, "arguments": json.dumps(args)}}


class FakeEndpoint:
    """A local server that answers /chat/completions with a scripted list of messages."""

    def __init__(self, replies):
        self.replies, self.requests = list(replies), []
        outer = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                outer.requests.append({"path": self.path, "auth": self.headers.get("Authorization"), "body": body})
                reply = outer.replies.pop(0)
                if isinstance(reply, int):
                    self.send_response(reply)
                    self.end_headers()
                    self.wfile.write(b"busy")
                    return
                data = json.dumps({"choices": [{"message": reply}],
                                   "usage": {"prompt_tokens": 10, "completion_tokens": 5}}).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *a):
                pass

        self.server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}/v1"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()


class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, "work", "sub"))
        with open(os.path.join(self.root, "notes.md"), "w") as f:
            f.write("one\ntwo\nthree\n")
        self.t = agent.Tools(self.root, "work")

    def tearDown(self):
        self.tmp.cleanup()

    def test_read_anywhere_in_the_repository(self):
        self.assertIn("2\ttwo", self.t.call("read_file", {"path": "notes.md"}))
        self.assertEqual(self.t.call("read_file", {"path": "notes.md", "offset": 2, "limit": 1}), "2\ttwo\n(4 lines in all)")
        self.assertIn("refused", self.t.call("read_file", {"path": "../outside"}))
        self.assertIn("refused", self.t.call("read_file", {"path": "/etc/passwd"}))

    def test_write_only_inside_the_folder(self):
        self.assertIn("wrote", self.t.call("write_file", {"path": "work/new/a.py", "content": "x = 1\n"}))
        self.assertIn("refused", self.t.call("write_file", {"path": "notes.md", "content": "x"}))
        self.assertIn("refused", self.t.call("write_file", {"path": "work/../notes.md", "content": "x"}))
        self.assertIn("refused", self.t.call("write_file", {"path": "workshop/a", "content": "x"}))
        self.assertIn("refused", self.t.call("edit_file", {"path": "notes.md", "old": "one", "new": "1"}))
        with open(os.path.join(self.root, "notes.md")) as f:
            self.assertEqual(f.read(), "one\ntwo\nthree\n")

    def test_a_link_out_of_the_folder_is_not_a_way_round(self):
        os.symlink(self.root, os.path.join(self.root, "work", "up"))
        self.assertIn("refused", self.t.call("write_file", {"path": "work/up/notes.md", "content": "x"}))

    def test_edit_needs_exactly_one_match(self):
        self.t.call("write_file", {"path": "work/a.py", "content": "a = 1\nb = 1\n"})
        self.assertIn("occurs 2 times", self.t.call("edit_file", {"path": "work/a.py", "old": "= 1", "new": "= 2"}))
        self.assertIn("occurs 0 times", self.t.call("edit_file", {"path": "work/a.py", "old": "zzz", "new": "y"}))
        self.assertEqual(self.t.call("edit_file", {"path": "work/a.py", "old": "a = 1", "new": "a = 5"}), "edited work/a.py")

    def test_list_and_search(self):
        self.assertEqual(self.t.call("list_dir", {"path": "."}), "notes.md\nwork/")
        self.assertEqual(self.t.call("search", {"pattern": "t(wo|hree)", "path": "."}), "notes.md:2: two\nnotes.md:3: three")
        self.assertIn("refused", self.t.call("search", {"pattern": "(", "path": "."}))

    def test_run_only_the_allowed_commands(self):
        self.assertIn("notes.md", self.t.call("run", {"command": "ls"}))
        self.assertIn("7", self.t.call("run", {"command": "python3 -c 'print(3 + 4)'"}))
        self.assertIn("exit code 3", self.t.call("run", {"command": "python3 -c 'import sys; sys.exit(3)'"}))
        for bad in ("rm -rf work", "git push", "ls | cat", "ls && ls", "ls > out.txt", "bash -c ls", ""):
            self.assertIn("refused", self.t.call("run", {"command": bad}), bad)

    def test_bad_calls_come_back_as_text(self):
        self.assertIn("no tool called", self.t.call("delete_everything", {}))
        self.assertIn("not valid JSON", self.t.call("read_file", "{nope"))
        self.assertIn("wrong arguments", self.t.call("read_file", {"file": "notes.md"}))
        self.assertIn("error:", self.t.call("read_file", {"path": "missing.md"}))
        self.assertIn("no tool called", self.t.call("call", {"name": "run", "arguments": {}}))

    def test_long_output_is_cut(self):
        with open(os.path.join(self.root, "big.txt"), "w") as f:
            f.write("x" * (agent.MAX_OUTPUT * 2))
        out = self.t.call("read_file", {"path": "big.txt"})
        self.assertLess(len(out), agent.MAX_OUTPUT + 100)
        self.assertIn("(cut:", out)


class RunTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(self.tmp.name, "work"))
        self.endpoint = None

    def tearDown(self):
        if self.endpoint:
            self.endpoint.close()
        self.tmp.cleanup()

    def run_agent(self, replies, **kw):
        self.endpoint = FakeEndpoint(replies)
        return agent.run("write the plan", self.endpoint.url, "some-model", self.tmp.name, "work", **kw)

    def test_the_loop_carries_out_tool_calls_until_the_model_stops(self):
        log = os.path.join(self.tmp.name, "log.json")
        result, usage = self.run_agent([
            {"role": "assistant", "content": None, "tool_calls": [call("write_file", path="work/plan.md", content="the plan")]},
            {"role": "assistant", "content": "", "tool_calls": [call("read_file", path="work/plan.md"),
                                                                call("write_file", path="elsewhere.md", content="x")]},
            {"role": "assistant", "content": "Done: wrote the plan."},
        ], key="sk-test", log=log)
        self.assertEqual(result, "Done: wrote the plan.")
        self.assertEqual(usage, {"requests": 3, "prompt_tokens": 30, "completion_tokens": 15, "tool_calls": 3})
        with open(os.path.join(self.tmp.name, "work", "plan.md")) as f:
            self.assertEqual(f.read(), "the plan")
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, "elsewhere.md")))
        first, last = self.endpoint.requests[0], self.endpoint.requests[-1]
        self.assertEqual(first["path"], "/v1/chat/completions")
        self.assertEqual(first["auth"], "Bearer sk-test")
        self.assertEqual(first["body"]["model"], "some-model")
        self.assertEqual([t["function"]["name"] for t in first["body"]["tools"]],
                         ["read_file", "write_file", "edit_file", "list_dir", "search", "run"])
        self.assertEqual(first["body"]["messages"][1], {"role": "user", "content": "write the plan"})
        # each tool result went back under the id of its call, and the refusal was reported to the model
        results = [m for m in last["body"]["messages"] if m["role"] == "tool"]
        self.assertEqual([m["tool_call_id"] for m in results], ["cwrite_file", "cread_file", "cwrite_file"])
        self.assertIn("the plan", results[1]["content"])
        self.assertIn("refused", results[2]["content"])
        # the key is not in the log
        with open(log) as f:
            self.assertNotIn("sk-test", f.read())

    def test_no_key_means_no_authorization_header(self):
        self.run_agent([{"role": "assistant", "content": "", "tool_calls": [call("list_dir", path=".")]},
                        {"role": "assistant", "content": "ok"}])
        self.assertIsNone(self.endpoint.requests[0]["auth"])

    def test_a_model_that_answers_without_acting_is_told_to_act_once(self):
        result, usage = self.run_agent([{"role": "assistant", "content": "I would write a plan."},
                                        {"role": "assistant", "content": "Still just talking."}])
        self.assertEqual(result, "Still just talking.")
        self.assertEqual(usage["requests"], 2)
        self.assertIn("not used any tool", self.endpoint.requests[1]["body"]["messages"][-1]["content"])

    def test_a_busy_server_is_tried_again(self):
        self.endpoint = FakeEndpoint([429, 503, {"role": "assistant", "content": "ok"}])
        waits = []
        reply = agent.post(self.endpoint.url, None, {"model": "m", "messages": []}, sleep=waits.append)
        self.assertEqual(reply["choices"][0]["message"]["content"], "ok")
        self.assertEqual(waits, [5, 10])

    def test_errors_are_reported(self):
        self.endpoint = FakeEndpoint([401])
        with self.assertRaises(agent.AgentError) as e:
            agent.post(self.endpoint.url, None, {}, sleep=lambda s: None)
        self.assertIn("401", str(e.exception))
        with self.assertRaises(agent.AgentError):
            agent.post("http://127.0.0.1:9/v1", None, {}, sleep=lambda s: None)

    def test_old_tool_results_are_dropped_when_the_conversation_is_long(self):
        big = "x" * (agent.CONTEXT_CHARS // 2)
        messages = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"},
                    {"role": "tool", "content": big}, {"role": "tool", "content": big}, {"role": "tool", "content": big}]
        agent.trim(messages)
        self.assertIn("dropped", messages[2]["content"])
        self.assertEqual(messages[4]["content"], big)
        self.assertEqual(messages[1]["content"], "u")


if __name__ == "__main__":
    unittest.main()
