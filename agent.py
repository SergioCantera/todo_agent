"""
FastAPI server for ToDo agent.
"""
import os
import json
import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from typing import List, Dict, Any
from agent_state_bridge.fastapi import create_agent_router
from agent_state_bridge.models import Message, AgentResponse, Action
from agent_framework import ChatMessage, Role
from agent_config import get_agent

app = FastAPI(title="ToDo Agent with Microsoft Agent Framework")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def todo_agent(
    messages: List[Message],
    actions: List[Action],
    context: Dict[str, Any]) -> AgentResponse:
    """
    Todo assistant agent handler.
    """
    todos = context.get('todos', [])
    summary = context.get('summary', {})

    pending_todos = [t for t in todos if not t.get('done', False)]
    completed_todos = [t for t in todos if t.get('done', False)]

    if pending_todos:
        pending_list = "\n".join([f"  {i+1}. ID={t['id']}: {t['text']}" for i, t in enumerate(pending_todos)])
    else:
        pending_list = "  (none)"

    if completed_todos:
        completed_list = "\n".join([f"  ✓ ID={t['id']}: {t['text']}" for t in completed_todos])
    else:
        completed_list = "  (none)"

    actions_context = ""
    if actions:
        actions_context = "\n\nRECENT USER ACTIONS:\n" + "\n".join([
            f"- {action.type}: {action.payload}" for action in actions
        ])

    system_content = f"""You are a helpful todo list assistant. Help users manage their tasks effectively.

    CURRENT TASK STATUS:
    Total tasks: {summary.get('total', 0)}
    Completed: {summary.get('completed', 0)}
    Pending: {summary.get('pending', 0)}
    Completion rate: {summary.get('completionRate', 0)}%

    PENDING TASKS:
    {pending_list}

    COMPLETED TASKS:
    {completed_list}
    {actions_context}

    IMPORTANT: When users ask you to create, complete, or delete tasks, you MUST use the corresponding functions:
    - Use createTask() to add new tasks
    - Use toggleTaskStatus() to mark tasks as done/undone
    - Use deleteTask() to remove tasks

    Always include the task ID when toggling or deleting tasks. IDs are shown above.

    RESPONSE FORMAT:
    - Use **bold** for important information and task names
    - Use bullet lists (- ) for multiple items
    - Use emojis appropriately (✅ ❌ 📝 ⏰ 🎯 etc.)
    - Keep responses clear and well-structured with markdown

    GUIDELINES:
    - Be encouraging and supportive about task completion
    - Provide actionable suggestions
    - Keep responses concise but helpful
    - When asked about productivity, give practical tips
    - Celebrate accomplishments when tasks are completed
    - ALWAYS use functions to modify tasks, don't just describe what to do
    """

    chat_messages = [ChatMessage(role=Role.SYSTEM, content=system_content)]
    for msg in messages:
        role = Role.USER if msg.role == "user" else Role.ASSISTANT
        chat_messages.append(ChatMessage(role=role, content=msg.content))

    agent = get_agent(system_content)
    last_message = messages[-1].content if messages else ""
    result = await agent.run(last_message)

    result_actions = []
    action_descriptions = []

    if hasattr(result, 'messages') and result.messages:
        for message in result.messages:
            if hasattr(message, 'contents') and message.contents:
                for content in message.contents:
                    if hasattr(content, 'name') and hasattr(content, 'arguments'):
                        function_name = content.name
                        arguments = content.arguments
                        if isinstance(arguments, str):
                            try:
                                arguments = json.loads(arguments)
                            except json.JSONDecodeError:
                                print(f"[ERROR] Failed to parse arguments: {arguments}")
                                continue
                        action_type = None
                        payload = {}
                        if function_name == "createTask":
                            action_type = 'post'
                            task_text = arguments.get('text', '')
                            payload = {'text': task_text}
                            action_descriptions.append(f'creada la tarea "{task_text}"')
                        elif function_name == "toggleTaskStatus":
                            action_type = 'put'
                            task_id = arguments.get('id')
                            payload = {'siero_todoid': task_id}
                            task = next((t for t in todos if t['id'] == task_id), None)
                            if task:
                                status = "completada" if not task.get('done') else "marcada como pendiente"
                                action_descriptions.append(f'{status} la tarea "{task["text"]}"')
                            else:
                                action_descriptions.append(f'actualizada la tarea #{task_id}')
                        elif function_name == "deleteTask":
                            action_type = 'delete'
                            task_id = arguments.get('id')
                            payload = {'siero_todoid': task_id}
                            task = next((t for t in todos if t['id'] == task_id), None)
                            if task:
                                action_descriptions.append(f'eliminada la tarea "{task["text"]}"')
                            else:
                                action_descriptions.append(f'eliminada la tarea #{task_id}')
                        if action_type:
                            result_actions.append(Action(type=action_type, payload=payload))

    if result_actions:
        if len(action_descriptions) == 1:
            response_text = f"✅ **{action_descriptions[0].capitalize()}**"
        else:
            response_text = "✅ **He realizado las siguientes acciones:**\n\n" + "\n".join([f"- {desc}" for desc in action_descriptions])
        if result.text:
            response_text = result.text + "\n\n" + response_text
    else:
        response_text = result.text or "¡Estoy aquí para ayudarte a gestionar tus tareas! 📝"

    return AgentResponse(
        response=response_text,
        actions=result_actions if result_actions else None,
        context=None
    )

router = create_agent_router(
    todo_agent,
    tags=["agent-framework"]
)
app.include_router(router)

async def main() -> None:
    config = uvicorn.Config(app, host="0.0.0.0", port=8000, log_level="info")
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main())