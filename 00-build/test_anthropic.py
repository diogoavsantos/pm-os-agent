import contextlib
import copy
import io
import unittest
from unittest.mock import Mock, patch

from anthropic.types import Message, TextBlock, ToolUseBlock, Usage

import agent
from critic import review


def response(content, stop_reason="end_turn"):
    return Message(
        id="msg_test", type="message", role="assistant", model=agent.MODEL,
        content=content, stop_reason=stop_reason,
        usage=Usage(input_tokens=100, output_tokens=20),
    )


def tool_call(name, inputs, call_id="tool_test"):
    return ToolUseBlock(type="tool_use", id=call_id, name=name, input=inputs)


class AnthropicTests(unittest.TestCase):
    def test_tool_results_and_revision_preserve_conversation(self):
        client = Mock()
        requests = []
        replies = iter([
            response([
                TextBlock(type="text", text="Gathering project context."),
                tool_call("get_project", {"project_id": "P-NORTH"}, "project"),
                tool_call("get_activity", {"project_id": "P-NORTH"}, "activity"),
            ], "tool_use"),
            response([TextBlock(type="text", text="First draft")]),
            response([TextBlock(type="text", text="DONE: queued for your review")]),
        ])

        def create(**kwargs):
            requests.append(copy.deepcopy(kwargs))
            return next(replies)

        client.messages.create.side_effect = create
        verdicts = [
            {"verdict": "fail", "reasons": ["Cite the source"],
             "_usage": {"prompt": 30, "completion": 10}},
            {"verdict": "pass", "reasons": [],
             "_usage": {"prompt": 30, "completion": 10}},
        ]
        with (patch.object(agent, "Anthropic", return_value=client),
              patch.object(agent, "review", side_effect=verdicts) as critic,
              patch.object(agent, "emit_deliverable") as emit,
              patch.object(agent, "COST_CAP_USD", 1),
              patch.object(agent, "MAX_ITERATIONS", 8),
              patch.object(agent, "MAX_REVISIONS", 2),
              contextlib.redirect_stdout(io.StringIO())):
            agent.run()

        self.assertEqual(len(requests), 3)
        self.assertEqual(requests[0]["system"], agent.CORTEX_SYSTEM)
        history = requests[1]["messages"]
        self.assertEqual(history[1]["role"], "assistant")
        self.assertEqual(history[1]["content"][0]["text"], "Gathering project context.")
        results = history[2]["content"]
        self.assertEqual([item["tool_use_id"] for item in results], ["project", "activity"])
        self.assertTrue(all(item["type"] == "tool_result" for item in results))
        self.assertIn("P-NORTH", results[0]["content"])
        self.assertIn("Cite the source", requests[2]["messages"][-1]["content"])
        self.assertEqual(critic.call_count, 2)
        self.assertTrue(emit.call_args.kwargs["accepted"])
        expected = ((3 * 100 + 2 * 30) * agent.PRICE_IN
                    + (3 * 20 + 2 * 10) * agent.PRICE_OUT) / 1_000_000
        self.assertAlmostEqual(emit.call_args.kwargs["cost"], expected)

    def test_truncated_output_is_held_without_running_tools_or_critic(self):
        client = Mock()
        client.messages.create.return_value = response([
            tool_call("propose_stories", {"project_id": "P-NORTH", "stories": ["Draft"]})
        ], "max_tokens")
        with (patch.object(agent, "Anthropic", return_value=client),
              patch.object(agent, "review") as critic,
              patch.object(agent, "emit_deliverable") as emit,
              patch.dict(agent.tools.TOOLS, {"propose_stories": Mock()}) as registry,
              contextlib.redirect_stdout(io.StringIO())):
            agent.run()
            registry["propose_stories"].assert_not_called()
        critic.assert_not_called()
        self.assertFalse(emit.call_args.kwargs["accepted"])
        self.assertIn("max_tokens", emit.call_args.kwargs["reason"])

    def test_cost_threshold_stops_before_next_request(self):
        client = Mock()
        client.messages.create.return_value = response([
            tool_call("get_project", {"project_id": "P-NORTH"})
        ], "tool_use")
        with (patch.object(agent, "Anthropic", return_value=client),
              patch.object(agent, "COST_CAP_USD", 0.0000001),
              patch.object(agent, "MAX_ITERATIONS", 8),
              patch.object(agent, "emit_deliverable") as emit,
              contextlib.redirect_stdout(io.StringIO())):
            agent.run()
        self.assertEqual(client.messages.create.call_count, 1)
        self.assertFalse(emit.call_args.kwargs["accepted"])
        self.assertIn("cost cap", emit.call_args.kwargs["reason"])

    def test_critic_uses_separate_system_and_structured_verdict(self):
        client = Mock()
        client.messages.create.return_value = response([
            tool_call("submit_review", {"verdict": "pass", "reasons": []})
        ], "tool_use")
        verdict = review(client, agent.MODEL, "Draft", "Source")
        self.assertEqual(verdict, {
            "verdict": "pass", "reasons": [],
            "_usage": {"prompt": 100, "completion": 20},
        })
        request = client.messages.create.call_args.kwargs
        self.assertEqual(request["tool_choice"], {"type": "tool", "name": "submit_review"})
        self.assertEqual(len(request["messages"]), 1)
        self.assertIn("SOURCE DATA Cortex used:\nSource", request["messages"][0]["content"])
        self.assertNotEqual(request["system"], agent.CORTEX_SYSTEM)

    def test_critic_rejects_missing_malformed_or_truncated_verdict(self):
        cases = [
            response([TextBlock(type="text", text='{"verdict": "pass"}')]),
            response([tool_call("submit_review", {"verdict": "unknown", "reasons": []})], "tool_use"),
            response([tool_call("submit_review", {"verdict": "pass", "reasons": "wrong type"})], "tool_use"),
            response([tool_call("submit_review", {"verdict": "pass", "reasons": []})], "max_tokens"),
        ]
        for reply in cases:
            with self.subTest(reply=reply):
                client = Mock()
                client.messages.create.return_value = reply
                verdict = review(client, agent.MODEL, "Draft", "Source")
                self.assertEqual(verdict["verdict"], "fail")
                self.assertTrue(verdict["reasons"])


if __name__ == "__main__":
    unittest.main()
