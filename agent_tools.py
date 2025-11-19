"""
Tool Definition of AI tools for the todo agent.
Using Microsoft Agent Framework ai_function decorator.
"""
from agent_framework import ai_function

@ai_function(name="createTask", description="Create a new todo task")
def create_task(text: str) -> str:
    """Create a new task - this will be ejecuted by el frontend"""
    return f"Task created: {text}"

@ai_function(name="toggleTaskStatus", description="Mark a task as done or undone")
def toggle_task(id: int) -> str:
    """Toggle task status - this will be ejecuted by el frontend"""
    return f"Toggled task {id}"

@ai_function(name="deleteTask", description="Delete a task")
def delete_task(id: int) -> str:
    """Delete task - this will be ejecuted by el frontend"""
    return f"Deleted task {id}"
