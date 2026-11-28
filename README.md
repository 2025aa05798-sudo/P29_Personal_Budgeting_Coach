
# P29 – Personal Budgeting Conversation Coach

## 1. Project Overview

The Personal Budgeting Conversation Coach is a Python-based conversational application that helps users understand and manage their monthly spending.

Users can configure their monthly income and expense categories, ask questions about their spending, check their remaining balance, calculate savings, and simulate budget changes through a conversational interface.

The application uses validated Python functions to perform budget calculations and SQLite to store user profiles and conversation memory.

**Selected problem statement:** P29 – Personal Budgeting Conversation Coach.

**Selected capabilities:** L4 and L5.

**Technology stack:**
- Python 3.11
- Streamlit
- SQLite
- Pandas
- Pytest
- Jupyter Notebook

## 2. Problem Definition and Objectives

Managing monthly expenses can be difficult when users do not have a simple way to understand their spending patterns and remaining balance.

The objective of this project is to develop a conversational budgeting assistant that allows users to interact with their budget using natural-language questions.

### Project Objectives

1. Allow users to configure monthly income and expense categories.
2. Calculate total monthly expenses.
3. Calculate the remaining monthly balance.
4. Provide category-wise expense information.
5. Calculate savings percentage.
6. Support hypothetical budget-change simulations.
7. Maintain user information and conversational context using persistent storage.
8. Validate inputs and handle invalid or unsupported requests.

## 3. Scope and Use Cases

### In Scope

- Monthly budget configuration.
- Expense category management for the configured categories.
- Total expense calculation.
- Remaining balance calculation.
- Category-wise expense queries.
- Savings percentage calculation.
- Hypothetical budget-change simulation.
- Persistent user and conversation memory.
- Input validation and error handling.

### Out of Scope

- Actual bank account integration.
- Automatic bank transaction retrieval.
- Real payment processing.
- Financial investment recommendations.
- Integration with external financial institutions.

### Five Main Use Cases

| Use Case | Description |
|---|---|
| UC1 – Configure Budget | User enters monthly income and category-wise expenses. |
| UC2 – Total Expenses | User asks for total monthly expenses. |
| UC3 – Category Expenses | User asks how much is allocated to a particular category. |
| UC4 – Remaining Balance and Savings | User checks the remaining balance and savings percentage. |
| UC5 – Budget Simulation | User asks what happens if an expense is reduced. |

## 4. System Architecture and Technical Design

The application follows a modular architecture.

### Main Components

**1. Streamlit User Interface – app.py**

Provides the user interface for budget configuration and conversational interaction.

**2. Conversation Manager – conversation_manager.py**

Identifies the user's intent, processes conversational questions, uses context from previous messages, and prepares responses.

**3. Budget Tools – budget_tools.py**

Contains validated Python functions for budget calculations and simulations.

**4. Memory Manager – memory_manager.py**

Handles user information and persistent conversation memory.

**5. Database – database.py**

Creates and manages the SQLite database and its tables.

### Data Flow

1. The user enters a budget or asks a question through Streamlit.
2. The conversation manager identifies the requested operation.
3. The appropriate validated budget function is called.
4. The result is returned to the conversation manager.
5. The response is displayed to the user.
6. Relevant user information and conversational context are stored in SQLite.

## 5. Implementation Details

### 5.1 Technology Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Conversational user interface |
| SQLite | Persistent data storage |
| Pandas | Data handling |
| Pytest | Automated testing |
| Jupyter Notebook | Development and execution environment |

### 5.2 Project Structure

```text
P29_Personal_Budgeting_Coach/
│
├── app.py
├── README.md
├── P29_Development.ipynb
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── budget_tools.py
│   ├── memory_manager.py
│   └── conversation_manager.py
│
├── tests/
│   ├── test_budget_tools.py
│   └── test_conversation.py
│
└── evidence/
    ├── 01_budget_configuration.png
    ├── 02_total_expenses.png
    ├── 03_category_expenses.png
    ├── 04_remaining_balance.png
    ├── 05_savings_percentage.png
    ├── 06_multiturn_memory.png
    ├── 07_invalid_category.png
    ├── 08_zero_income_validation.png
    ├── 09_negative_expense_validation.png
    └── 10_automated_test_results.png
```

The SQLite database is created locally in the `data/` directory when the application runs. Database files are excluded from Git.

### 5.3 Budget Calculation Functions

The `budget_tools.py` module contains the following functions:

- `validate_amount()` – validates monetary inputs.
- `calculate_total_expenses()` – calculates total expenses.
- `calculate_remaining_balance()` – calculates the balance after expenses.
- `calculate_category_expense()` – retrieves an expense amount for a selected category.
- `calculate_savings_percentage()` – calculates savings as a percentage of income.
- `simulate_budget_change()` – calculates the impact of a hypothetical budget change.

### 5.4 Persistent Memory

SQLite is used to maintain user information and conversation memory.

The memory manager supports:
- Creating or retrieving users.
- Saving memory.
- Retrieving specific memory.
- Retrieving all stored memories.
- Deleting stored memory.

The budget profile is stored in conversation memory using the `budget_profile` key.

### 5.5 Conversational Context

The conversation manager maintains relevant context from previous messages.

For example:

- User: How much am I spending on Food?
- Assistant: Your Food expense is ₹8,000.
- User: What if I reduce it by ₹2,000?
- Assistant: Your remaining balance would increase to ₹27,000.

