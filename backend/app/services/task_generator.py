import json
from langchain.chat_models import ChatAnthropic
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List
import os

class GeneratedTask(BaseModel):
    title: str = Field(description="Task title")
    description: str = Field(description="Detailed task description")
    priority: str = Field(description="Task priority: high, medium, low")
    estimated_hours: float = Field(description="Estimated time in hours")

class TaskGeneratorService:
    def __init__(self):
        self.llm = ChatAnthropic(
            anthropic_api_key=os.getenv('CLAUDE_API_KEY'),
            model="claude-3-opus-20240229"
        )
        self.parser = PydanticOutputParser(pydantic_object=GeneratedTask)
    
    def generate_tasks(self, use_case: str) -> tuple[List[dict], str]:
        """
        Generate tasks from natural language use case.
        Returns: (tasks list, summary)
        """
        prompt = ChatPromptTemplate.from_template("""
        You are an expert project manager. Analyze the following use case and break it down into specific, actionable tasks.
        
        Use Case: {use_case}
        
        Generate between 3-7 concrete tasks. For each task, provide:
        - A clear, concise title
        - A detailed description
        - Priority level (high, medium, low)
        - Estimated hours to complete
        
        Return ONLY a valid JSON array of tasks. Each task must have: title, description, priority, estimated_hours
        
        Format your response as a JSON array:
        [
            {{
                "title": "Task title",
                "description": "Task description",
                "priority": "high|medium|low",
                "estimated_hours": 4.0
            }}
        ]
        """)
        
        try:
            chain = prompt | self.llm
            response = chain.invoke({"use_case": use_case})
            
            # Parse JSON response
            content = response.content.strip()
            # Remove markdown code blocks if present
            if content.startswith('```'):
                content = content.split('```')[1]
                if content.startswith('json'):
                    content = content[4:]
            
            tasks = json.loads(content)
            
            # Create summary
            summary = f"Generated {len(tasks)} tasks from use case: {use_case[:50]}..."
            
            return tasks, summary
            
        except Exception as e:
            print(f"Error generating tasks: {str(e)}")
            raise
