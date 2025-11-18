# Agent Tasks

Backend API para agente de IA usando Microsoft Agent Framework y GitHub Models.

## 📋 Descripción

Este proyecto implementa un agente de IA con FastAPI como backend, utilizando Microsoft Agent Framework y GitHub Models (OpenAI GPT-4o). Está diseñado para servir como backend de una aplicación frontend.

## 🏗️ Estructura del Proyecto

```
agent-tasks/
├── .env.example              # Plantilla de variables de entorno
├── .gitignore                # Archivos a ignorar en git
├── README.md                 # Documentación
├── pyproject.toml            # Configuración de Poetry
├── environment.yml           # Configuración del entorno conda
├── src/
│   └── agent_tasks/
│       ├── __init__.py       # Inicialización del paquete
│       ├── main.py           # Aplicación FastAPI
│       ├── agent.py          # Lógica del agente
│       ├── config.py         # Configuración
│       ├── api/              # Endpoints de la API
│       │   ├── __init__.py
│       │   ├── routes.py     # Rutas/endpoints
│       │   └── models.py     # Modelos Pydantic
│       └── middleware/       # Middleware
│           └── __init__.py
└── tools/                    # Herramientas personalizadas del agente
    ├── __init__.py
    └── example_tool.py
```

## 🚀 Configuración del Entorno

### 1. Activar el entorno conda

```bash
conda activate agent-tasks
```

### 2. Instalar dependencias con Poetry

```bash
poetry install
```

### 3. Configurar variables de entorno

Copia el archivo `.env.example` a `.env`:

```bash
cp .env.example .env
```

Edita `.env` y configura tu GitHub Token:

```env
GITHUB_TOKEN=tu_github_personal_access_token
MODEL_NAME=gpt-4o
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

**Nota:** Necesitas un GitHub Personal Access Token con acceso a GitHub Models. Puedes obtenerlo en:
https://github.com/settings/tokens

## 🎯 Uso

### Iniciar el servidor

**Opción 1 (Recomendada):**

```bash
poetry run python run.py
```

**Opción 2:**

```bash
cd src
poetry run python -m agent_tasks.main
```

El servidor estará disponible en `http://localhost:8000`

### Documentación de la API

Una vez iniciado el servidor, accede a:

- **Documentación interactiva (Swagger):** http://localhost:8000/docs
- **Documentación alternativa (ReDoc):** http://localhost:8000/redoc

## 📡 Endpoints Disponibles

### `GET /`

Información básica de la API

### `GET /api/health`

Health check del servicio

**Respuesta:**

```json
{
  "status": "healthy",
  "version": "0.1.0",
  "agent_ready": true
}
```

### `POST /api/chat`

Enviar mensaje al agente y recibir respuesta

**Request:**

```json
{
  "message": "¿Qué puedes hacer por mí?",
  "conversation_history": [
    { "role": "user", "content": "Hola" },
    { "role": "assistant", "content": "¡Hola! ¿Cómo puedo ayudarte?" }
  ]
}
```

**Response:**

```json
{
  "message": "Puedo ayudarte con...",
  "conversation_id": null
}
```

### `POST /api/chat/stream`

Streaming de respuestas del agente en tiempo real

**Request:** Mismo formato que `/api/chat`

**Response:** Stream de texto plano

## 🛠️ Desarrollo

### Agregar nuevas dependencias

```bash
poetry add nombre-del-paquete
```

### Agregar dependencias de desarrollo

```bash
poetry add --group dev nombre-del-paquete
```

### Actualizar dependencias

```bash
poetry update
```

## 🔧 Configuración

Todas las configuraciones se gestionan mediante variables de entorno en `.env`:

- `GITHUB_TOKEN`: Token de acceso a GitHub Models
- `MODEL_NAME`: Nombre del modelo a usar (por defecto: gpt-4o)
- `API_HOST`: Host del servidor (por defecto: 0.0.0.0)
- `API_PORT`: Puerto del servidor (por defecto: 8000)
- `CORS_ORIGINS`: Orígenes permitidos para CORS
- `AGENT_NAME`: Nombre del agente
- `AGENT_DESCRIPTION`: Descripción del agente
- `MAX_ITERATIONS`: Máximo de iteraciones del agente
- `TEMPERATURE`: Temperatura para la generación (0.0-1.0)
- `LOG_LEVEL`: Nivel de logging (DEBUG, INFO, WARNING, ERROR)

## 📦 Tecnologías

- **Python:** 3.12
- **Microsoft Agent Framework:** Framework para agentes de IA
- **FastAPI:** Framework web moderno y rápido
- **OpenAI SDK:** Cliente para GitHub Models
- **Pydantic:** Validación de datos
- **Uvicorn:** Servidor ASGI
- **Poetry:** Gestión de dependencias
- **Conda:** Entorno virtual

## 🤝 Integración con Frontend

Este backend está diseñado para integrarse con aplicaciones frontend. Endpoints clave:

1. **Chat normal:** `POST /api/chat` - Para respuestas completas
2. **Chat streaming:** `POST /api/chat/stream` - Para respuestas en tiempo real
3. **Health check:** `GET /api/health` - Para verificar el estado

CORS está configurado para permitir requests desde `http://localhost:3000` y `http://localhost:5173` (puedes modificar en `.env`).

## 📄 Licencia

Este proyecto es de código abierto.

1. **Set up a Conda Environment**

   First, create and activate a new Conda environment for your project:

```bash
  conda create -n agent-tasks python=3.12 -y
```

2. **Activate the Environment**

   Activate the newly created Conda environment:

```bash
  conda activate agent-tasks
```

3. **Install Poetry to handle dependencies**

```bash
 conda install -c conda-forge poetry -y
```

4. **Export environment.yml file**

   Export the current environment to a YAML file for future reference:

```bash
  conda env export --from-history > environment.yml
```
