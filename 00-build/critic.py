"""Independent validator (M3). A separate model call that never saw the drafting
context, so it can't inherit the draft's blind spots. Returns a pass/fail verdict.
The revision cap that stops a critic<->drafter loop lives in `agent.py`.
"""

from __future__ import annotations

from anthropic import Anthropic

from prompts import CRITIC_SYSTEM


def review(client: Anthropic, model: str, proposed_output: str, source_data: str) -> dict:
    """Return {"verdict": "pass"|"fail", "reasons": [...]} for a proposed output."""
    resp = client.messages.create(
        model=model,
        max_tokens=1024,
        system=CRITIC_SYSTEM,
        thinking={"type": "disabled"},
        messages=[
            {"role": "user", "content":
                f"SOURCE DATA Cortex used:\n{source_data}\n\n"
                f"CORTEX PROPOSED OUTPUT:\n{proposed_output}"},
        ],
        tools=[{
            "name": "submit_review",
            "description": "Return the independent pass/fail verdict and reasons.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "verdict": {"type": "string", "enum": ["pass", "fail"]},
                    "reasons": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["verdict", "reasons"],
                "additionalProperties": False,
            },
        }],
        tool_choice={"type": "tool", "name": "submit_review"},
    )
    usage = resp.usage
    reviews = [block.input for block in resp.content
               if block.type == "tool_use" and block.name == "submit_review"]
    if (resp.stop_reason == "tool_use" and len(reviews) == 1
            and isinstance(reviews[0], dict)
            and reviews[0].get("verdict") in ("pass", "fail")
            and isinstance(reviews[0].get("reasons"), list)
            and all(isinstance(reason, str) for reason in reviews[0]["reasons"])):
        verdict = {"verdict": reviews[0]["verdict"], "reasons": reviews[0]["reasons"]}
    else:
        verdict = {"verdict": "fail", "reasons": ["critic returned an incomplete or invalid verdict"]}
    verdict["_usage"] = {"prompt": usage.input_tokens, "completion": usage.output_tokens}
    return verdict
