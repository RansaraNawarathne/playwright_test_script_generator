# playwright_test_script_generator/tools.py

import json
import re
from google.adk.tools import FunctionTool


def parse_review_result(review_output: str) -> dict:
    """
    Parses the reviewer agent's JSON output and extracts the score,
    approval status, and feedback. Also stores the clean script from state.

    Args:
        review_output: The raw string output from the script reviewer agent.

    Returns:
        A dict with keys: score, approved, summary, suggested_improvements.
    """
    # Strip markdown fences if the model wraps output despite instructions
    cleaned = re.sub(r"```(?:json)?|```", "", review_output).strip()

    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError:
        # Fallback: try to extract score with regex if JSON is malformed
        score_match = re.search(r'"score"\s*:\s*(\d+)', review_output)
        approved_match = re.search(r'"approved"\s*:\s*(true|false)', review_output)
        return {
            "score": int(score_match.group(1)) if score_match else 0,
            "approved": approved_match.group(1) == "true" if approved_match else False,
            "summary": "Could not parse full review output.",
            "suggested_improvements": [],
        }

    return {
        "score": result.get("score", 0),
        "approved": result.get("approved", False),
        "summary": result.get("summary", ""),
        "suggested_improvements": result.get("suggested_improvements", []),
        "feedback": result.get("feedback", []),
    }


parse_review_result_tool = FunctionTool(func=parse_review_result)