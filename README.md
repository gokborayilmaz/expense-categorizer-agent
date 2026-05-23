# 📊 Expense Categorizer Agent (Every day New AI Agent Twitter Series Day -2- Agent)

A direct, lightweight Pydantic-powered agent using UpsonicAI to quickly and cheaply categorize credit card CSV statements.

## Architecture

This agent uses:
- **1 Specialized Agent** — Expense Categorizer
- **Direct Execution** — No persistent memory or reflection for fast, cheap processing
- **Structured Output** — Pydantic `CategorizedExpenses` model as `response_format`

## Installation

### Create Virtual Environment
```bash
uv venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate   # macOS/Linux
```

### Install Dependencies
```bash
uv pip install -r requirements.txt
```

### Configure Environment
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

## Usage

1. Create a `sample.csv` file in the root directory formatted like:
```csv
Date,Description,Amount
2023-10-01,UBER TRIP,15.50
2023-10-02,WHOLE FOODS,89.20
2023-10-03,NETFLIX,14.99
```

2. Run the agent:
```bash
python main.py
```
