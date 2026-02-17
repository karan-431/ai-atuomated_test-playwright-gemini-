from crewai import Crew
from agents.agents import planner, coder, executor
from agents.tasks import plan_task, code_task, execute_task

crew = Crew(
    agents=[planner, coder, executor],
    tasks=[plan_task, code_task, execute_task],
    verbose=True
)
