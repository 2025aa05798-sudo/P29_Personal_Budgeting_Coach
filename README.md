
# Personal Budgeting Conversation Coach

## 1. Project Overview

The Personal Budgeting Conversation Coach is a Python-based conversational application that helps users understand and analyze their monthly spending.

Users can save a synthetic monthly budget and ask questions about expenses, remaining balance, savings and budget reduction scenarios.

## 2. Project Objectives

- Maintain a synthetic monthly spending profile.
- Calculate total expenses and remaining balance.
- Retrieve category-wise expenses.
- Calculate savings percentage.
- Simulate budget changes.
- Retain user information using persistent memory.
- Support multi-turn conversational follow-up questions.

## 3. Technology Stack

- Python 3.11
- Streamlit
- SQLite
- Pandas
- Pytest

## 4. Core Capabilities

### L1-L3: Conversational Workflow

The application accepts user messages, identifies supported requests and generates responses using a conversation manager.

### L4: Tool Calling

Python functions perform validated budget calculations, including total expenses, remaining balance, category expenses, savings percentage and budget simulations.

### L5: Persistent Memory

SQLite stores user profiles, budget information and conversation context. The application retrieves this information during subsequent interactions.

## 5. Project Structure

```text
P29_Personal_Budgeting_Coach/
|
|-- app.py
|-- README.md
|-- P29_Development.ipynb
|
|-- src/
|   |-- __init__.py
|   |-- database.py
|   |-- budget_tools.py
|   |-- memory_manager.py
|   |-- conversation_manager.py
|
|-- data/
|   |-- p29_budget.db
|
|-- tests/
|   |-- test_budget_tools.py
|   |-- test_conversation.py
|
|-- docs/
|-- evidence/
