from dotenv import load_dotenv
load_dotenv()

from crewai import Agent

# ✅ Use LiteLLM string (THIS IS THE FIX)
llm = "groq/llama-3.1-8b-instant"

# Research Agent
research_agent = Agent(
    role="Research Specialist",
    goal="Find accurate information about a specific topic.",
    backstory="Expert in research and information gathering.",
    llm=llm,
    verbose=True
)

# Analysis Agent
analysis_agent = Agent(
    role="Data Analyst",
    goal="Analyze data and provide insights.",
    backstory="Expert in data analysis.",
    llm=llm,
    verbose=True
)

# Summary Agent
summary_agent = Agent(
    role="Teacher",
    goal="Summarize information and explain concepts clearly.",
    backstory="Experienced educator.",
    llm=llm,
    verbose=True
)