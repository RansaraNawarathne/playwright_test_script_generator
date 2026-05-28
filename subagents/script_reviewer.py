# playwright_test_script_generator/subagents/script_reviewer.py

from google.adk.agents import LlmAgent
from playwright_test_script_generator.prompts import SCRIPT_REVIEWER_PROMPT
from playwright_test_script_generator.tools import parse_review_result_tool

script_reviewer = LlmAgent(
    name="script_reviewer",
    model="gemini-2.5-flash",
    description="Reviews a Playwright test script and scores it out of 10.",
    instruction=SCRIPT_REVIEWER_PROMPT,
    tools=[parse_review_result_tool],
    output_key="review_result",   # saved to session state as state["review_result"]
)