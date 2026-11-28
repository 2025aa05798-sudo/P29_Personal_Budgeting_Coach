
import pytest

from src.budget_tools import (
    calculate_total_expenses,
    calculate_remaining_balance,
    calculate_category_expense,
    calculate_savings_percentage,
    simulate_budget_change
)


@pytest.fixture
def sample_budget():
    income = 100000

    expenses = {
        "Rent": 28000,
        "Food": 10000,
        "Transport": 5000,
        "Shopping": 10000
    }

    return income, expenses


def test_total_expenses(sample_budget):
    income, expenses = sample_budget
    assert calculate_total_expenses(expenses) == 53000


def test_remaining_balance(sample_budget):
    income, expenses = sample_budget
    assert calculate_remaining_balance(income, expenses) == 47000


def test_category_expense(sample_budget):
    income, expenses = sample_budget
    assert calculate_category_expense(expenses, "Food") == 10000


def test_savings_percentage(sample_budget):
    income, expenses = sample_budget
    assert calculate_savings_percentage(income, expenses) == 47


def test_budget_reduction(sample_budget):
    income, expenses = sample_budget

    updated_expenses = simulate_budget_change(
        expenses, "Food", 2000
    )

    assert updated_expenses["Food"] == 8000
    assert calculate_remaining_balance(income, updated_expenses) == 49000


def test_invalid_negative_expense():
    with pytest.raises(ValueError):
        calculate_total_expenses({"Food": -1000})


def test_unknown_category():
    with pytest.raises(ValueError):
        simulate_budget_change(
            {"Rent": 28000, "Food": 10000},
            "Healthcare",
            2000
        )