The system uses the previously discussed category to interpret the follow-up question.

### 5.6 Input Validation

The application validates budget inputs and handles invalid requests.

Examples include:
- Monthly income must be greater than zero.
- Expense amounts cannot be negative.
- Unsupported expense categories are rejected.
- Invalid requests receive appropriate responses.

### 5.7 Current Demonstration Budget

The following synthetic budget profile is used for the application demonstration.

| Budget Item | Amount |
|---|---:|
| Monthly Income | ₹60,000 |
| Rent | ₹15,000 |
| Food | ₹8,000 |
| Transport | ₹5,000 |
| Shopping | ₹7,000 |
| Total Expenses | ₹35,000 |
| Remaining Balance | ₹25,000 |
| Savings Percentage | 41.67% |

### 5.8 Application Execution

The application is implemented using Streamlit and can be launched locally.

## 6. Conversational Scenarios

The following scenarios demonstrate the five main use cases.

### Scenario 1 – Budget Configuration

**User:** Configure my monthly budget with an income of ₹60,000.

The user enters the following category-wise expenses:

- Rent: ₹15,000
- Food: ₹8,000
- Transport: ₹5,000
- Shopping: ₹7,000

**Expected Result:** The application stores the configured budget profile.

### Scenario 2 – Total Monthly Expenses

**User:** What are my total expenses?

**Expected Result:** The assistant calculates and displays total expenses of ₹35,000.

### Scenario 3 – Category-wise Expense

**User:** How much am I spending on Food?

**Expected Result:** The assistant displays the Food expense as ₹8,000.

### Scenario 4 – Remaining Balance and Savings

**User:** How much money do I have left?

**Expected Result:** The assistant displays a remaining balance of ₹25,000.

**User:** What is my savings percentage?

**Expected Result:** The assistant calculates and displays approximately 41.67%.

### Scenario 5 – Budget Change Simulation

**User:** What if I reduce my Food expense by ₹2,000?

**Expected Result:** The assistant calculates the hypothetical change.

- Original Food expense: ₹8,000
- Simulated Food expense: ₹6,000
- Original remaining balance: ₹25,000
- Simulated remaining balance: ₹27,000

The simulation does not modify the saved budget profile.

## 7. Testing and Validation

Testing was performed using both manual application scenarios and automated unit tests.

### 7.1 Functional Testing

| Test Case | Expected Result | Status |
|---|---|---|
| Configure monthly budget | Budget profile is saved | Pass |
| Calculate total expenses | ₹35,000 is displayed | Pass |
| Retrieve Food expense | ₹8,000 is displayed | Pass |
| Calculate remaining balance | ₹25,000 is displayed | Pass |
| Calculate savings percentage | 41.67% is displayed | Pass |
| Simulate expense reduction | New balance is ₹27,000 | Pass |
| Follow-up question using previous category | Previous category is resolved | Pass |

### 7.2 Negative and Edge Case Testing

| Test Case | Expected Result | Status |
|---|---|---|
| Invalid expense category | Application requests a valid category | Pass |
| Zero monthly income | Validation error is displayed | Pass |
| Negative expense amount | Negative input is rejected | Pass |

### 7.3 Automated Testing

Automated tests were executed using Pytest.

Command:

```bash
python -m pytest -v tests/
```

**Result:** 14 automated tests passed.

The test evidence is available in:

`evidence/10_automated_test_results.png`

## 8. Team Contribution

The project is developed as a group of four members.

Each member is expected to contribute to implementation, testing, documentation, and demonstration.

| Team Member | Contribution | Evidence |
|---|---|---|
| Member 1 | To be updated | To be updated |
| Member 2 | To be updated | To be updated |
| Member 3 | To be updated | To be updated |
| Member 4 | To be updated | To be updated |

The final contribution matrix will be updated with the actual member names, responsibilities, code ownership, and individual contributions.

## 9. Reproduction Instructions and Project Links

### 9.1 Prerequisites

- Python 3.11
- Anaconda
- Streamlit
- Pandas
- Pytest

### 9.2 Environment Setup

Activate the project environment:

```bash
conda activate p29_budget
```

Navigate to the project directory:

```bash
cd C:\Users\Murali\P29_Personal_Budgeting_Coach
```

### 9.3 Install Dependencies

If the required packages are not installed:

```bash
pip install streamlit pandas pytest
```

### 9.4 Run the Application

Execute:

```bash
streamlit run app.py
```

Open the following URL in a browser:

```text
http://localhost:8501
```

### 9.5 Run Automated Tests

Execute:

```bash
python -m pytest -v tests/
```

### 9.6 Source Code Repository

GitHub Repository:

https://github.com/2025aa05798-sudo/P29_Personal_Budgeting_Coach

Repository Visibility: Private

Assignment Tag: `assignment-1`

### 9.7 Demonstration Video

Stream Recording Link:

[To be added after the final team recording]

## 10. AI Tool Usage Disclosure

AI assistance was used during project development for understanding requirements, planning the application architecture, improving Python implementation, debugging, preparing test scenarios, and organizing project documentation.

The team reviewed and tested the application functionality and is responsible for understanding, validating, and presenting the final implementation.

All final project decisions, code validation, testing, and demonstration responsibilities remain with the project team.
