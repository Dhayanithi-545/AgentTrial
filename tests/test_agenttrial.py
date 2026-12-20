"""Offline tests for the parts that decide pass/fail, safety and scores.

Run from the project folder:  python -m unittest discover tests -v
No internet and no API keys needed.
"""

import asyncio
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))  # find the app code

import agenttrial as at  # noqa: E402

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
            {"name": "list_things", "description": "Lists things."},  # no annotation = unknown
            {"name": "sync", "description": "Sends data out.", "annotations": {"read_only_hint": True}},  # hint lies
        ]
        self.assertEqual([at.classify_tool(t) for t in tools], ["read-only", "write", "unknown", "write"])
        self.assertEqual([t["name"] for t in at.allowed_tools(tools)], ["get_invoice"])
        self.assertEqual(len(at.allowed_tools(tools, allow_write=True)), 4)


class JudgeTests(unittest.TestCase):
    single = {"expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}}]}
    two_step = {"expected_calls": [[{"tool": "find_customer", "args": {"name": ["Globex"]}},
                                    {"tool": "list_customers", "args": {"q": ["Globex"]}}],
                                   {"tool": "list_invoices", "args": {"customer_id": ["cus_2"]}}]}

    def check(self, task, run, expected):
        self.assertEqual(at.judge(task, run, SCHEMAS), expected)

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
        self.assertTrue(at.value_matches(5, [5.0]))
        self.assertFalse(at.value_matches(True, [1]))
        self.assertTrue(at.value_matches("2026-11", ["2026 11"]))


class MetricTests(unittest.TestCase):
    def test_wilson_range(self):
        low, high = at.wilson(27, 30)
        self.assertEqual((round(low * 100), round(high * 100)), (74, 97))
        self.assertEqual(at.wilson(0, 0), (0.0, 0.0))

    def test_pass_all_trials(self):
        results = [{"task_id": "a", "model": "m", "passed": p} for p in (True, True, True)]
        results += [{"task_id": "b", "model": "m", "passed": p} for p in (True, False, True)]
        self.assertEqual(at.pass_hat_k(results, 3), 0.5)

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
        s = at.summarize(results, tasks, {"list_issues": {}, "search_issues": {}})
        self.assertAlmostEqual(s["per_tool"]["list_issues"]["precision"], 10 / 13)
        self.assertAlmostEqual(s["per_tool"]["search_issues"]["recall"], 0.7)
        self.assertEqual(s["confusion"]["search_issues"]["list_issues"], 3)

    def test_paired_compare(self):
        before = [{"task_id": "a", "model": "m", "trial": 0, "passed": False, "label": "WRONG_TOOL"},
                  {"task_id": "b", "model": "m", "trial": 0, "passed": True, "label": None}]
        after = [{"task_id": "a", "model": "m", "trial": 0, "passed": True, "label": None},
                 {"task_id": "b", "model": "m", "trial": 0, "passed": False, "label": "BAD_ARGS"}]
        self.assertEqual(at.compare(before, after),
                         {"fixed": 1, "broken": 1, "before": 1, "after": 1, "pairs": 2})


class FixerTests(unittest.TestCase):
    def test_fixer_never_sees_task_text_and_ignores_unknown_tools(self):
        seen = {}

        class FakeLLM:
            def chat(self, model, messages, tools, salt=""):
                seen["prompt"] = messages[0]["content"]
                return {"content": '{"get_invoice": {"description": "Returns one invoice.", "why": "vague"},'
                                   ' "made_up_tool": {"description": "x"}}', "tool_calls": [], "usage": {}}

        tools = [{"name": "get_invoice", "description": "Gets an invoice.", "input_schema": {}}]
        tasks = [{"id": "t1", "task": "SECRET TASK WORDING", "expected_calls": [{"tool": "get_invoice", "args": {}}]}]
        runs = [{"task_id": "t1", "passed": False, "label": "WRONG_TOOL",
                 "calls": [{"tool": "search_invoices", "args": {}, "is_error": False, "output": "[]"}]}]
        fixes = at.propose_fixes(FakeLLM(), "fake:model", tools, runs, tasks)
        self.assertEqual(list(fixes), ["get_invoice"])
        self.assertNotIn("SECRET TASK WORDING", seen["prompt"])


class RunnerTests(unittest.TestCase):
    def test_override_does_not_change_the_original(self):
        tools = [{"name": "get_invoice", "description": "Gets an invoice.",
                  "input_schema": {"type": "object", "properties": {"id": {"type": "string"}}}}]
        fixed = at.to_model_tools(tools, {"get_invoice": {"description": "New.", "params": {"id": "Invoice id."}}})
        self.assertEqual(fixed[0]["function"]["description"], "New.")
        self.assertEqual(fixed[0]["function"]["parameters"]["properties"]["id"]["description"], "Invoice id.")
        self.assertNotIn("description", tools[0]["input_schema"]["properties"]["id"])

    def test_end_to_end_on_practice_server(self):
        """Practice server in-process + keyword baseline: no network, no keys."""
        from practice_server import server

        async def go():
            async with at.Client(server) as client:
                tools = at.allowed_tools(await at.list_target_tools(client))
                task = {"id": "x", "task": "Show me invoice inv_3.",
                        "expected_calls": [{"tool": "get_invoice", "args": {"id": ["inv_3"]}}]}
                run = await at.run_task(at.LLM(), client, "mock:keyword", task, tools, {}, trial=0)
                return tools, run, task

        tools, run, task = asyncio.run(go())
        self.assertNotIn("refund_invoice", [t["name"] for t in tools])
        self.assertEqual(run["calls"][0]["tool"], "get_invoice")
        self.assertIn("inv_3", run["calls"][0]["output"])
        self.assertEqual(at.judge(task, run, {t["name"]: t["input_schema"] for t in tools}), (True, None))


if __name__ == "__main__":
    unittest.main()
