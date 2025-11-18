"""API routes for the agent backend."""

import logging
from fastapi import APIRouter, HTTPException
#from fastapi.responses import StreamingResponse
from typing import List, Dict, Any
from ..agent import get_agent
from ..config import settings
from . import models
from .. import __version__
from ..actions import get_available_actions
from agent_state_bridge.fastapi import create_agent_router
from agent_state_bridge.models import Message, Action, AgentResponse

logger = logging.getLogger(__name__)

async def agent_handler(
    messages: List[Message],
    actions: List[Action],
    context: Dict[str, Any]
) -> AgentResponse:
    """
    Handler function for agent-state-bridge router.
    
    This function is called by create_agent_router to process agent requests.
    """
    agent = get_agent()
    return await agent.process_agent_request(
        messages=messages,
        actions=actions,
        context=context
    )


# Create API router
#router = APIRouter(tags=["agent"])
router = create_agent_router(
    agent_handler=agent_handler,
    tags=["agent"]
)

'''
@router.get("/health", response_model=models.HealthResponse)
async def health_check():
    """Health check endpoint."""
    try:
        agent = get_agent()
        return models.HealthResponse(
            status="healthy",
            version=__version__,
            agent_ready=True
        )
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return models.HealthResponse(
            status="unhealthy",
            version=__version__,
            agent_ready=False
        )
'''
'''
@router.post("/chat", response_model=models.ChatResponse)
async def chat(request: models.ChatRequest):
    """
    Chat with the agent.
    
    Accepts a message and optional conversation history,
    returns the agent's response.
    """
    try:
        agent = get_agent()
        
        # Convert conversation history to dict format if provided
        history = None
        if request.conversation_history:
            history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.conversation_history
            ]
        
        # Get agent response
        response = await agent.chat(
            message=request.message,
            conversation_history=history
        )
        
        return models.ChatResponse(
            message=response,
            conversation_id=None  # TODO: Implement conversation tracking
        )
        
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat request: {str(e)}"
        )


@router.post("/chat/stream")
async def chat_stream(request: models.ChatRequest):
    """
    Stream chat responses from the agent.
    
    Returns a streaming response for real-time updates.
    """
    try:
        agent = get_agent()
        
        # Convert conversation history to dict format if provided
        history = None
        if request.conversation_history:
            history = [
                {"role": msg.role, "content": msg.content}
                for msg in request.conversation_history
            ]
        
        async def generate():
            """Generate streaming response."""
            try:
                async for chunk in agent.chat_stream(
                    message=request.message,
                    conversation_history=history
                ):
                    yield chunk
            except Exception as e:
                logger.error(f"Stream error: {str(e)}")
                yield f"\n[Error: {str(e)}]"
        
        return StreamingResponse(
            generate(),
            media_type="text/plain"
        )
        
    except Exception as e:
        logger.error(f"Chat stream error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing stream request: {str(e)}"
        )
'''    

@router.post("/chat")
async def agent_chat(request: models.AgentChatRequest):
    """
    Chat with the agent using agent-state-bridge model.
    
    Accepts messages, actions, and context.
    Returns AgentResponse with message and suggested actions.
    """
    try:
        # 1. Obtener instancia del agente
        agent = get_agent()
        
        # 2. Llamar al método process_agent_request
        response = await agent.process_agent_request(
            messages=request.messages,
            actions=request.actions,
            context=request.context
        )
        
        # 3. Retornar la respuesta
        return response
        
    except Exception as e:
        logger.error(f"Agent chat error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing agent request: {str(e)}"
        )


@router.get("/actions")
async def get_actions():
    """
    Get list of available actions for the agent.
    
    Returns:
        List of available actions with description and parameters.
    """
    try:
        actions = get_available_actions()
        return {
            "actions": [action.model_dump() for action in actions]
        }
    except Exception as e:
        logger.error(f"Error getting actions: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving actions: {str(e)}"
        )
