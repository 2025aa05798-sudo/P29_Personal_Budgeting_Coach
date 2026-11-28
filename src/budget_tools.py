
def validate_amount(amount, field_name="Amount"):
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise ValueError(f"{field_name} must be a number.")

    if amount < 0:
        raise ValueError(f"{field_name} cannot be negative.")


def calculate_total_expenses(expenses):
    """Calculate the sum of all category expenses."""
    if not isinstance(expenses, dict):
        raise ValueError("Expenses must be provided as a dictionary.")

    for category, amount in expenses.items():
        validate_amount(amount, f"Expense for {category}")

    return sum(expenses.values())


def calculate_remaining_balance(income, expenses):
    """Calculate income remaining after expenses."""
    validate_amount(income, "Income")

    total_expenses = calculate_total_expenses(expenses)

    return income - total_expenses


def calculate_category_expense(expenses, category):
    """Retrieve the expense for a specific category."""
    if not isinstance(expenses, dict):
        raise ValueError("Expenses must be provided as a dictionary.")

    for amount in expenses.values():
        validate_amount(amount, "Expense")

    for existing_category, amount in expenses.items():
        if existing_category.lower() == category.lower():
            return amount

    return None


def calculate_savings_percentage(income, expenses):
    """Calculate the percentage of income remaining after expenses."""
    validate_amount(income, "Income")

    if income == 0:
        raise ValueError("Income must be greater than zero.")

    remaining = calculate_remaining_balance(income, expenses)

    return (remaining / income) * 100


def simulate_budget_change(expenses, category, reduction):
    """Simulate reducing an expense in a selected category."""
    validate_amount(reduction, "Reduction")

    updated_expenses = expenses.copy()

    matching_category = next(
        (
            existing_category
            for existing_category in updated_expenses
            if existing_category.lower() == category.lower()
        ),
        None
    )

    if matching_category is None:
        raise ValueError(f"Category '{category}' was not found.")

    if reduction > updated_expenses[matching_category]:
        raise ValueError("Reduction cannot exceed the current category expense.")

    updated_expenses[matching_category] -= reduction

    return updated_expenses
