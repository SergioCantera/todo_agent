"""Example custom tool for the agent."""

from typing import Dict, Any


async def calculate_sum(numbers: list[float]) -> Dict[str, Any]:
    """
    Calculate the sum of a list of numbers.
    
    Args:
        numbers: List of numbers to sum
        
    Returns:
        Dictionary with the result
    """
    total = sum(numbers)
    return {
        "result": total,
        "count": len(numbers),
        "average": total / len(numbers) if numbers else 0
    }


async def get_task_info(task_id: str) -> Dict[str, Any]:
    """
    Get information about a task (example).
    
    Args:
        task_id: Task identifier
        
    Returns:
        Dictionary with task information
    """
    # This is a placeholder - in a real app, you'd query a database
    return {
        "task_id": task_id,
        "status": "pending",
        "title": f"Task {task_id}",
        "description": "Example task description"
    }
