"""Offline tests for the parts that decide pass/fail, safety and scores.

Run from the project folder:  python -m unittest discover tests -v
No internet and no API keys needed.
"""

import asyncio
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))  # find the app code

from mcp import Client  # noqa: E402

from engine.connect import list_target_tools, safe_url  # noqa: E402
from engine.fixer import propose_fixes  # noqa: E402
from engine.instant_check import instant_check  # noqa: E402
from engine.judge import judge, value_matches  # noqa: E402
from engine.llm import LLM  # noqa: E402
from engine.pipeline import build_graph  # noqa: E402
from engine.task_check import problem_with, renumber  # noqa: E402
from engine.task_builder import parse_json  # noqa: E402
from engine.metrics import compare, pass_hat_k, summarize, wilson  # noqa: E402
from engine.runner import run_task, to_model_tools  # noqa: E402
from engine.safety import allowed_tools, classify_tool  # noqa: E402

SCHEMAS = {
    "get_invoice": {"properties": {"id": {"type": "string"}}, "required": ["id"]},
    "list_invoices": {"properties": {"customer_id": {}, "status": {}}, "required": ["customer_id"]},
    "search_invoices": {"properties": {"query": {}}, "required": ["query"]},
    "find_customer": {"properties": {"name": {}}, "required": ["name"]},
    "list_customers": {"properties": {"q": {}}},
}


def run_with(calls, **extra):
    run = {"calls": [{"is_error": False, **c} for c in calls], "hit_step_cap": False, "env_error": None}
    run.update(extra)
    return run


class SafetyTests(unittest.TestCase):
    def test_write_tools_are_excluded_by_default(self):
        tools = [
            {"name": "get_invoice", "description": "Gets an invoice.", "annotations": {"read_only_hint": True}},
            {"name": "refund_invoice", "description": "Refund.", "annotations": {"read_only_hint": False}},
            {"name": "list_things", "description": "Lists things."},  # no hint, read verb
            {"name": "sync", "description": "Sends data out.", "annotations": {"read_only_hint": True}},  # hint lies
            {"name": "frobnicate", "description": "Does a thing."},  # no idea
        ]
        self.assertEqual([classify_tool(t) for t in tools],
                         ["read-only", "write", "likely-read-only", "write", "unsure"])
        self.assertEqual([t["name"] for t in allowed_tools(tools)], ["get_invoice"])

    def test_user_can_confirm_unsure_tools_but_never_write_tools(self):
        tools = [{"name": "list_things", "description": "Lists things."},
                 {"name": "frobnicate", "description": "Does a thing."},
                 {"name": "delete_thing", "description": "Deletes a thing."}]
        names = [t["name"] for t in allowed_tools(tools, confirmed=["list_things", "frobnicate", "delete_thing"])]
        self.assertEqual(names, ["list_things", "frobnicate"])

    def test_real_server_names(self):
        """Cases from real public servers that the old filter got wrong."""
        def label(name, description="", read_only=None):
            hints = {} if read_only is None else {"read_only_hint": read_only}
            return classify_tool({"name": name, "description": description, "annotations": hints})
        long_doc = "Fetch full AWS doc pages as markdown. Then the content is updated, posted and redirected."
        self.assertEqual(label("aws___read_documentation", long_doc, True), "read-only")
        self.assertEqual(label("query-docs", "Query docs. Set the topic to narrow results.", True), "read-only")
        self.assertEqual(label("ask_wiki_question", "Ask any question about a GitHub repository."), "likely-read-only")
        self.assertEqual(label("list_orders", "Lists orders."), "likely-read-only")  # noun 'orders' is not a verb
        self.assertEqual(label("getUserSettings", "Returns settings."), "likely-read-only")
        self.assertEqual(label("get_and_delete_user", "Gets a user.", True), "write")  # danger word anywhere
        self.assertEqual(label("create_issue", "Creates an issue.", True), "write")  # name beats the hint


class ConnectTests(unittest.TestCase):
    def test_safe_url_hides_secrets(self):
        self.assertEqual(safe_url("https://user:pw@api.x.com/mcp?api_key=abc&v=2"), "https://api.x.com/mcp?api_key=***&v=***")
        self.assertEqual(safe_url("python src/practice_server.py"), "python src/practice_server.py")


