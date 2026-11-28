
import pytest

from src.conversation_manager import setup_budget, process_message
from src.memory_manager import get_or_create_user, get_memory


@pytest.fixture
def sample_expenses():
    return {
        "Rent": 28000,
        "Food": 10000,
        "Transport": 5000,
        "Shopping": 10000
    }


def test_total_expenses_conversation(sample_expenses):
    username = "Test_Total"

    setup_budget(username, 100000, sample_expenses)

    response = process_message(username, "What are my total expenses?")

    assert "53,000" in response


def test_category_expense_conversation(sample_expenses):
    username = "Test_Category"

    setup_budget(username, 100000, sample_expenses)

    response = process_message(username, "How much do I spend on food?")

    assert "10,000" in response


def test_multi_turn_memory(sample_expenses):
    username = "Test_Memory"

    setup_budget(username, 100000, sample_expenses)

    process_message(username, "How much do I spend on food?")

    user_id = get_or_create_user(username)

    assert get_memory(user_id, "last_category") == "Food"

    response = process_message(
        username,
        "What if I reduce it by 2000?"
    )

    assert "Food" in response
    assert "49,000" in response


def test_unknown_category_conversation(sample_expenses):
    username = "Test_Unknown"

    setup_budget(username, 100000, sample_expenses)

    response = process_message(
        username,
        "What if I reduce healthcare by 2000?"
    )

    assert "Healthcare" in response
    assert "not found" in response


def test_zero_income_rejected(sample_expenses):
    with pytest.raises(ValueError, match="greater than zero"):
        setup_budget("Test_Zero_Income", 0, sample_expenses)


def test_negative_income_rejected(sample_expenses):
    with pytest.raises(ValueError, match="greater than zero"):
        setup_budget("Test_Negative_Income", -1000, sample_expenses)


def test_negative_expense_rejected():
    with pytest.raises(ValueError, match="cannot be negative"):
        setup_budget(
            "Test_Negative_Expense",
            100000,
            {"Rent": 28000, "Food": -1000}
        )
