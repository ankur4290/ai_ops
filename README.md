# AI Ops Assistant

This project is my submission for a GenAI Intern assignment.

It is a Python application that processes natural-language tasks using a simple
multi-agent architecture. The system plans steps, executes them using real APIs,
and verifies the final result before returning a structured response.

---

## Project Overview

The AI Ops Assistant accepts a user task (for example, checking weather or
searching GitHub), breaks it into steps, calls the required tools, and returns
the final output through an API.

The goal of the project is to demonstrate:
- Agent-based design
- LLM integration
- Real third-party API usage
- A working end-to-end system that runs locally

---

## How to Run Locally

### 1. Requirements
- Python 3.10 or higher
- Google Gemini API key
- OpenWeatherMap API key

---

### 2. Setup

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

A sample file is provided as `.env.example`.

### 4. Run the Application
Start the server:

```bash
# Standard command (if uvicorn is in PATH)
uvicorn main:app --reload

# Windows alternative (if uvicorn not found)
python -m uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## Architecture
The application uses a simple three-agent design.

### Planner Agent
- Determines which steps are required to complete the task
- Selects the appropriate tools (Weather, GitHub, or none)

### Executor Agent
- Executes each step sequentially
- Calls real external APIs
- Collects results in a structured format

### Verifier Agent
- Checks whether the required outputs are present
- Marks the task as successful or incomplete

This separation keeps the logic easy to understand and debug.

## Integrated APIs

### Gemini (LLM)
- Used for reasoning and agent decision support
- Chosen for its free tier and reliability

### OpenWeatherMap API
- Fetches current weather information by city

### GitHub Search API
- Searches public repositories
- Returns stars, descriptions, and repository links

## Example Prompts
You can test the system using `/run`:

- "What is the weather in Bangalore?"
- "Find popular FastAPI repositories on GitHub"
- "Check the weather in Mumbai and find GitHub repositories related to monsoon"
- "What is the weather in Delhi?"

## Known Limitations / Tradeoffs
- No conversation memory between requests
- Execution is synchronous
- Deterministic parsing is used instead of LLM extraction for stability
- External API failures are handled gracefully and marked as incomplete

## Running the Project
The project runs locally using a single command:

```bash
uvicorn main:app
```