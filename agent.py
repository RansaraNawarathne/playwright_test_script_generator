from google.adk.agents import SequentialAgent, LoopAgent
from playwright_test_script_generator.subagents import (
    requirement_analyst,
    script_writer,
    script_reviewer,
)

# --- Inner loop: writer + reviewer repeat until score >= 8 or 3 iterations ---
review_loop = LoopAgent(
    name="review_loop",
    max_iterations=3,
    sub_agents=[script_writer, script_reviewer],
)

# --- Outer pipeline: analyst runs once, then the review loop runs ---
root_agent = SequentialAgent(
    name="playwright_test_generator",
    description=(
        "Generates a production-quality Playwright TypeScript test from a plain-English "
        "description and an endpoint URL. Iteratively reviews and improves the script "
        "up to 3 times, stopping early when the score reaches 8/10 or above."
    ),
    sub_agents=[requirement_analyst, review_loop],
)