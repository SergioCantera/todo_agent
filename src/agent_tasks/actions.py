"""Action definition available for the agent."""

from typing import List, Dict, Any
from agent_state_bridge.models import Action


def get_available_actions() -> List[Action]:
    """
    Define availabel actions that agent can use.
    
    Returns:
        List of available actions
    """
    return [
        Action(
            type="function",
            payload={
                "name":"createTask",
                "description":"Create a new task",
                "parameters":{
                    "type":"object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "Description of the task"
                        }
                    },
                    "required": ["text"]
                }
            }
        ),
        Action(
            type="function",
            payload={
                "name": "toggleTaskStatus",
                "description": "Mark a task as done or undone (toggle completion status)",
                "parameters":{
                    "type": "object",
                    "properties": {
                        "task_id": {
                            "type": "integer",
                            "description": "ID of the task to toggle"
                        }
                    },
                    "required": ["task_id"]
                }
            }
        ),
        Action(
            type="function",
            payload={
                "name":"deleteTask",
                "description":"Delete a task from the list",
                "parameters":{
                    "type":"object",
                    "properties": {
                        "task_id": {
                            "type": "integer",
                            "description": "ID of the task to delete"
                        }
                    },
                    "required": ["task_id"]
                }
            }
        ),
        Action(
            type="function",
            payload={
                "name":"list_tasks",
                "description":"List tasks based on filter",
                "parameters":{
                    "type":"object",
                    "properties": {
                        "filter": {
                            "type": "string", 
                            "description": "Filter: 'all', 'pending', 'completed'",
                            "required": False,
                            "default": "all"
                        }
                    }
                }
            }
        ),
        Action(
            type="function",
            payload={
                "name":"clear_completed_tasks",
                "description":"Clear all completed tasks",
                "parameters":{
                    "type":"object",
                    "properties": {},
                    "required": []
                }
            }
        )
    ]