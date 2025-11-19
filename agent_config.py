"""
Inicialización y configuración del agente y cliente LLM.
"""
import os
from dotenv import load_dotenv
from agent_framework import ChatAgent
from agent_framework.openai import OpenAIChatClient
from agent_tools import create_task, toggle_task, delete_task

load_dotenv()

# Define chat client from Microsoft Agent Framework
def get_chat_client():
    return OpenAIChatClient(
        model_id=os.getenv("LLM_MODEL_ID", "gpt-4o-mini"),
        api_key=os.getenv("LLM_API_TOKEN"),
        base_url=os.getenv("LLM_BASE_URL", "https://models.inference.ai.azure.com")
    )

# Define chat agent from Microsoft Agent Framework
def get_agent(system_content: str):
    chat_client = get_chat_client()
    return ChatAgent(
        chat_client=chat_client,
        instructions=system_content,
        tools=[create_task, toggle_task, delete_task]
    )
