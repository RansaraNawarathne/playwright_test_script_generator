# playwright_test_script_generator/subagents/requirement_analyst.py

from google.adk.agents import LlmAgent
from playwright_test_script_generator.prompts import REQUIREMENT_ANALYST_PROMPT

requirement_analyst = LlmAgent(
    name="requirement_analyst",
    model="gemini-2.5-flash",
    description="Analyzes user input and extracts structured test requirements as JSON.",
    instruction=REQUIREMENT_ANALYST_PROMPT,
    output_key="requirements",   # saved to session state as state["requirements"]
)