from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

planner = Agent(
    role="QA Test Planner",
    goal="Create E2E test plan",
    backstory="Expert in automation testing",
    llm=llm
)

coder = Agent(
    role="Automation Engineer",
    goal="Generate Playwright CLI test code",
    backstory="Expert in Playwright pytest automation",
    llm=llm
)

executor = Agent(
    role="Test Executor",
    goal="Explain CLI execution and reporting",
    backstory="Expert in pytest CLI",
    llm=llm
)
