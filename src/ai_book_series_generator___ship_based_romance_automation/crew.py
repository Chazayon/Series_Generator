import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileReadTool

from .tools.custom_tool import ValidateSceneBriefTool, WriteTextFileTool

@CrewBase
class AiBookSeriesGeneratorShipBasedRomanceAutomationCrew:
    """AiBookSeriesGeneratorShipBasedRomanceAutomation crew"""

    
    @agent
    def orchestrator(self) -> Agent:
        
        return Agent(
            config=self.agents_config["orchestrator"],
            
            
            tools=[FileReadTool(), ValidateSceneBriefTool(), WriteTextFileTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openrouter/openai/gpt-5.1",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def scene_brief_creator(self) -> Agent:
        
        return Agent(
            config=self.agents_config["scene_brief_creator"],
            
            
            tools=[FileReadTool(), ValidateSceneBriefTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openrouter/google/gemini-2.5-pro",
                temperature=0.7,
            ),
        )
    
    @agent
    def prose_writer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["prose_writer"],
            
            
            tools=[FileReadTool(), ValidateSceneBriefTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openrouter/moonshotai/kimi-k2-thinking",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def initialize_book_project(self) -> Task:
        return Task(
            config=self.tasks_config["initialize_book_project"],
            markdown=False,
            
            
        )
    
    @task
    def generate_comprehensive_scene_brief(self) -> Task:
        return Task(
            config=self.tasks_config["generate_comprehensive_scene_brief"],
            markdown=False,
            
            
        )

    @task
    def review_scene_brief_quality(self) -> Task:
        return Task(
            config=self.tasks_config["review_scene_brief_quality"],
            markdown=False,


        )
    
    @task
    def write_chapter_prose(self) -> Task:
        return Task(
            config=self.tasks_config["write_chapter_prose"],
            markdown=False,
            
            
        )
    
    @task
    def finalize_and_store_chapter(self) -> Task:
        return Task(
            config=self.tasks_config["finalize_and_store_chapter"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the AiBookSeriesGeneratorShipBasedRomanceAutomation crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openrouter/openai/gpt-4o-mini"),
        )