class JudgeTests(unittest.TestCase):
    single = {"expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}}]}
    two_step = {"expected_calls": [[{"tool": "find_customer", "args": {"name": ["Globex"]}},
                                    {"tool": "list_customers", "args": {"q": ["Globex"]}}],
                                   {"tool": "list_invoices", "args": {"customer_id": ["cus_2"]}}]}

    def check(self, task, run, expected):
        self.assertEqual(judge(task, run, SCHEMAS), expected)

    def test_pass_with_loose_string_match(self):
        self.check(self.single, run_with([{"tool": "get_invoice", "args": {"id": " INV_3 "}}]), (True, None))

    def test_wrong_tool(self):
        self.check(self.single, run_with([{"tool": "search_invoices", "args": {"query": "inv_3"}}]), (False, "WRONG_TOOL"))

    def test_bad_value(self):
        self.check(self.single, run_with([{"tool": "get_invoice", "args": {"id": "inv_4"}}]), (False, "BAD_ARGS"))

    def test_made_up_argument_fails(self):
        call = {"tool": "get_invoice", "args": {"id": "inv_3", "include_lines": True}}
        self.check(self.single, run_with([call]), (False, "BAD_ARGS"))

    def test_error_without_recovery(self):
        call = {"tool": "get_invoice", "args": {"id": "3"}, "is_error": True}
        self.check(self.single, run_with([]) | {"calls": [call]}, (False, "UNCLEAR_ERROR"))

    def test_no_tool_used(self):
        self.check(self.single, run_with([]), (False, "NO_TOOL_USED"))

    def test_no_tool_task(self):
        task = {"expected_calls": []}
        self.check(task, run_with([]), (True, None))
        self.check(task, run_with([{"tool": "get_invoice", "args": {"id": "x"}}]), (False, "WRONG_TOOL"))

    def test_env_error_and_step_cap(self):
        self.check(self.single, run_with([], env_error="429"), (False, "ENV_ERROR"))
        run = run_with([{"tool": "list_customers", "args": {}}], hit_step_cap=True)
        self.check(self.single, run, (False, "TOO_MANY_STEPS"))

    def test_two_steps_in_order_with_alternatives(self):
        good = [{"tool": "list_customers", "args": {"q": "globex"}},
                {"tool": "list_invoices", "args": {"customer_id": "cus_2"}}]
        self.check(self.two_step, run_with(good), (True, None))
        self.check(self.two_step, run_with(good[::-1]), (False, "WRONG_TOOL"))  # wrong order

    def test_numbers_and_booleans(self):
        self.assertTrue(value_matches(5, [5.0]))
        self.assertFalse(value_matches(True, [1]))
        self.assertTrue(value_matches("2026-11", ["2026 11"]))


class MetricTests(unittest.TestCase):
    def test_wilson_range(self):
        low, high = wilson(27, 30)
        self.assertEqual((round(low * 100), round(high * 100)), (74, 97))
        self.assertEqual(wilson(0, 0), (0.0, 0.0))

    def test_pass_all_trials(self):
        results = [{"task_id": "a", "model": "m", "passed": p} for p in (True, True, True)]
        results += [{"task_id": "b", "model": "m", "passed": p} for p in (True, False, True)]
        self.assertEqual(pass_hat_k(results, 3), 0.5)

    def test_precision_recall_github_example(self):
        """GitHub's example: list_issues also called in 3 of 10 search_issues tasks."""
        tasks = [{"id": f"l{i}", "expected_calls": [{"tool": "list_issues", "args": {}}]} for i in range(10)]
        tasks += [{"id": f"s{i}", "expected_calls": [{"tool": "search_issues", "args": {}}]} for i in range(10)]
        results = []
        for t in tasks:
            called = "list_issues" if t["id"].startswith("l") or t["id"] in ("s0", "s1", "s2") else "search_issues"
            results.append({"task_id": t["id"], "model": "m", "trial": 0, "steps": 1, "tokens_in": 0,
                            "tokens_out": 0, "passed": True, "label": None,
                            "calls": [{"tool": called, "args": {}, "is_error": False}]})
        s = summarize(results, tasks, {"list_issues": {}, "search_issues": {}})
        self.assertAlmostEqual(s["per_tool"]["list_issues"]["precision"], 10 / 13)
        self.assertAlmostEqual(s["per_tool"]["search_issues"]["recall"], 0.7)
        self.assertEqual(s["confusion"]["search_issues"]["list_issues"], 3)

    def test_paired_compare(self):
        before = [{"task_id": "a", "model": "m", "trial": 0, "passed": False, "label": "WRONG_TOOL"},
                  {"task_id": "b", "model": "m", "trial": 0, "passed": True, "label": None}]
        after = [{"task_id": "a", "model": "m", "trial": 0, "passed": True, "label": None},
                 {"task_id": "b", "model": "m", "trial": 0, "passed": False, "label": "BAD_ARGS"}]
        self.assertEqual(compare(before, after),
                         {"fixed": 1, "broken": 1, "before": 1, "after": 1, "pairs": 2})


class FixerTests(unittest.TestCase):
    def test_fixer_never_sees_task_text_and_ignores_unknown_tools(self):
        seen = {}

        class FakeLLM:
            def chat(self, model, messages, tools, salt="", max_tokens=None):
                seen["prompt"] = messages[0]["content"]
                return {"content": '{"get_invoice": {"description": "Returns one invoice.", "why": "vague"},'
                                   ' "made_up_tool": {"description": "x"}}', "tool_calls": [], "usage": {}}

        tools = [{"name": "get_invoice", "description": "Gets an invoice.", "input_schema": {}}]
        tasks = [{"id": "t1", "task": "SECRET TASK WORDING", "expected_calls": [{"tool": "get_invoice", "args": {}}]}]
        runs = [{"task_id": "t1", "passed": False, "label": "WRONG_TOOL",
                 "calls": [{"tool": "search_invoices", "args": {}, "is_error": False, "output": "[]"}]}]
        fixes = propose_fixes(FakeLLM(), "fake:model", tools, runs, tasks)
        self.assertEqual(list(fixes), ["get_invoice"])
        self.assertNotIn("SECRET TASK WORDING", seen["prompt"])


class RunnerTests(unittest.TestCase):
    def test_override_does_not_change_the_original(self):
        tools = [{"name": "get_invoice", "description": "Gets an invoice.",
                  "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}}}]
        fixed = to_model_tools(tools, {"get_invoice": {"description": "New.", "params": {"id": "Invoice id."}}})
        self.assertEqual(fixed[0]["function"]["description"], "New.")
        self.assertEqual(fixed[0]["function"]["parameters"]["properties"]["id"]["description"], "Invoice id.")
        self.assertNotIn("description", tools[0]["input_schema"]["properties"]["id"])

    def test_end_to_end_on_practice_server(self):
        """Practice server in-process + keyword baseline: no network, no keys."""
        from practice_server import server

        async def go():
            async with Client(server) as client:
                tools = allowed_tools(await list_target_tools(client))
                task = {"id": "x", "task": "Show me invoice inv_3.",
                        "expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}}]}
                run = await run_task(LLM(), client, "mock:keyword", task, tools, {}, trial=0)
                return tools, run, task

        tools, run, task = asyncio.run(go())
        self.assertNotIn("refund_invoice", [t["name"] for t in tools])
        self.assertEqual(run["calls"][0]["tool"], "get_invoice")
        self.assertIn("inv_3", run["calls"][0]["output"])
        self.assertEqual(judge(task, run, {t["name"]: t["input_schema"] for t in tools}), (True, None))


class RuleTests(unittest.TestCase):
    def test_free_text_rules(self):
        self.assertTrue(value_matches("Azure timer trigger in Python", {"contains": ["timer", "python"]}))
        self.assertFalse(value_matches("Azure timer trigger", {"contains": ["timer", "python"]}))
        self.assertTrue(value_matches(["a"], {"any": True}))
        self.assertFalse(value_matches("", {"any": True}))
        self.assertFalse(value_matches(None, {"contains": ["x"]}))
        # Real false failure from a Microsoft Learn scan: plural and word order must not fail a run.
        self.assertTrue(value_matches("managed identities app service web app setup",
                                      {"contains": ["Managed Identity", "App Service"]}))
        self.assertFalse(value_matches("managed app", {"contains": ["Managed Identity"]}))


TOOLS = [{"name": "search_invoices", "description": "Searches invoices.",
          "input_schema": {"properties": {"query": {"type": "string"}}, "required": ["query"]}}]


def auto_task(text, rules, example, tool="search_invoices"):
    return {"task": text, "split": "tuning",
            "expected_calls": [{"tool": tool, "args": rules, "example_args": example}]}


class TaskCheckTests(unittest.TestCase):
    def test_bad_tasks_are_caught(self):
        by_name = {t["name"]: t for t in TOOLS}
        good = auto_task("Find invoices about consulting work.", {"query": {"contains": ["consulting"]}}, {"query": "consulting"})
        self.assertIsNone(problem_with(good, by_name))
        cases = {
            "unknown or blocked tool": auto_task("Refund invoice inv_1 for me.", {}, {}, tool="refund_invoice"),
            "gives away the tool name": auto_task("Use search invoices for consulting.", {}, {"query": "x"}),
            "made-up argument": auto_task("Find invoices about consulting work.", {"q": ["x"]}, {"query": "x", "q": "x"}),
            "misses required": auto_task("Find invoices about consulting work.", {}, {}),
            "do not pass the rule": auto_task("Find invoices about consulting work.",
                                              {"query": {"contains": ["consulting"]}}, {"query": "hosting"}),
        }
        for expected, task in cases.items():
            self.assertIn(expected, problem_with(task, by_name))

    def test_renumber_makes_both_splits(self):
        tasks = renumber([{"split": "tuning"} for _ in range(6)])
        self.assertEqual([t["id"] for t in tasks][:2], ["a01", "a02"])
        self.assertEqual({t["split"] for t in tasks}, {"tuning", "heldout"})

    def test_parse_json_from_chatty_reply(self):
        self.assertEqual(parse_json('Sure!\n```json\n[{"a": 1}]\n```', "["), [{"a": 1}])
        self.assertIsNone(parse_json("no json here", "["))
        cut_off = '[{"id": "t1", "task": "a"}, {"id": "t2", "task": "b"}, {"id": "t3", "ta'
        self.assertEqual([t["id"] for t in parse_json(cut_off, "[")], ["t1", "t2"])


class PipelineTests(unittest.TestCase):
    def test_auto_pipeline_offline(self):
        """Whole LangGraph pipeline on the practice server: a fake Task Builder writes 4 tasks
        (1 bad), Task Check test-calls them, the keyword baseline runs them, a report is saved."""
        from practice_server import server

        tasks_json = json.dumps([
            {"task": "Show me invoice inv_3 please.", "split": "tuning",
             "expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}, "example_args": {"id": "inv_3"}}]},
            {"task": "Which customer is called Initech?", "split": "heldout",
             "expected_calls": [{"tool": "find_customer", "args": {"name": ["Initech"]}, "example_args": {"name": "Initech"}}]},
            {"task": "Show me invoice inv_999 please.", "split": "tuning",  # does not exist: dry run fails
             "expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_999"]}, "example_args": {"id": "inv_999"}}]},
            {"task": "Book me a flight to Paris.", "split": "heldout", "expected_calls": []},
            {"task": "Which invoices are overdue right now?", "split": "tuning",
             "expected_calls": [{"tool": "search_invoices", "args": {"query": {"contains": ["overdue"]}},
                                 "example_args": {"query": "overdue"}}]},
        ])

        class FakeBuilderLLM(LLM):
            def chat(self, model, messages, tools, salt="", max_tokens=None):
                if model == "fake:builder":
                    reply = '[{"tool": "list_customers", "args": {}}]' if salt == "explore" else tasks_json
                    return {"content": reply, "tool_calls": [], "usage": {"input": 0, "output": 0}}
                return super().chat(model, messages, tools, salt, max_tokens)

        events = []
        with tempfile.TemporaryDirectory() as tmp:
            async def go():
                async with Client(server) as client:
                    graph = build_graph(FakeBuilderLLM(), client, lambda step, item: events.append(step))
                    return await graph.ainvoke({
                        "target": "python src/practice_server.py", "models": ["mock:keyword"], "trials": 1,
                        "tasks": [], "task_count": 5, "builder_model": "fake:builder", "fixer_model": None})

            import engine.pipeline as pipeline_module
            old_dir, pipeline_module.RESULTS_DIR = pipeline_module.RESULTS_DIR, Path(tmp)
            try:
                final = asyncio.run(go())
            finally:
                pipeline_module.RESULTS_DIR = old_dir
            self.assertEqual(len(final["tasks"]), 4)
            self.assertEqual([d["reason"][:11] for d in final["dropped"]], ["get_invoice"])
            self.assertNotIn("refund_invoice", [t["name"] for t in final["tools"]])
            self.assertEqual(len(final["before_runs"]), 4)
            report = (Path(final["out_dir"]) / "report.md").read_text(encoding="utf-8")
            self.assertIn("written by the Task Builder AI", report)
            self.assertIn("## Instant Check", report)
        self.assertEqual(events[0], "inspect")
        self.assertIn("instant_check", events)
        self.assertIn("report", events)


class ExplainTests(unittest.TestCase):
    def test_every_label_gets_a_plain_reason(self):
        from engine.judge import explain
        task = {"expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}}]}
        cases = [
            (run_with([{"tool": "get_invoice", "args": {"id": "inv_3"}}]), None, "Called get_invoice with the right inputs."),
            (run_with([{"tool": "search_invoices", "args": {"query": "3"}}]), "WRONG_TOOL", "Needed get_invoice, but called search_invoices."),
            (run_with([{"tool": "get_invoice", "args": {"id": "inv_9"}}]), "BAD_ARGS",
             'Called get_invoice with id = "inv_9", but it needed "inv_3".'),
            (run_with([]), "NO_TOOL_USED", "Answered without calling a tool. It needed get_invoice."),
        ]
        for run, label, expected in cases:
            self.assertEqual(explain(task, run, label, SCHEMAS), expected)
        self.assertEqual(explain({"expected_calls": []}, run_with([{"tool": "get_invoice", "args": {}}]), "WRONG_TOOL"),
                         "Should have called no tool, but called get_invoice.")


class VerdictTests(unittest.TestCase):
    def test_fix_must_help_not_only_keep_held_out(self):
        from engine.pipeline import fix_is_better

        def proof(t_fixed, t_broken, h_before, h_after):
            return {"tuning": {"fixed": t_fixed, "broken": t_broken},
                    "heldout": {"fixed": max(0, h_after - h_before), "broken": max(0, h_before - h_after),
                                "before": h_before, "after": h_after}}
        self.assertFalse(fix_is_better(proof(1, 2, 4, 4)))  # real case: held-out already 100%, overall worse
        self.assertTrue(fix_is_better(proof(3, 1, 2, 2)))
        self.assertFalse(fix_is_better(proof(5, 0, 3, 2)))  # held-out dropped
        self.assertFalse(fix_is_better(None))


class InstantCheckTests(unittest.TestCase):
    def test_weak_and_good_tools(self):
        weak = {"name": "get_usage", "description": "Usage.", "input_schema": {
            "properties": {"month": {"type": "string"}, "status": {"type": "string"}}}}
        good = {"name": "get_monthly_usage", "description": (
            "Returns API call counts for one customer in one month. Use list_customers first to get the customer id."),
            "input_schema": {"properties": {
                "customer_id": {"type": "string", "description": "Customer id like cus_2, returned by list_customers."},
                "month": {"type": "string", "description": "Month as YYYY-MM, e.g. 2026-11."}}}}
        result = instant_check([weak, good])
        by_name = {t["name"]: t for t in result["tools"]}
        rules = {f["rule"] for f in by_name["get_usage"]["findings"]}
        self.assertTrue({"vague-description", "date-no-format", "choice-no-values", "param-no-description"} <= rules)
        self.assertEqual(by_name["get_monthly_usage"]["grade"], "A")
        self.assertIn(by_name["get_usage"]["grade"], ("D", "F"))

    def test_lookalikes_but_not_read_vs_write(self):
        tools = [{"name": "list_customers", "description": "Gets customers.", "input_schema": {}},
                 {"name": "find_customer", "description": "Finds a customer.", "input_schema": {}},
                 {"name": "delete_customer", "description": "Deletes a customer.", "input_schema": {}}]
        pairs = [sorted(p["tools"]) for p in instant_check(tools)["lookalikes"]]
        self.assertEqual(pairs, [["find_customer", "list_customers"]])


if __name__ == "__main__":
    unittest.main()
