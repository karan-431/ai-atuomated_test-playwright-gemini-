from crewai import Task
from agents.agents import planner, coder, executor

plan_task = Task(
    description="Create E2E test plan for demoblaze website",
    expected_output="Detailed list of test scenarios",
    agent=planner
)

code_task = Task(
    description="Generate Playwright pytest automation script",
    expected_output="Complete Playwright test code",
    agent=coder
)

execute_task = Task(
    description="Explain how to run Playwright CLI and generate report",
    expected_output="CLI commands and execution steps",
    agent=executor
)
