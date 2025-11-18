"""Pydantic models for API requests and responses."""

from typing import List, Optional, Any, Dict
from pydantic import BaseModel, Field
from agent_state_bridge.models import Message, Action

# Request model which comes from frontend
class AgentChatRequest(BaseModel):
    """Request model for chat message."""
    
    messages: List[Message] = Field(..., description="List of messages in the conversation")
    actions: List[Action] = Field(..., description="List of available actions agent can use")
    context: Dict[str,Any] = Field(...,description="Context/current state of application (i.e: list of tasks)")

class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    
    message: str = Field(..., description="User message", min_length=1)
    conversation_history: Optional[List[Message]] = Field(
        default=None,
        description="Optional conversation history"
    )
    stream: bool = Field(
        default=False,
        description="Whether to stream the response"
    )


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    
    message: str = Field(..., description="Agent response")
    conversation_id: Optional[str] = Field(
        default=None,
        description="Conversation ID for tracking"
    )


class HealthResponse(BaseModel):
    """Response model for health check endpoint."""
    
    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    agent_ready: bool = Field(..., description="Whether the agent is ready")


class ErrorResponse(BaseModel):
    """Response model for errors."""
    
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(default=None, description="Error details")
