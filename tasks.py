from crewai import Task
from agents import research_agent, analysis_agent, summary_agent
research_task = Task(
    description="Research the topic:{topic}. Collect important facts and explaination",
    expected_output="A detailed resaerch report wit key facts about the topic",
    agent=research_agent
)

analysis_task = Task(
     description="Analyse the reaserch findings and identify the key insights",
    expected_output="A list of impotant insights derived from the research",
    agent=analysis_agent
)

summary_task = Task(
    description="Summarisde the reaserch and analysis findings and conclude",
    expected_output="A clear and concise summary of key insights",
    agent=summary_agent   
)