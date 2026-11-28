
import re

from src.memory_manager import (
    get_or_create_user,
    save_memory,
    get_memory
)

from src.budget_tools import (
    calculate_total_expenses,
    calculate_remaining_balance,
    calculate_category_expense,
    calculate_savings_percentage,
    simulate_budget_change
)


def setup_budget(username, income, expenses):
    """Create a user and save their budget profile."""

    if not isinstance(income, (int, float)) or isinstance(income, bool):
        raise ValueError("Monthly income must be a number.")

    if income <= 0:
        raise ValueError("Monthly income must be greater than zero.")

    if not isinstance(expenses, dict):
        raise ValueError("Expenses must be a dictionary.")

    for category, amount in expenses.items():
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError(f"Expense for {category} must be a number.")

        if amount < 0:
            raise ValueError(f"Expense for {category} cannot be negative.")

    user_id = get_or_create_user(username)

    profile = {
        "monthly_income": income,
        "expenses": expenses
    }

    save_memory(user_id, "budget_profile", profile)

    return user_id


def process_message(username, message):
    """Process a user's message using budget tools and persistent memory."""

    user_id = get_or_create_user(username)
    profile = get_memory(user_id, "budget_profile")

    if profile is None:
        return "I could not find your budget profile. Please set up your budget first."

    income = profile["monthly_income"]
    expenses = profile["expenses"]
    message_lower = message.lower().strip()

    try:

        # 1. Total expenses
        if "total expense" in message_lower or "total spending" in message_lower:
            total = calculate_total_expenses(expenses)
            return f"Your total monthly expenses are ₹{total:,.2f}."

        # 2. Remaining balance
        if "remaining balance" in message_lower or "balance" in message_lower:
            balance = calculate_remaining_balance(income, expenses)
            return f"Your remaining monthly balance is ₹{balance:,.2f}."

        # 3. Savings
        if "savings" in message_lower:
            percentage = calculate_savings_percentage(income, expenses)
            balance = calculate_remaining_balance(income, expenses)

            return (
                f"You have ₹{balance:,.2f} remaining, "
                f"which is {percentage:.2f}% of your monthly income."
            )

        # 4. Expense reduction and follow-up context
        if "reduce" in message_lower:

            matched_category = next(
                (
                    category for category in expenses
                    if category.lower() in message_lower
                ),
                None
            )

            # Extract the words between "reduce" and "by"
            category_text = message_lower.split("reduce", 1)[1]
            category_text = category_text.split("by", 1)[0]
            category_text = category_text.strip(" ?.,₹")

            # Resolve pronouns using persistent conversation memory
            if category_text in ("it", "that", "this", "one"):
                matched_category = get_memory(user_id, "last_category")

                if matched_category is None:
                    return "Please mention an expense category before asking to reduce it."

            # Explicitly named but unknown category
            elif matched_category is None:
                requested_category = category_text.title()
                return f"Category '{requested_category}' was not found."

            # Extract reduction amount
            amount_match = re.search(
                r"by\s*₹?\s*([\d,]+(?:\.\d+)?)",
                message_lower
            )

            reduction = (
                float(amount_match.group(1).replace(",", ""))
                if amount_match
                else 2000
            )

            updated_expenses = simulate_budget_change(
                expenses,
                matched_category,
                reduction
            )

            new_balance = calculate_remaining_balance(
                income,
                updated_expenses
            )

            return (
                f"If you reduce {matched_category} by ₹{reduction:,.2f}, "
                f"your new balance will be ₹{new_balance:,.2f}. "
                "This is a simulation; your saved budget has not changed."
            )

        # 5. Category-wise expense enquiry
        if "how much" in message_lower or "expense for" in message_lower:

            for category in expenses:

                if category.lower() in message_lower:

                    save_memory(user_id, "last_category", category)

                    amount = calculate_category_expense(
                        expenses,
                        category
                    )

                    return f"Your {category} expense is ₹{amount:,.2f}."

            return "Please mention a valid expense category."

        return (
            "I can help you check total expenses, category expenses, "
            "remaining balance, savings, or simulate a budget reduction."
        )

    except ValueError as error:
        return f"I could not process that request: {error}"
