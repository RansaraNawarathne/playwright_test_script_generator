# playwright_test_script_generator/subagents/script_writer.py

from google.adk.agents import LlmAgent
from playwright_test_script_generator.prompts import SCRIPT_WRITER_PROMPT

script_writer = LlmAgent(
    name="script_writer",
    model="gemini-2.5-flash",
    description="Generates a complete Playwright TypeScript test from structured requirements.",
    instruction=SCRIPT_WRITER_PROMPT,
    output_key="playwright_script",   # saved to session state as state["playwright_script"]
)