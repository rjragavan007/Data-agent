# 🤖 Agentic AI - Data Agent

A sophisticated multi-agent system for intelligent data processing and analysis using LangGraph. This project demonstrates a complete implementation of an agentic architecture with specialized sub-agents for SQL operations and ETL workflows.

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Agent Descriptions](#agent-descriptions)
- [Data Models](#data-models)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)
- [Performance Considerations](#performance-considerations)

---

<a id="overview"></a>

## 🎯 Overview

Agentic AI Data Agent is an intelligent system that processes natural language queries and routes them to specialized agents for execution. The main agent acts as an intelligent router that understands user intent and delegates tasks to either the SQL Analyst Agent (for database queries) or the ETL Analyst Agent (for data extraction and transformation operations).

This project showcases modern AI engineering practices including:

- Multi-agent orchestration with LangGraph
- Intelligent routing based on natural language understanding
- Safety validation for SQL queries
- Tool-based agent architecture
- Dynamic LLM selection based on task complexity
- Providing context to LLM for query generation

---

<a id="architecture"></a>

## 🏗️ Architecture

The system follows a hierarchical agent architecture:

```text
┌─────────────────────────────────────────────────────────────┐
│                    Data Agent (Router)                      │
│         Routes user queries to appropriate sub-agents       │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         ▼                       ▼
    ┌──────────────┐        ┌──────────────┐
    │ SQL Analyst  │        │ ETL Analyst  │
    │   Agent      │        │   Agent      │
    └──────────────┘        └──────────────┘
         │                       │
         ├─► Query Curation      ├─► Extract Load
         ├─► Schema Context      ├─► Transform Load
         ├─► SQL Generation      └─► Code Execution
         ├─► Safety Validation
         ├─► Query Execution
         └─► Answer Generation
```

---

<a id="prerequisites"></a>

## 📦 Prerequisites

- Python 3.12+
- PostgreSQL database (for SQL operations)
- API keys for LLM providers (Claude and/or OpenAI)
- Virtual environment (recommended)

---

<a id="installation"></a>

## 🚀 Installation

### 1. Clone and Setup Project

```bash
cd Data_Agent
python -m venv .venv

# Activate virtual environment
# On Windows:
.\.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
uv pip install -r requirements.txt
# or
pip install -e .
```

This installs:

- `langchain`: Core LLM framework
- `langgraph`: Multi-agent orchestration
- `langchain-anthropic`: Claude AI integration
- `langchain-openai`: OpenAI integration
- `pandas`: Data processing
- `psycopg2`: PostgreSQL driver
- `pydantic`: Data validation
- `python-dotenv`: Environment configuration

### 3. Environment Configuration

Create a `.env` file in the root directory:

```env
# Database Configuration
host=localhost
port=5432
user=postgres
password=your_password
database=data_agent_db

# Optional: LLM Model Selection
LLM_MODEL_LOW=openai/gpt-oss-120b
LLM_MODEL_MEDIUM=gemini-3.5-flash-lite
LLM_MODEL_HIGH=qwen/qwen3.8-27b
```

---

<a id="project-structure"></a>

## 📁 Project Structure

```text
Data_Agent/
├── agents/                          # Agent implementations
│   ├── __init__.py
│   ├── data_agent.py               # Main router agent
│   ├── sql_analyst.py              # SQL query agent
│   └── etl_analyst.py              # ETL operations agent
│
├── Models/                          # Data models
│   ├── __init__.py
│   └── schema.py                   # Pydantic schemas for state management
│
├── utils/                           # Utility modules
│   ├── __init__.py
│   ├── database.py                 # PostgreSQL utilities
│   ├── etl_tools.py                # ETL operations toolkit
│   ├── llm_pick.py                 # LLM selection logic
│
├── data/                            # Data directory
│   ├── extract/                     # Extracted data storage
│   ├── transform/                   # Transformed data storage
│   ├── payments.csv                 # Sample dataset
│   ├── ratings.csv                  # Sample dataset
│   ├── rides.csv                    # Sample dataset
│   ├── users.csv                    # Sample dataset
│   └── vehicles.csv                 # Sample dataset
│
├── main.py                          # Entry point
├── feed_db.py                       # Database initialization script
├── pyproject.toml                   # Project metadata and dependencies
└── README.md                        # This file
```

---

<a id="configuration"></a>

## ⚙️ Configuration

### LLM Selection (`utils/llm_pick.py`)

The `pick_llm()` function intelligently selects the appropriate LLM based on complexity:

```python
from utils.llm_pick import pick_llm

# Select based on complexity
llm_fast = pick_llm("low")        # Cost-effective for simple queries
llm_balanced = pick_llm("medium") # Balanced performance and cost
llm_powerful = pick_llm("claude") # Premium model for complex tasks
```

### Database Configuration (`utils/database.py`)

```python
from utils.database import DatabaseUtil

conn_details = {
    "host": "localhost",
    "port": 5432,
    "user": "postgres",
    "password": "password",
    "dbname": "data_agent_db"
}

db = DatabaseUtil(conn_details)
schema_info = db.schema_details("public")
```

### Usage Examples

**Extract data from API (ReAct Agent)**

```python
response = data_agent.invoke({
    "messages": [
        HumanMessage(content="""
            I want to extract the data from the API endpoint 
            'https://pokeapi.co/api/v2/pokemon' and save it to 
            data/extract folder in CSV format
        """)
    ],
    "route_response": ""
})
print(response)
```

**SQL Query Example (StateGraph based Agent)**

```python
response = data_agent.invoke({
    "messages": [
        HumanMessage(content="""
            Show me the top 5 users with the highest ratings
        """)
    ],
    "route_response": ""
})
```

**ETL Example (ReAct Agent)**

```python
response = data_agent.invoke({
    "messages": [
        HumanMessage(content="""
            Transform the rides.csv data by filtering only rides 
            with rating > 4.5 and save to data/transform
        """)
    ],
    "route_response": ""
})
```

### Running from Command Line

```bash
# Run the main data agent
python main.py

# Run individual agents
python agents/sql_analyst.py
python agents/etl_analyst.py
```

---

<a id="agent-descriptions"></a>

## 🤖 Agent Descriptions

### 1. Data Agent (Main Router)

**File:** `agents/data_agent.py`

**Responsibility:**

- Receives natural language user queries
- Classifies queries as either SQL or ETL operations
- Routes queries to appropriate sub-agents
- Aggregates results and returns to user

**Components:**

- **Router Node:** Uses structured output to classify query intent
- **Conditional Routing:** Routes to SQL or ETL based on classification
- **Graph Orchestration:** Manages workflow using LangGraph

### 2. SQL Analyst Agent

**File:** `agents/sql_analyst.py`

**Responsibility:**

- Converts natural language queries to SQL
- Handles all database query operations
- Validates query safety
- Executes queries and returns results

**Workflow:**

1. **Query Curation** - Refines user question for clarity
2. **Context Gathering** - Fetches database schema details
3. **Prompt Construction** - Creates detailed context for LLM
4. **SQL Generation** - Generates SQL query using LLM
5. **Safety Check** - Validates query safety
6. **Query Execution** - Executes validated query on database
7. **Answer Generation** - Formats and returns results

**Safety Features:**

- Prevents execution of dangerous commands (INSERT, UPDATE, DELETE, DROP, ALTER)
- Validates query before execution
- Automatic result limiting to 10 rows (unless specified)
- Schema validation against database

### 3. ETL Analyst Agent

**File:** `agents/etl_analyst.py`

**Responsibility:**

- Handles data extraction from APIs
- Performs data transformation using Pandas
- Manages data loading to various formats
- Executes code safely in controlled environment

**Workflow:**

1. **Tool Binding** - Attaches ETL tools to LLM
2. **User Intent Understanding** - Analyzes transformation requirements
3. **Tool Selection** - Chooses appropriate ETL operation
4. **Code Generation** - Generates Pandas code for transformation
5. **Safe Execution** - Executes generated code in sandboxed environment
6. **Result Reporting** - Returns execution status and generated code

**⚙️ Supported Tools:**

- `extract_load_tool`: Extract from API → Load to storage
- `transform_load_tool`: Transform data using Pandas → Load result

**Supported Formats:**

- CSV (default)
- JSON (Lines or Records)
- Parquet

---

<a id="data-models"></a>

## 📊 Data Models

### AgentSchema (SQL Agent State)

```python
class AgentSchema(BaseModel):
    messages: List                    # Conversation messages
    user_question: str                # Original user query
    curated_ques: str                 # Refined question
    prompt_query_context: str         # Database context + prompt
    generated_sql_query: str          # Generated SQL
    is_safe: Literal["Yes", "No"]     # Safety validation result
    comments: str                     # Safety check comments
    sql_query_execution_result: str   # Query result
    final_answer: str                 # Final formatted answer
```

### ETLAgentSchema (ETL Agent State)

```python
class ETLAgentSchema(BaseModel):
    messages: List                    # Conversation messages
```

### RouterSchema (Query Classification)

```python
class RouterSchema(BaseModel):
    answer: Literal["sql","etl"]      # Query classification
    comments: str                     # Reasoning for classification
```

### DataAgentSchema (Main Agent State)

```python
class DataAgentSchema(BaseModel):
    messages: List                    # All conversation messages
    route_response: str               # Router decision (sql/etl)
```

---

<a id="examples"></a>

## 📚 Examples

### Example 1: Database Query

**User Query:**

> "Show me the average rating for each vehicle type"

**Processing:**

1. Router classifies as SQL query
2. SQL Agent fetches schema
3. Generates: `SELECT vehicle_type, AVG(rating) FROM rides GROUP BY vehicle_type LIMIT 10`
4. Validates safety ✓
5. Executes and returns results

### Example 2: Data Extraction

**User Query:**

> "Extract the data from 'https://pokeapi.co/api/v2/pokemon' and save it as CSV"

**Processing:**

1. Router classifies as ETL operation
2. ETL Agent selects `extract_load_tool`
3. Makes API request to endpoint
4. Normalizes JSON response
5. Saves to `data/extract/extracted_data.csv`

### Example 3: Data Transformation

**User Query:**

> "Transform rides.csv to filter only rides with rating > 4.0 and save as JSON"

**Processing:**

1. Router classifies as ETL operation
2. ETL Agent analyzes requirement
3. Generates Pandas code to filter and transform
4. Executes code safely
5. Saves result to `data/transform/` in JSON format

---

## ✅ Environment Security

- Credentials stored in `.env` (not in code)
- Sensitive data protection
- Proper exception handling

## 📝 Environment Variables Reference

```env
GROQ_API_KEY="YOUR GROQ API KEY"
GEMINI_API_KEY="YOUR GEMINI API KEY"
```

| Variable | Description | Example |
|---|---|---|
| `host` | PostgreSQL host | `localhost` |
| `port` | PostgreSQL port | `5432` |
| `user` | PostgreSQL user | `postgres` |
| `password` | PostgreSQL password | `your_password` |
| `database` | Database name | `data_agent_db` |

---

<a id="troubleshooting"></a>

## 🚨 Troubleshooting

| Issue | Solution |
|---|---|
| "Database connection failed" | Verify PostgreSQL is running and credentials in `.env` are correct |
| "API key not found" | Ensure API keys are set in `.env` file |
| "SQL query unsafe" | The query contains destructive operations. Reformulate as a SELECT query only |
| "Module not found" | Activate virtual environment and reinstall dependencies |

---

<a id="performance-considerations"></a>

## 📈 Performance Considerations

- **Query Complexity:** Low complexity queries use faster LLMs
- **Database Optimization:** Add indexes for frequently queried columns
- **API Rate Limiting:** Respect rate limits of external APIs
- **Memory Usage:** Large dataset transformations may require optimization
