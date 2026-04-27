## This ties the YAML prompts to the Pydantic structured output model, instructing the LLM to format its response perfectly
## This ensures that the output is always in the expected format, making it easier to parse and use in subsequent steps of the workflow.

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from meeting_assistant_flow.types import MeetingTaskList

@CrewBase
class MeetingAssistantCrew:
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def meeting_analyzer(self) -> Agent:
        return Agent(config=self.agents_config['meeting_analyzer'])

    @task
    def analyze_meeting(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_meeting'],
            output_pydantic=MeetingTaskList # Forces Ollama to return our strict format
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
        )