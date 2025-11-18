"""
ToDo Agent configuration and setup using Microsoft Agent Framework and agent-state-bridge.
"""

import logging
from typing import List,Dict,Any, Optional
from openai import AsyncOpenAI
from .config import settings
from agent_state_bridge.models import AgentResponse, Action, Message

logger = logging.getLogger(__name__)


class TaskAgent:
    """AI Agent for task management using Microsoft Agent Framework."""

    def __init__(self):
        """Initialize the Task Agent with GitHub Models."""
        # Configure OpenAI client for GitHub Models
        self.client = AsyncOpenAI(
            base_url=settings.LLM_BASE_URL,
            api_key=settings.LLM_API_TOKEN,
        )
        
        self.model_name = settings.LLM_MODEL_ID
        self.temperature = settings.TEMPERATURE
        self.max_iterations = settings.MAX_ITERATIONS
        
        logger.info(f"TaskAgent initialized with model: {self.model_name}")

    async def process_agent_request(
            self,
            messages: List[Message],
            actions: List[Action],
            context: Dict[str, Any]
    ) -> AgentResponse:
        """
        Process an agent request with messages, actions and context.
        
        Args:
            messages: List of messages in the conversation
            actions: List of available actions for the agent
            context: Current state/context of the application
        
        Returns:
            AgentResponse object containing the agent's reply
        """
        try:
            # 1. Build system prompt with context and actions
            system_prompt = self._build_system_prompt(actions, context)

            # 2. Convert messages to OpenAI format
            openai_messages = [{"role": "system", "content": system_prompt}]
            for msg in messages:
                openai_messages.append({
                    "role": msg.role,
                    "content": msg.content
                })

            # 3. Call the model
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=openai_messages,
                temperature=self.temperature,
            )

            # 4. Extract response
            assistant_message = response.choices[0].message.content

            # 5. Analyze response for actions (if any)
            suggested_actions = self._extract_action_from_response(assistant_message, actions)

            # 6. Return AgentResponse
            return AgentResponse(
                response=assistant_message,
                actions=suggested_actions if suggested_actions else None
            )
        except Exception as e:
            logger.error(f"Error processing agent request: {str(e)}")
            raise
    
    def _build_system_prompt(self, actions: List[Action], context: Dict[str, Any]) -> str:
        """
        Build the system prompt including available actions and context.
        
        Args:
            actions: List of available actions
            context: Current state/context of the application
        """
        # Describe available actions
        actions_desc = "\n".join(
            [f"- {action.name}: {action.description}" for action in actions]
        )

        # Describe context (todos)
        tasks_info = ""
        if "tasks" in context:
            pending = [t for t in context["tasks"] if not t.get("completed", False)]
            completed = [t for t in context["tasks"] if t.get("completed", False)]
            tasks_info = f"""
            Current state of tasks:
            - Total tasks: {len(context["tasks"])}
            - Pending tasks: {len(pending)}
            - Completed tasks: {len(completed)}
            """

        return f"""You are an IA Agent specializaed in Task Management.
        {tasks_info}

        Available actions you can perform:
        {actions_desc}

        When the user asks you to perform an action, respond with the action name. For example: "I've created the task 'Buy milk'. [ACTION: create_task]"
        Always be kind and helpful."""
    
    def _extract_action_from_response(self, response: str, actions: List[Action]) -> Optional[List[Dict[str, Any]]]:
        """
        Extract suggested actions from the agent's response.
        
        Args:
            response: The agent's response message
            actions: List of available actions
            
        Returns:
            List of suggested actions with parameters or None
        """
        suggested_actions = []
        for action in actions:
            action_tag = f"[ACTION: {action.name}]"
            if action_tag in response:
                # Here we could parse parameters if needed
                suggested_actions.append({
                    "name": action.name,
                    "parameters": {}  # Placeholder for parameters extraction
                })
        return suggested_actions if suggested_actions else None

    async def chat(self, message: str, conversation_history: Optional[List[dict]] = None) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            message: User message
            conversation_history: Optional conversation history
            
        Returns:
            Agent response as string
        """
        try:
            # Prepare messages
            messages = conversation_history or []
            messages.append({"role": "user", "content": message})
            
            # Call the model
            response = await self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=self.temperature,
            )
            
            # Extract response
            assistant_message = response.choices[0].message.content
            
            logger.info(f"Agent responded to message: {message[:50]}...")
            return assistant_message
            
        except Exception as e:
            logger.error(f"Error in agent chat: {str(e)}")
            raise

    async def chat_stream(self, message: str, conversation_history: Optional[List[dict]] = None):
        """
        Stream agent responses for real-time updates.
        
        Args:
            message: User message
            conversation_history: Optional conversation history
            
        Yields:
            Chunks of the agent's response
        """
        try:
            # Prepare messages
            messages = conversation_history or []
            messages.append({"role": "user", "content": message})
            
            # Call the model with streaming
            stream = await self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                temperature=self.temperature,
                stream=True,
            )
            
            async for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            logger.error(f"Error in agent chat stream: {str(e)}")
            raise


# Global agent instance
_agent: Optional[TaskAgent] = None


def get_agent() -> TaskAgent:
    """Get or create the global agent instance."""
    global _agent
    if _agent is None:
        _agent = TaskAgent()
    return _agent
