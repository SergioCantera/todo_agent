# Agent Tasks

Backend API for an AI agent using Microsoft Agent Framework and OpenAI-compatible models (Azure/GitHub Models).

## 📋 Description

This project implements an AI agent with FastAPI as backend, using Microsoft Agent Framework and GitHub Models (OpenAI GPT-4o). It is designed to serve as the backend for a frontend application.

## 🏗️ Project Structure

```
agent-tasks/
├── agent.py           # FastAPI server and main handler
├── agent_config.py    # Agent and LLM client configuration/initialization
├── agent_tools.py     # AI tools definition for the agent
├── environment.yml    # Conda environment configuration
├── pyproject.toml     # Poetry configuration
├── README.md          # Documentation
├── run.py             # Alternative server entrypoint
```

## 🚀 Environment Setup

### 1. Create and activate the conda environment

```bash
conda create -n agent-tasks python=3.12 -y
conda activate agent-tasks
```

### 2. Install Poetry and dependencies

```bash
conda install -c conda-forge poetry -y
poetry install
```

### 3. Configure environment variables

Create a `.env` file in the project root with the following variables (adjust according to your model provider):

```env
# For Azure OpenAI or GitHub Models
LLM_API_TOKEN=your_token
LLM_MODEL_ID=gpt-4o-mini
LLM_BASE_URL=https://models.inference.ai.azure.com

# Optional for FastAPI
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

**Note:** If using GitHub Models, you need a GitHub personal token with model access. If using Azure OpenAI, use the corresponding endpoint and key.

## 🎯 Usage

### Start the server

```bash
# From the project root
poetry run python agent.py

# Or alternatively
poetry run python run.py
```

The server will be available at `http://localhost:8000`

### API Documentation

Once the server is running, access:

- **Interactive docs (Swagger):** http://localhost:8000/docs
- **Alternative docs (ReDoc):** http://localhost:8000/redoc

## 📡 Available Endpoints

### Main endpoints

- `POST /agent/chat` — Chat with the agent (uses agent-state-bridge)

Other endpoints may vary depending on your FastAPI and agent-state-bridge configuration.

## 🛠️ Development

### Add dependencies

```bash
poetry add <package-name>
```

### Update dependencies

```bash
poetry update
```

## 🔧 Configuration

Main variables are managed in `.env`:

- `LLM_API_TOKEN`: Model access token (GitHub or Azure)
- `LLM_MODEL_ID`: Model name or id (e.g. gpt-4o-mini)
- `LLM_BASE_URL`: Model base endpoint
- `API_PORT`: Server port (default: 8000)
- `CORS_ORIGINS`: Allowed CORS origins

## 📦 Technologies

- **Python:** 3.12
- **Microsoft Agent Framework:** AI agent framework
- **FastAPI:** Web backend
- **agent-state-bridge:** State and action sync with frontend
- **OpenAI SDK:** Client for OpenAI/Azure/GitHub models
- **Pydantic:** Data validation
- **Uvicorn:** ASGI server
- **Poetry:** Dependency management
- **Conda:** Virtual environment

## 🤝 Modular Structure

- `agent.py`: FastAPI server and main agent handler.
- `agent_config.py`: Agent and LLM client initialization/configuration.
- `agent_tools.py`: AI tools (functions the agent can invoke).

This makes the project easy to extend and maintain.

## 🤝 Frontend Integration

This backend is designed to integrate with modern frontend applications. The main endpoint is `/agent/chat` (or the one exposed by agent-state-bridge). CORS is configured to allow requests from `http://localhost:3000` and `http://localhost:5173` (adjustable in `.env`).

## 📄 License

This project is open source.

---

### Export the Conda environment (optional)

To export the current environment to `environment.yml`:

```bash
conda env export --from-history > environment.yml
```
