
import streamlit as st

from src.conversation_manager import setup_budget, process_message
from src.memory_manager import get_memory


st.set_page_config(
    page_title="Personal Budgeting Conversation Coach",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Personal Budgeting Conversation Coach")
st.caption("Your personal assistant for understanding and managing monthly expenses.")

st.sidebar.header("User Profile")

username = st.sidebar.text_input("Username", value="Murali_Test")

st.sidebar.subheader("Monthly Budget")

income = st.sidebar.number_input(
    "Monthly Income (₹)",
    min_value=0.0,
    value=60000.0,
    step=1000.0
)

st.sidebar.write("Enter your monthly expenses:")

rent = st.sidebar.number_input("Rent (₹)", min_value=0.0, value=15000.0)
food = st.sidebar.number_input("Food (₹)", min_value=0.0, value=8000.0)
transport = st.sidebar.number_input("Transport (₹)", min_value=0.0, value=5000.0)
shopping = st.sidebar.number_input("Shopping (₹)", min_value=0.0, value=7000.0)

if st.sidebar.button("Save Budget"):
    try:
        setup_budget(
            username,
            income,
            {
                "Rent": rent,
                "Food": food,
                "Transport": transport,
                "Shopping": shopping
            }
        )
        st.sidebar.success("Budget saved successfully!")
    except ValueError as error:
        st.sidebar.error(str(error))

st.subheader("Chat with your Budget Coach")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message = st.chat_input("Ask something about your budget...")

if user_message:
    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    with st.chat_message("user"):
        st.write(user_message)

    response = process_message(username, user_message)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)
